import fs from 'fs';
import { buildFileTree, findProjectById, getProjectBasePath } from '../../../src/lib/projectData';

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

  try {
    const tree = buildFileTree(basePath, basePath);
    return res.json({ files: tree, baseUrl: project.path });
  } catch (error) {
    return res.status(500).json({ error: 'failed to read files' });
  }
}
