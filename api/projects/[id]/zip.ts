import fs from 'fs';
import { createRequire } from 'module';
import { findProjectById, getProjectBasePath } from '../../../src/lib/projectData';

const require = createRequire(import.meta.url);
const archiver = require('archiver');

export default function handler(req: any, res: any) {
  if (req.method !== 'GET') {
    res.setHeader('Allow', 'GET');
    return res.status(405).json({ error: 'Method not allowed' });
  }

  const id = Array.isArray(req.query.id) ? req.query.id[0] : req.query.id;
  if (!id) return res.status(400).json({ error: 'missing project id' });

  const project = findProjectById(id);
  if (!project) return res.status(404).json({ error: 'not found' });

  const basePath = getProjectBasePath(project);
  if (!fs.existsSync(basePath)) return res.status(404).json({ error: 'project files not found' });

  res.setHeader('Content-Disposition', `attachment; filename="${project.id}.zip"`);
  res.setHeader('Content-Type', 'application/zip');

  const archive = archiver('zip', { zlib: { level: 9 } });
  archive.on('error', (error: Error) => {
    if (!res.headersSent) {
      res.status(500).json({ error: error.message });
    } else {
      res.end();
    }
  });

  archive.pipe(res);
  archive.directory(basePath, false);
  archive.finalize();
}
