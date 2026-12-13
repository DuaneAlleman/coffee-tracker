const http = require('http');
const fs = require('fs');
const path = require('path');

const PORT = 8080;
const DATA_FILE = path.join(__dirname, 'data', 'coffee-data.json');
const CAFFEINE_FILE = path.join(__dirname, 'data', 'caffeine-data.json');
const HTML_FILE = path.join(__dirname, 'index.html');
const ICON_FILE = path.join(__dirname, 'icon.png');

if (!fs.existsSync(DATA_FILE)) fs.writeFileSync(DATA_FILE, '[]', 'utf8');
if (!fs.existsSync(CAFFEINE_FILE)) fs.writeFileSync(CAFFEINE_FILE, '[]', 'utf8');

function normalizeDateIso(raw) {
  const str = String(raw || '').trim();
  if (/^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])$/.test(str)) {
    return str;
  }
  const parsed = new Date(str);
  const d = !isNaN(parsed.getTime()) ? parsed : new Date();
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
}

const server = http.createServer((req, res) => {
  const requiredToken = process.env.AUTH_TOKEN;
  if (requiredToken && req.url.startsWith('/api/')) {
    const authHeader = req.headers['authorization'] || '';
    if (authHeader !== `Bearer ${requiredToken}`) {
      res.writeHead(401, { 'Content-Type': 'application/json' });
      return res.end(JSON.stringify({ error: 'Unauthorized' }));
    }
  }

  if (req.url === '/api/data' && req.method === 'GET') {
    res.writeHead(200, { 'Content-Type': 'application/json' });
    return res.end(fs.readFileSync(DATA_FILE, 'utf8'));
  }

  if (req.url === '/api/data' && req.method === 'POST') {
    let body = '';
    req.on('data', chunk => { body += chunk; });
    req.on('end', () => {
      try {
        JSON.parse(body);
        fs.writeFileSync(DATA_FILE, body, 'utf8');
        res.writeHead(200, { 'Content-Type': 'application/json' });
        res.end(JSON.stringify({ status: 'saved' }));
      } catch (e) {
        res.writeHead(400, { 'Content-Type': 'application/json' });
        res.end(JSON.stringify({ error: 'Invalid JSON payload' }));
      }
    });
    return;
  }

  if (req.url === '/api/caffeine' && req.method === 'GET') {
    res.writeHead(200, { 'Content-Type': 'application/json' });
    return res.end(fs.readFileSync(CAFFEINE_FILE, 'utf8'));
  }

  if (req.url === '/api/caffeine' && req.method === 'POST') {
    let body = '';
    req.on('data', chunk => { body += chunk; });
    req.on('end', () => {
      try {
        const payload = JSON.parse(body);
        let list = JSON.parse(fs.readFileSync(CAFFEINE_FILE, 'utf8'));
        if (Array.isArray(payload)) {
          list = payload;
        } else if (payload) {
          const cleanDate = normalizeDateIso(payload.date);
          const parsedShots = parseFloat(payload.shots);
          const rawMg = Math.round(parseFloat(payload.mg) || 0);
          const shots = (!isNaN(parsedShots) && parsedShots > 0) ? parsedShots : Math.round((rawMg / 250) * 10) / 10;
          const mg = (!isNaN(parsedShots) && parsedShots > 0) ? Math.round(parsedShots * 250) : rawMg;
          const idx = list.findIndex(item => item.date === cleanDate);
          const entry = {
            date: cleanDate,
            mg,
            shots,
            source: payload.source || 'Apple Health',
            updatedAt: new Date().toISOString()
          };
          if (idx !== -1) list[idx] = entry;
          else list.unshift(entry);
        }
        fs.writeFileSync(CAFFEINE_FILE, JSON.stringify(list, null, 2), 'utf8');
        res.writeHead(200, { 'Content-Type': 'application/json' });
        res.end(JSON.stringify({ status: 'saved', count: list.length }));
      } catch (e) {
        res.writeHead(400, { 'Content-Type': 'application/json' });
        res.end(JSON.stringify({ error: 'Invalid JSON payload' }));
      }
    });
    return;
  }

  if (req.url === '/icon.png' || req.url === '/apple-touch-icon.png') {
    if (fs.existsSync(ICON_FILE)) {
      res.writeHead(200, { 'Content-Type': 'image/png' });
      return fs.createReadStream(ICON_FILE).pipe(res);
    }
  }

  if (req.url && req.url.startsWith('/api/version') && req.method === 'GET') {
    const mtime = fs.existsSync(HTML_FILE) ? String(Math.floor(fs.statSync(HTML_FILE).mtimeMs)) : '1';
    res.writeHead(200, {
      'Content-Type': 'application/json',
      'Cache-Control': 'no-cache, no-store, must-revalidate'
    });
    return res.end(JSON.stringify({ version: mtime }));
  }

  if (req.url && (req.url === '/' || req.url.startsWith('/?') || req.url.startsWith('/index.html'))) {
    res.writeHead(200, {
      'Content-Type': 'text/html; charset=utf-8',
      'Cache-Control': 'no-cache, no-store, must-revalidate',
      'Pragma': 'no-cache',
      'Expires': '0'
    });
    return res.end(fs.readFileSync(HTML_FILE, 'utf8'));
  }

  res.writeHead(404);
  res.end('Not Found');
});

server.listen(PORT, '0.0.0.0', () => {
  console.log(`Coffee Tracker running on port ${PORT}`);
});
