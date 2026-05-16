import "dotenv/config";
import express from "express";
import fs from 'fs';
import path from "path";
import { fileURLToPath } from "url";
import { createRequire } from "module";
import { createServer as createViteServer } from "vite";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const require = createRequire(import.meta.url);
const archiver = require('archiver');

const app = express();
const PORT = 3000;

app.use(express.json());

// Serve a manifest of public projects (reads public/projects/index.json)
app.get('/api/projects', (req, res) => {
  const manifestPath = path.join(process.cwd(), 'public', 'projects', 'index.json');
  if (!fs.existsSync(manifestPath)) return res.status(404).json([]);
  try {
    const json = fs.readFileSync(manifestPath, 'utf-8');
    const data = JSON.parse(json);
    res.json(data);
  } catch (err) {
    res.status(500).json({ error: 'failed to read manifest' });
  }
});

// List files for a given public project id
app.get('/api/projects/:id/files', (req, res) => {
  const id = req.params.id;
  const manifestPath = path.join(process.cwd(), 'public', 'projects', 'index.json');
  if (!fs.existsSync(manifestPath)) return res.status(404).json({ error: 'no manifest' });
  const list = JSON.parse(fs.readFileSync(manifestPath, 'utf-8')) as Array<any>;
  const project = list.find(p => p.id === id);
  if (!project) return res.status(404).json({ error: 'not found' });

  const base = path.join(process.cwd(), 'public', project.path.replace(/^\//, ''));
  if (!fs.existsSync(base)) return res.status(404).json({ error: 'project files not found' });

  function walk(dir: string, baseDir: string) {
    const entries = fs.readdirSync(dir, { withFileTypes: true });
    return entries.map(e => {
      const full = path.join(dir, e.name);
      const rel = path.relative(baseDir, full).split(path.sep).join('/');
      if (e.isDirectory()) return { name: e.name, type: 'directory', path: rel, children: walk(full, baseDir) };
      return { name: e.name, type: 'file', path: rel, size: fs.statSync(full).size };
    });
  }

  try {
    const tree = walk(base, base);
    res.json({ files: tree, baseUrl: project.path });
  } catch (err) {
    res.status(500).json({ error: 'failed to read files' });
  }
});

// Stream a zip of the project directory
app.get('/api/projects/:id/zip', (req, res) => {
  const id = req.params.id;
  const manifestPath = path.join(process.cwd(), 'public', 'projects', 'index.json');
  if (!fs.existsSync(manifestPath)) return res.status(404).json({ error: 'no manifest' });
  const list = JSON.parse(fs.readFileSync(manifestPath, 'utf-8')) as Array<any>;
  const project = list.find(p => p.id === id);
  if (!project) return res.status(404).json({ error: 'not found' });

  const base = path.join(process.cwd(), 'public', project.path.replace(/^\//, ''));
  if (!fs.existsSync(base)) return res.status(404).json({ error: 'project files not found' });

  res.setHeader('Content-Disposition', `attachment; filename="${project.id}.zip"`);
  res.setHeader('Content-Type', 'application/zip');

  const archive = archiver('zip', { zlib: { level: 9 } });
  archive.on('error', (err) => res.status(500).send({ error: err.message }));
  archive.pipe(res);
  archive.directory(base, false);
  archive.finalize();
});

// API Route for Contact Form
app.post("/api/contact", (req, res) => {
  const { name, email, subject, message } = req.body;
  
  console.log("New Inquiry Received:", { name, email, subject, message });

  res.status(200).json({ 
    success: true, 
    message: "Message received. We will get back to you shortly." 
  });
});

async function startServer() {
  // Vite middleware for development
  if (process.env.NODE_ENV !== "production") {
    const vite = await createViteServer({
      server: { middlewareMode: true },
      appType: "spa",
    });
    app.use(vite.middlewares);
  } else {
    // Production serving
    const distPath = path.join(process.cwd(), 'dist');
    app.use(express.static(distPath));
    app.get('*', (req, res) => {
      res.sendFile(path.join(distPath, 'index.html'));
    });
  }

  app.listen(PORT, "0.0.0.0", () => {
    console.log(`Idexia Studio server running on http://localhost:${PORT}`);
  });
}

// Only start the server if we're not in a serverless environment like Vercel
if (process.env.NODE_ENV !== 'production' || !process.env.VERCEL) {
  startServer();
}

export default app;
