import React, { useEffect, useState } from 'react';
import { useParams, Link } from 'react-router-dom';
import ReactMarkdown from 'react-markdown';

type PublicProject = {
  id: string;
  displayName: string;
  path: string;
  readme?: string | null;
  docs?: string[];
};

export default function ProjectDetail() {
  const { id } = useParams();
  const [project, setProject] = useState<PublicProject | null>(null);
  const [readme, setReadme] = useState<string | null>(null);
  const [filesTree, setFilesTree] = useState<any[]>([]);
  const [baseUrl, setBaseUrl] = useState<string | null>(null);

  useEffect(() => {
    // Fetch manifest and file tree from the server API
    fetch(`/api/projects`)
      .then(r => r.json())
      .then((list: PublicProject[]) => {
        const p = list.find(x => x.id === id);
        setProject(p ?? null);
        return p ?? null;
      })
      .then((p) => {
        if (p) {
          // fetch README if available via manifest
          if ((p as any).readme) {
            fetch((p as any).readme).then(r => r.text()).then(t => setReadme(t)).catch(() => setReadme(null));
          }
          // fetch file tree
          fetch(`/api/projects/${id}/files`).then(r => r.json()).then(data => {
            setFilesTree(data.files || []);
            setBaseUrl(data.baseUrl || p.path);
          }).catch(() => { setFilesTree([]); setBaseUrl(p.path); });
        }
      })
      .catch(() => setProject(null));
  }, [id]);

  if (!project) return (
    <div className="pt-36 px-4 max-w-4xl mx-auto">
      <h2 className="font-display text-3xl font-bold">Project not found</h2>
      <p className="text-zinc-400 mt-4">We couldn't locate that project. <Link to="/projects" className="text-white underline">Back to projects</Link></p>
    </div>
  );

  function renderList(items: any[], parent = '') {
    return (
      <ul className="ml-4">
        {items.map(it => (
          <li key={parent + '/' + it.path} className="mb-1">
            {it.type === 'file' ? (
              <div className="flex items-center justify-between">
                <a href={`${baseUrl}/${it.path}`} className="underline text-sm break-all">{it.name}</a>
                <a href={`${baseUrl}/${it.path}`} download className="text-xs text-zinc-400 ml-4">Download</a>
              </div>
            ) : (
              <details>
                <summary className="cursor-pointer font-medium">{it.name}</summary>
                {renderList(it.children || [], parent + '/' + it.path)}
              </details>
            )}
          </li>
        ))}
      </ul>
    );
  }

  return (
    <div className="pt-36 px-4 max-w-5xl mx-auto">
      <div className="mb-8">
        <h1 className="font-display text-4xl font-bold mb-2">{project.displayName}</h1>
        <div className="flex gap-4 items-center text-sm text-zinc-500">
          <span className="uppercase tracking-widest">Public project</span>
          <a href={project.path} className="underline">Browse files</a>
        </div>
      </div>

      <div className="glass rounded-2xl p-8">
        {readme ? (
          <article className="prose prose-invert max-w-none">
            <ReactMarkdown>{readme}</ReactMarkdown>
          </article>
        ) : (
          <div className="text-zinc-400">No README available for this project. Browse the files directly <a href={project.path} className="underline">here</a>.</div>
        )}

        {/* File tree */}
        <div className="mt-6">
          <h4 className="font-bold mb-3">Files</h4>
          {filesTree.length > 0 ? renderList(filesTree) : <div className="text-zinc-500">No files found.</div>}
        </div>

        <div className="mt-6">
          <a href={`/api/projects/${id}/zip`} className="inline-block py-2 px-4 bg-white text-black rounded-md font-bold">Download ZIP</a>
        </div>
      </div>

      {project.docs && project.docs.length > 0 && (
        <div className="mt-8">
          <h3 className="font-bold mb-3">Documentation</h3>
          <ul className="list-disc ml-5 text-zinc-400">
            {project.docs.map(doc => (
              <li key={doc}><a href={doc} className="underline">{doc.split('/').pop()}</a></li>
            ))}
          </ul>
        </div>
      )}

    </div>
  );
}
