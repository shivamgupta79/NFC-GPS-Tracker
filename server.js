// server.js (binding fallback: try preferred IP, else fall back to 0.0.0.0)

const express = require('express');
const http = require('http');
const bodyParser = require('body-parser');
const socketio = require('socket.io');
const cors = require('cors');
const fs = require('fs');
const path = require('path');
const sqlite3 = require('sqlite3').verbose();
const ExcelJS = require('exceljs');
const os = require('os');

const app = express();
const server = http.createServer(app);
const io = socketio(server, { cors: { origin: "*" } });

app.use(cors());
app.use(bodyParser.json({ limit: '200kb' }));
app.use(bodyParser.text({ type: '*/*', limit: '200kb' }));
app.use(express.static(path.join(__dirname, 'public')));

// Ensure data folder exists
const dataDir = path.join(__dirname, 'data');
if (!fs.existsSync(dataDir)) fs.mkdirSync(dataDir);

// SQLite DB
const dbFile = path.join(dataDir, 'tracker.db');
const db = new sqlite3.Database(dbFile, (err) => {
  if (err) {
    console.error('Failed to open DB:', err);
    process.exit(1);
  }
});

// Helpers
function nowIso(){ return (new Date()).toISOString(); }
function coerceNumber(v){
  if (v === null || v === undefined) return null;
  if (typeof v === 'number') return v;
  if (typeof v === 'string' && v.trim().length > 0){
    const n = Number(v);
    return Number.isFinite(n) ? n : null;
  }
  return null;
}
function getLocalIP(){
  const ifaces = os.networkInterfaces();
  for (const name of Object.keys(ifaces)) {
    for (const iface of ifaces[name]) {
      if (iface.family === 'IPv4' && !iface.internal) return iface.address;
    }
  }
  return '127.0.0.1';
}

// Ensure schema
db.serialize(() => {
  db.run(`CREATE TABLE IF NOT EXISTS scans (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tag_uid TEXT NOT NULL,
    device TEXT,
    source TEXT,
    lat REAL,
    lon REAL,
    timestamp TEXT,
    scan_ts TEXT
  )`);
  db.run(`CREATE TABLE IF NOT EXISTS locations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    device TEXT,
    lat REAL,
    lon REAL,
    timestamp TEXT
  )`);

  db.all(`PRAGMA table_info(scans)`, (err, rows) => {
    if (err) {
      console.error('[DB] PRAGMA table_info error:', err);
      return;
    }
    const cols = (rows || []).map(r => r.name);
    if (!cols.includes('scan_ts')) {
      console.log('[DB] Adding missing column scan_ts to scans table...');
      db.run(`ALTER TABLE scans ADD COLUMN scan_ts TEXT`, (alterErr) => {
        if (alterErr) console.error('[DB] Failed to add scan_ts:', alterErr);
        else console.log('[DB] scan_ts column added.');
      });
    } else {
      console.log('[DB] scan_ts column exists.');
    }
  });
});

// In-memory caches
const lastSeen = {};
const lastLocations = {};

// Minimal request logger
app.use((req, res, next) => {
  console.log(`[${nowIso()}] HTTP ${req.method} ${req.path} - headers:`, {
    'content-type': req.headers['content-type'] || '',
    'user-agent': req.headers['user-agent'] || '',
    'host': req.headers['host'] || ''
  });
  next();
});

// Helper to parse possibly-string body into an object
function parseRequestBody(req) {
  if (req.body && typeof req.body === 'object') return req.body;
  if (typeof req.body === 'string') {
    try {
      const parsed = JSON.parse(req.body);
      return parsed;
    } catch (e) {
      return req.body;
    }
  }
  return req.body;
}

// Routes
app.post('/api/echo', (req, res) => {
  const raw = parseRequestBody(req);
  console.log(`[${nowIso()}] /api/echo <-`, raw);
  res.json({ ok: true, echo: raw });
});

app.post('/api/test', (req, res) => {
  const raw = parseRequestBody(req);
  console.log(`[${nowIso()}] /api/test <-`, raw);
  const device = raw.device || 'test-client';
  const lat = coerceNumber(raw.lat);
  const lon = coerceNumber(raw.lon);
  const ts = raw.ts || nowIso();
  const stmt = db.prepare(`INSERT INTO locations (device, lat, lon, timestamp) VALUES (?, ?, ?, ?)`);
  stmt.run(device, lat, lon, ts, function(err){
    if (!err) {
      const row = { id: this.lastID, device, lat, lon, timestamp: ts };
      lastLocations[device] = row;
      io.emit('location', row);
    }
    stmt.finalize();
    res.json({ ok:true, received: raw });
  });
});

