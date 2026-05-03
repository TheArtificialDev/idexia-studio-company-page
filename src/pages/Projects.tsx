import { motion } from 'motion/react';
import { PROJECTS } from '@/src/constants';
import { ProjectCard } from '@/src/components/ProjectCard';

export function ProjectsPage() {
  return (
    <div className="pt-40 pb-24 px-6 max-w-7xl mx-auto">
      <div className="mb-20">
        <div className="label-caps mb-6 text-zinc-500">Inventory</div>
        <h1 className="font-display text-6xl md:text-8xl font-bold tracking-tighter mb-8 uppercase">Showcase.</h1>
        <p className="text-xl text-zinc-400 max-w-2xl leading-relaxed italic border-l border-zinc-800 pl-6">
          A collection of high-utility digital instruments, spanning financial tracking, productivity systems, and experimental interfaces.
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-12">
        {PROJECTS.map((project) => (
          <ProjectCard key={project.id} project={project} />
        ))}
      </div>
      
      <div className="mt-32 p-16 glass rounded-[40px] text-center border-dashed border-2 border-white/5">
        <h3 className="font-display text-2xl font-bold mb-4 tracking-tight">R&D PHASE</h3>
        <p className="text-zinc-500 max-w-md mx-auto">Multiple projects are currently in the laboratory, undergoing optimization for spatial computing and neural interfaces.</p>
      </div>
    </div>
  );
}
