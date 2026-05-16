import { motion } from 'motion/react';
import { PROJECTS } from '@/src/constants';
import { ProjectCard } from '@/src/components/ProjectCard';
import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';

export function ProjectsPage() {
  const [publicProjects, setPublicProjects] = useState<Array<{ id: string; displayName: string; path: string; readme?: string | null }>>([]);
  const [thumbnails, setThumbnails] = useState<Record<string, string>>({});

  useEffect(() => {
    // fetch manifest from server
    fetch('/api/projects')
      .then(r => r.json())
      .then((list) => setPublicProjects(list))
      .catch(() => setPublicProjects([]));
  }, []);

  useEffect(() => {
    // probe for thumbnails for each public project
    publicProjects.forEach(p => {
      const candidates = [`${p.path}/thumbnail.png`, `${p.path}/screenshot.png`, `${p.path}/screenshot.jpg`];
      (async () => {
        for (const c of candidates) {
          try {
            const res = await fetch(c, { method: 'HEAD' });
            if (res.ok) {
              setThumbnails(prev => ({ ...prev, [p.id]: c }));
              return;
            }
          } catch (e) {
            // ignore
          }
        }
        setThumbnails(prev => ({ ...prev, [p.id]: '/logo.svg' }));
      })();
    });
  }, [publicProjects]);
  return (
    <div className="pt-36 md:pt-40 pb-24 px-4 md:px-6 max-w-7xl mx-auto">
      <div className="mb-16 md:mb-20">
        <div className="label-caps mb-5 md:mb-6 text-zinc-500">Inventory</div>
        <h1 className="font-display text-4xl sm:text-5xl md:text-8xl font-bold tracking-tighter mb-6 md:mb-8 uppercase">Showcase.</h1>
        <p className="text-base md:text-xl text-zinc-400 max-w-2xl leading-relaxed italic border-l border-zinc-800 pl-4 md:pl-6">
          A collection of high-utility digital instruments, spanning financial tracking, productivity systems, and experimental interfaces.
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8 md:gap-12">
        {PROJECTS.map((project) => (
          <ProjectCard key={project.id} project={project} />
        ))}

        {/* Public projects loaded from /public/projects/index.json */}
        {publicProjects?.map(p => (
          <motion.div key={p.id} initial={{ opacity: 0, y: 20 }} whileInView={{ opacity: 1, y: 0 }} viewport={{ once: true }} className="group glass rounded-3xl overflow-hidden glass-hover">
            <div className="aspect-[16/10] overflow-hidden relative">
              <img src={thumbnails[p.id] ?? '/logo.svg'} alt={p.displayName} className="w-full h-full object-cover grayscale" />
              <div className="absolute top-6 left-6">
                <span className="px-3 py-1 glass rounded-full text-[10px] font-bold uppercase tracking-[0.2em] text-white">Public</span>
              </div>
            </div>
            <div className="p-6 md:p-8">
              <div className="flex items-start justify-between mb-4">
                <h3 className="font-display font-bold text-xl md:text-2xl tracking-tight pr-4">{p.displayName}</h3>
                <span className="text-[10px] font-bold uppercase tracking-widest text-zinc-500">Files</span>
              </div>
              <p className="text-zinc-400 text-sm mb-6 md:mb-8 leading-relaxed">A public project packaged under the site's /projects directory. Browse files and documentation.</p>
              <div className="flex gap-2">
                <Link to={`/projects/${p.id}`} className="w-full py-3.5 rounded-xl bg-white text-black text-xs font-bold uppercase tracking-widest flex items-center justify-center gap-2">Open Project</Link>
                <a href={p.path} className="w-full py-3.5 rounded-xl border border-white/5 text-xs text-zinc-200 flex items-center justify-center">Browse Files</a>
              </div>
            </div>
          </motion.div>
        ))}
      </div>
      
      <div className="mt-20 md:mt-32 p-8 md:p-16 glass rounded-[32px] md:rounded-[40px] text-center border-dashed border-2 border-white/5">
        <h3 className="font-display text-xl md:text-2xl font-bold mb-4 tracking-tight">R&D PHASE</h3>
        <p className="text-zinc-500 max-w-md mx-auto text-sm md:text-base">Multiple projects are currently in the laboratory, undergoing optimization for spatial computing and neural interfaces.</p>
      </div>
    </div>
  );
}
