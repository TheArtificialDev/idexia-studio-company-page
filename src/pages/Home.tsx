import React from 'react';
import { motion } from 'motion/react';
import { ArrowRight, Sparkles, Layout, Smartphone, Palette, Code, Layers } from 'lucide-react';
import { PROJECTS, SERVICES } from '@/src/constants';
import { ProjectCard } from '@/src/components/ProjectCard';
import * as Icons from 'lucide-react';

export default function Home() {
  return (
    <div className="overflow-x-hidden">
      {/* Hero Section */}
      <section className="relative pt-36 pb-20 md:pt-64 md:pb-40 px-6">
        <div className="max-w-7xl mx-auto relative z-10">
          <motion.div
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8, ease: "easeOut" }}
          >
            <div className="label-caps mb-6 md:mb-8 text-zinc-500">Solo App Studio</div>
            <h1 className="text-[clamp(52px,12vw,160px)] leading-[0.82] font-light tracking-tighter text-zinc-100 mb-10 md:mb-12">
              CRAFTING<br/><span className="text-zinc-500">UTILITY.</span>
            </h1>
            <div className="flex flex-col md:flex-row md:items-end justify-between gap-8 md:gap-12">
              <p className="text-base md:text-xl text-zinc-400 max-w-md leading-relaxed italic border-l border-zinc-800 pl-6">
                A launchpad for experimental mobile applications and specialized digital tools across various formats.
              </p>
              <div className="flex flex-col sm:flex-row flex-wrap gap-4 md:gap-6">
                <button className="px-8 md:px-10 py-4 md:py-5 rounded-xl bg-white text-black font-bold text-xs uppercase tracking-widest hover:bg-zinc-200 transition-colors">
                  Explore Showcase
                </button>
                <button className="px-8 md:px-10 py-4 md:py-5 rounded-xl glass font-bold text-xs uppercase tracking-widest hover:bg-white/10 transition-colors">
                  Studio Updates
                </button>
              </div>
            </div>
          </motion.div>
        </div>

        {/* Decorative elements */}
          <div className="absolute inset-0 pointer-events-none overflow-hidden">
            <div className="absolute top-0 right-0 w-full h-full opacity-[0.03]">
              <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[150%] h-[150%] border-[1px] border-white rounded-full"></div>
            </div>
          </div>
      </section>

      {/* Featured Projects Grid */}
      <section className="section-padding border-t border-white/5">
        <div className="flex flex-col md:flex-row md:items-end justify-between mb-20">
          <div>
            <div className="label-caps mb-4">Latest Releases</div>
            <h2 className="font-display text-4xl md:text-6xl font-bold tracking-tight">Active Projects</h2>
          </div>
          <button className="mt-8 md:mt-0 glass px-8 py-3 rounded-full text-xs font-bold uppercase tracking-widest flex items-center gap-2 hover:bg-white/10 transition-all">
            Full Catalog <ArrowRight size={14} />
          </button>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-12">
          {PROJECTS.map((project) => (
            <ProjectCard key={project.id} project={project} />
          ))}
        </div>
      </section>

      {/* Services Section */}
      <section className="section-padding bg-zinc-900/20">
        <div className="grid grid-cols-12 gap-8 lg:gap-16">
          <div className="col-span-12 lg:col-span-5">
            <div className="label-caps mb-8">Studio Focus</div>
            <h2 className="font-display text-4xl md:text-5xl font-bold mb-8 leading-[1.1] tracking-tight">
              A synthesis of precision <span className="text-zinc-600">design</span> and technical <span className="text-zinc-600">rigor</span>.
            </h2>
            <p className="text-lg text-zinc-400 mb-12 leading-relaxed">
              We specialize in the intersection of aesthetics and functionality. Every pixel serves a purpose; every line of code enables utility.
            </p>
            <div className="space-y-4">
               {SERVICES.map((service) => (
                 <div key={service.id} className="p-8 glass rounded-3xl flex items-center gap-6 group hover:bg-white/10 transition-all">
                    <div className="w-12 h-12 glass rounded-xl flex items-center justify-center text-zinc-500 group-hover:text-white transition-colors">
                      {(Icons as any)[service.icon] && React.createElement((Icons as any)[service.icon], { size: 24 })}
                    </div>
                    <div>
                      <h3 className="font-bold text-sm uppercase tracking-wider mb-1">{service.title}</h3>
                      <p className="text-sm text-zinc-500">{service.description}</p>
                    </div>
                 </div>
               ))}
            </div>
          </div>
          
          <div className="hidden lg:flex lg:col-span-7 items-center justify-center relative">
            <div className="w-full aspect-video glass rounded-[40px] relative overflow-hidden flex items-center justify-center group">
               <div className="absolute inset-0 bg-gradient-to-br from-zinc-500/10 to-transparent"></div>
               <div className="text-[200px] font-black opacity-[0.02] tracking-tighter group-hover:scale-110 transition-transform duration-1000">IDEXIA</div>
               <div className="relative z-10 w-48 h-48 glass rounded-[32px] rotate-45 border-white/20 flex items-center justify-center">
                  <div className="w-32 h-32 glass rounded-full rotate-[-45deg] border-white/40"></div>
               </div>
            </div>
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="section-padding">
        <div className="glass rounded-[40px] p-12 md:p-24 text-center relative overflow-hidden">
          <div className="relative z-10">
            <h2 className="font-display text-4xl md:text-6xl font-bold mb-8">Let's build the future.</h2>
            <p className="text-lg md:text-xl text-neutral-500 mb-12 max-w-2xl mx-auto">
              If you have a bold idea or need a design-led development partner, I'm currently open to new collaborations.
            </p>
            <button className="px-10 py-5 rounded-full bg-neutral-900 text-white font-semibold text-lg hover:bg-neutral-800 transition-all scale-105 active:scale-100">
              Get in Touch
            </button>
          </div>
          {/* Background pattern */}
          <div className="absolute top-0 left-0 w-full h-full opacity-[0.03] pointer-events-none">
            <div className="absolute w-full h-full" style={{ backgroundImage: 'radial-gradient(#000 1px, transparent 1px)', backgroundSize: '40px 40px' }}></div>
          </div>
        </div>
      </section>
    </div>
  );
}