// Main /api/scan
app.post('/api/scan', (req, res) => {
  let b = parseRequestBody(req);
  console.log(`[${nowIso()}] /api/scan incoming raw:`, b);

  if (typeof b === 'string') {
    try {
      const parsed = JSON.parse(b);
      b = parsed;
      console.log('[DEBUG] Parsed raw string body to:', b);
    } catch (e) {}
  }

  if (!b || typeof b !== 'object' || !b.tag_uid) {
    console.warn(`[${nowIso()}] /api/scan invalid payload`, b);
    return res.status(400).json({ ok:false, error:'Invalid payload: expected JSON object containing tag_uid', received: typeof b === 'object' ? b : String(b).slice(0,200) });
  }

  const lat = coerceNumber(b.lat);
  const lon = coerceNumber(b.lon);
  const entry = {
    tag_uid: String(b.tag_uid),
    device: b.device || 'unknown',
    source: b.source || 'unknown',
    lat: lat,
    lon: lon,
    timestamp: nowIso(),
    scan_ts: b.scan_ts || nowIso()
  };

  const stmt = db.prepare(`
    INSERT INTO scans (tag_uid, device, source, lat, lon, timestamp, scan_ts)
    VALUES (?, ?, ?, ?, ?, ?, ?)
  `);

  stmt.run(entry.tag_uid, entry.device, entry.source, entry.lat, entry.lon, entry.timestamp, entry.scan_ts, function(err){
    if (err) {
      console.error(`[${nowIso()}] DB insert error (scan):`, err);
      return res.status(500).json({ ok:false, error:'DB error', details: err.message });
    }
    const saved = { id: this.lastID, ...entry };
    lastSeen[entry.tag_uid] = saved;
    db.get('SELECT * FROM scans WHERE id=?', [this.lastID], (err2, row) => {
      if (!err2 && row) io.emit('scan', row);
      console.log(`[${nowIso()}] /api/scan saved:`, saved.tag_uid);
      res.json({ ok:true, entry: row || saved });
    });
  });

  stmt.finalize();
});

app.all('/api/scan', (req, res, next) => {
  if (req.method !== 'POST') {
    return res.status(405).json({ ok:false, error:'Method Not Allowed. Use POST to /api/scan' });
  }
  next();
});

app.post('/api/location', (req,res) => {
  let b = parseRequestBody(req);
  if (typeof b === 'string') {
    try { b = JSON.parse(b); } catch(e){}
  }
  const lat = coerceNumber(b.lat);
  const lon = coerceNumber(b.lon);
  if (lat === null || lon === null) return res.status(400).json({ ok:false, error:'lat and lon required (numbers or numeric strings)' });
  const device = b.device || 'mobile-web';
  const ts = b.ts || nowIso();
  const stmt = db.prepare(`INSERT INTO locations (device, lat, lon, timestamp) VALUES (?, ?, ?, ?)`);
  stmt.run(device, lat, lon, ts, function(err){
    if (err) {
      console.error(`[${nowIso()}] DB insert error (loc):`, err);
      return res.status(500).json({ ok:false, error:'DB error' });
    }
    const row = { id: this.lastID, device, lat, lon, timestamp: ts };
    lastLocations[device] = row;
    io.emit('location', row);
    res.json({ ok:true, entry: row });
  });
  stmt.finalize();
});

app.get('/api/last', (req,res) => res.json({ ok:true, lastSeen, lastLocations }));

app.get('/api/events', (req, res) => {
  const limit = Math.min(parseInt(req.query.limit || "200",10), 5000);
  const offset = Math.max(parseInt(req.query.offset || "0",10), 0);
  db.all(`SELECT * FROM scans ORDER BY id DESC LIMIT ? OFFSET ?`, [limit, offset], (err, rows) => {
    if (err) return res.status(500).json({ ok:false, error:'DB error' });
    res.json({ ok:true, events: rows });
  });
});

app.get('/api/locations', (req,res) => {
  const limit = Math.min(parseInt(req.query.limit || "100",10), 2000);
  db.all(`SELECT * FROM locations ORDER BY id DESC LIMIT ?`, [limit], (err, rows) => {
    if (err) return res.status(500).json({ ok:false, error:'DB error' });
    res.json({ ok:true, locations: rows });
  });
});

app.get('/export.csv', (req,res) => {
  db.all(`SELECT * FROM scans ORDER BY id ASC`, [], (err, rows) => {
    if (err) return res.status(500).send("DB error");
    res.setHeader('Content-Disposition', 'attachment; filename="scans.csv"');
    res.setHeader('Content-Type', 'text/csv');
    res.write('id,tag_uid,device,source,lat,lon,timestamp,scan_ts\n');
    rows.forEach(r => {
      const line = [
        r.id,
        `"${String(r.tag_uid).replace(/"/g,'"')}"`,
        `"${String(r.device||'').replace(/"/g,'"')}"`,
        `"${String(r.source||'').replace(/"/g,'"')}"`,
        r.lat !== null ? r.lat : '',
        r.lon !== null ? r.lon : '',
        `"${String(r.timestamp).replace(/"/g,'"')}"`,
        `"${String(r.scan_ts||'').replace(/"/g,'"')}"` 
      ].join(',');
      res.write(line + '\n');
    });
    res.end();
  });
});

