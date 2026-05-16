import React from 'react';
import { motion } from 'motion/react';
import { ArrowRight, ExternalLink } from 'lucide-react';
import { type Project, PROJECTS } from '@/src/constants';
import { cn } from '@/src/lib/utils';

export function ProjectCard({ project, className }: { project: Project; className?: string }) {
  return (
    <motion.div 
      initial={{ opacity: 0, y: 20 }}
      whileInView={{ opacity: 1, y: 0 }}
      viewport={{ once: true }}
      className={cn("group glass rounded-3xl overflow-hidden glass-hover", className)}
    >
      <div className="aspect-[16/10] overflow-hidden relative">
        <img 
          src={project.image} 
          alt={project.title}
          className="w-full h-full object-cover transition-transform duration-700 grayscale group-hover:grayscale-0 group-hover:scale-105"
        />
        <div className="absolute top-6 left-6">
          <span className="px-3 py-1 glass rounded-full text-[10px] font-bold uppercase tracking-[0.2em] text-white">
            {project.category}
          </span>
        </div>
      </div>
      <div className="p-6 md:p-8">
        <div className="flex items-start justify-between mb-4">
          <h3 className="font-display font-bold text-xl md:text-2xl tracking-tight pr-4">{project.title}</h3>
          <span className="text-[10px] font-bold uppercase tracking-widest text-zinc-500">{project.platform}</span>
        </div>
        <p className="text-zinc-400 text-sm mb-6 md:mb-8 leading-relaxed line-clamp-3 md:line-clamp-2">
          {project.description}
        </p>
        <div className="flex flex-wrap gap-2 mb-8 md:mb-10">
          {project.tags.map(tag => (
            <span key={tag} className="text-[10px] font-bold uppercase tracking-widest text-zinc-500 border border-white/5 px-2 py-1 rounded-md">
              {tag}
            </span>
          ))}
        </div>
        <button className="w-full py-3.5 md:py-4 rounded-xl bg-white text-black text-xs font-bold uppercase tracking-widest flex items-center justify-center gap-2 transition-all hover:bg-zinc-200">
          View Prototype <ArrowRight size={14} />
        </button>
      </div>
    </motion.div>
  );
}
