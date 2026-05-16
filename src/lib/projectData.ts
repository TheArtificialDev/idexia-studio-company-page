import fs from 'fs';
import path from 'path';

export interface ProjectManifestEntry {
  id: string;
  displayName: string;
  path: string;
  readme?: string | null;
  docs?: string[];
}

export interface ProjectFileNode {
  name: string;
  type: 'directory' | 'file';
  path: string;
  size?: number;
  children?: ProjectFileNode[];
}

export function getProjectsManifestPath() {
  return path.join(process.cwd(), 'public', 'projects', 'index.json');
}

export function readProjectManifest(): ProjectManifestEntry[] {
  const manifestPath = getProjectsManifestPath();
  if (!fs.existsSync(manifestPath)) return [];

  const json = fs.readFileSync(manifestPath, 'utf-8');
  return JSON.parse(json) as ProjectManifestEntry[];
}

export function findProjectById(id: string) {
  return readProjectManifest().find((project) => project.id === id);
}

export function getProjectBasePath(project: ProjectManifestEntry) {
  return path.join(process.cwd(), 'public', project.path.replace(/^\//, ''));
}

export function buildFileTree(dir: string, baseDir: string): ProjectFileNode[] {
  const entries = fs.readdirSync(dir, { withFileTypes: true });

  return entries.map((entry) => {
    const fullPath = path.join(dir, entry.name);
    const relativePath = path.relative(baseDir, fullPath).split(path.sep).join('/');

    if (entry.isDirectory()) {
      return {
        name: entry.name,
        type: 'directory',
        path: relativePath,
        children: buildFileTree(fullPath, baseDir),
      };
    }

    return {
      name: entry.name,
      type: 'file',
      path: relativePath,
      size: fs.statSync(fullPath).size,
    };
  });
}