app.get('/export.xlsx', async (req,res) => {
  db.all(`SELECT * FROM scans ORDER BY id ASC`, [], async (err, rows) => {
    if (err) return res.status(500).send("DB error");
    const workbook = new ExcelJS.Workbook();
    const sheet = workbook.addWorksheet('Scans');
    sheet.columns = [
      { header: 'ID', key:'id', width:8 },
      { header: 'Tag UID', key:'tag_uid', width:30 },
      { header: 'Device', key:'device', width:20 },
      { header: 'Source', key:'source', width:15 },
      { header: 'Latitude', key:'lat', width:12 },
      { header: 'Longitude', key:'lon', width:12 },
      { header: 'Timestamp', key:'timestamp', width:25 },
      { header: 'Scan Timestamp', key:'scan_ts', width:25 }
    ];
    rows.forEach(r => sheet.addRow(r));
    res.setHeader('Content-Type','application/vnd.openxmlformats-officedocument.spreadsheetml.sheet');
    res.setHeader('Content-Disposition','attachment; filename="scans.xlsx"');
    await workbook.xlsx.write(res);
    res.end();
  });
});

app.get('/health', (req,res) => res.json({ ok:true, uptime: process.uptime(), time: nowIso() }));

app.post('/api/clear', (req,res) => {
  db.run('DELETE FROM scans', (err) => {
    if (err) return res.status(500).json({ ok:false, error:'Failed to clear scans' });
    db.run('DELETE FROM locations', (err2) => {
      if (err2) return res.status(500).json({ ok:false, error:'Failed to clear locations' });
      Object.keys(lastSeen).forEach(k => delete lastSeen[k]);
      Object.keys(lastLocations).forEach(k => delete lastLocations[k]);
      io.emit('cleared', {});
      res.json({ ok:true, message:'All data cleared' });
    });
  });
});

app.get('/', (req,res) => res.sendFile(path.join(__dirname,'public','index.html')));

// socket.io
io.on('connection', socket => {
  console.log(`[${nowIso()}] socket connected: ${socket.id}`);
  socket.emit('initial', { lastSeen, lastLocations });
});

// JSON 404 + error handlers
app.use((req,res,next) => {
  const wantsJSON = req.headers.accept && req.headers.accept.indexOf('application/json') !== -1;
  if (req.path.startsWith('/api') || wantsJSON) {
    return res.status(404).json({ ok:false, error:'Not Found', path: req.path });
  }
  next();
});
app.use((err, req, res, next) => {
  console.error('Unhandled error:', err && err.stack ? err.stack : err);
  const wantsJSON = req.headers.accept && req.headers.accept.indexOf('application/json') !== -1;
  if (req.path.startsWith('/api') || wantsJSON) {
    return res.status(500).json({ ok:false, error:'Server error', message: err.message || String(err) });
  }
  res.status(500).send('<h1>Server error</h1><pre>' + String(err) + '</pre>');
});

// Start server with fallback if preferred host is not available
const DEFAULT_PORT = Number(process.env.PORT || 3000);
// Preferred host (you can change or provide via env HOST), but we'll fallback to 0.0.0.0 if unavailable
const PREFERRED_HOST = process.env.HOST || '10.194.149.235';
const FALLBACK_HOST = '0.0.0.0';

function startServer(port, hostToTry) {
  server.listen(port, hostToTry)
    .once('listening', () => {
      const addr = server.address();
      console.log(`[${nowIso()}] Server listening at http://${addr.address}:${addr.port}`);
      console.log(`[${nowIso()}] Accessible on LAN at http://${getLocalIP()}:${addr.port}`);
    })
    .once('error', (err) => {
      console.error(`[${nowIso()}] Server error:`, err);
      if ((err.code === 'EADDRNOTAVAIL' || err.code === 'EACCES' || err.code === 'EADDRINUSE') && hostToTry !== FALLBACK_HOST) {
        console.warn(`[${nowIso()}] Could not bind to ${hostToTry}:${port} (code=${err.code}). Falling back to ${FALLBACK_HOST}:${port}`);
        // try fallback
        startServer(port, FALLBACK_HOST);
      } else if (err.code === 'EADDRINUSE') {
        console.warn(`[${nowIso()}] Port ${port} in use, trying ${port+1}...`);
        setTimeout(()=> startServer(port+1, hostToTry), 300);
      } else {
        console.error(`[${nowIso()}] Fatal server error; exiting.`);
        process.exit(1);
      }
    });
}

// Kick off with preferred host (will fallback to 0.0.0.0 if not available)
startServer(DEFAULT_PORT, PREFERRED_HOST);
