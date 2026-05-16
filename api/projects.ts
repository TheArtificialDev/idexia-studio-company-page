import fs from 'fs';
import { getProjectsManifestPath } from '../src/lib/projectData';

export default function handler(req: any, res: any) {
  if (req.method !== 'GET') {
    res.setHeader('Allow', 'GET');
    return res.status(405).json({ error: 'Method not allowed' });
  }

  const manifestPath = getProjectsManifestPath();
  if (!fs.existsSync(manifestPath)) return res.status(404).json([]);

  try {
    const json = fs.readFileSync(manifestPath, 'utf-8');
    const data = JSON.parse(json);
    return res.json(data);
  } catch (error) {
    return res.status(500).json({ error: 'failed to read manifest' });
  }
}
