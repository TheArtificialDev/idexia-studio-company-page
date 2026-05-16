import React from 'react';
import { motion } from 'motion/react';
import { BLOG_POSTS } from '@/src/constants';
import { Calendar, ArrowRight } from 'lucide-react';

export function BlogPage() {
  React.useEffect(() => {
    window.scrollTo(0, 0);
  }, []);

  return (
    <div className="pt-36 md:pt-40 pb-24 px-4 md:px-6 max-w-7xl mx-auto">
      <div className="mb-16 md:mb-20">
        <div className="label-caps mb-5 md:mb-6 text-zinc-500">Records</div>
        <h1 className="font-display text-4xl sm:text-5xl md:text-8xl font-bold tracking-tighter mb-6 md:mb-8 uppercase">Journal.</h1>
        <p className="text-base md:text-xl text-zinc-400 max-w-2xl leading-relaxed italic border-l border-zinc-800 pl-4 md:pl-6">
          Architectural reflections and logistical updates from the Idexia Solo Studio laboratory.
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-10 md:gap-16">
        {BLOG_POSTS.map(post => (
          <motion.div 
            key={post.id}
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            className="group cursor-pointer"
          >
            <div className="aspect-[16/9] glass rounded-3xl mb-6 md:mb-8 overflow-hidden relative glass-hover">
               <div className="absolute inset-0 bg-white/5 opacity-50"></div>
              <div className="absolute inset-0 flex items-center justify-center text-white transform group-hover:scale-110 transition-transform duration-700">
                <h3 className="font-display text-6xl md:text-9xl font-bold opacity-5 tracking-tighter">ARCHIVE</h3>
               </div>
            </div>
            <div className="flex items-center gap-4 text-[10px] font-bold uppercase tracking-[0.2em] text-zinc-500 mb-4">
              <Calendar size={14} />
              <span>{post.date}</span>
            </div>
            <h2 className="font-display text-3xl font-bold mb-6 tracking-tight group-hover:text-zinc-400 transition-colors">
              {post.title}
            </h2>
            <p className="text-zinc-500 mb-8 line-clamp-2 leading-relaxed">
              {post.excerpt}
            </p>
            <div className="inline-flex items-center gap-3 text-[10px] font-bold uppercase tracking-widest border-b border-white pb-1 hover:gap-5 transition-all">
              Access Entry <ArrowRight size={14} />
            </div>
          </motion.div>
        ))}
      </div>
    </div>
  );
}
