import React from 'react';
import { Link, useLocation } from 'react-router-dom';
import { motion } from 'motion/react';
import { Menu, X } from 'lucide-react';
import { cn } from '@/src/lib/utils';

export default function Navbar() {
  const [isOpen, setIsOpen] = React.useState(false);
  const location = useLocation();

  const navLinks = [
    { name: 'Home', path: '/' },
    { name: 'Projects', path: '/projects' },
    { name: 'Blog', path: '/blog' },
    { name: 'Contact', path: '/contact' },
  ];

  return (
    <nav className="fixed top-0 left-0 right-0 z-50 px-6 py-4 md:bottom-auto md:top-0">
      <div className="max-w-7xl mx-auto">
        <div className="glass rounded-2xl md:rounded-full px-4 py-3 md:px-8 md:py-4 flex items-center justify-between md:justify-between">
          <Link to="/" className="hidden md:flex items-center gap-3 group">
            <div className="w-8 h-8 rounded-lg bg-white flex items-center justify-center overflow-hidden transition-transform group-hover:rotate-12">
              <img src="/logo.svg" alt="Idexia Studio" className="w-full h-full object-contain p-1" />
            </div>
            <span className="font-display font-bold text-xl tracking-tighter">IDEXIA</span>
          </Link>

          {/* Desktop Nav */}
          <div className="hidden md:flex items-center gap-10">
            {navLinks.map((link) => (
              <Link
                key={link.path}
                to={link.path}
                className={cn(
                  "text-[10px] font-bold uppercase tracking-[0.2em] transition-colors",
                  location.pathname === link.path ? "text-white" : "text-zinc-500 hover:text-white"
                )}
              >
                {link.name}
              </Link>
            ))}
          </div>

          {/* Mobile Toggle */}
          <button
            className="md:hidden p-2 text-zinc-400 hover:text-white transition-colors ml-auto"
            onClick={() => setIsOpen(!isOpen)}
            aria-label={isOpen ? 'Close navigation' : 'Open navigation'}
          >
            {isOpen ? <X size={20} /> : <Menu size={20} />}
          </button>
        </div>

        {/* Mobile Nav */}
        {isOpen && (
          <motion.div 
            initial={{ opacity: 0, y: -20 }}
            animate={{ opacity: 1, y: 0 }}
            className="md:hidden fixed bottom-4 left-4 right-4 glass rounded-[28px] p-3 flex items-center justify-between gap-2"
          >
            {navLinks.map((link) => (
              <Link
                key={link.path}
                to={link.path}
                onClick={() => setIsOpen(false)}
                className={cn(
                  "flex-1 text-center text-[10px] font-bold uppercase tracking-[0.18em] py-3 rounded-2xl transition-colors",
                  location.pathname === link.path ? "bg-white text-black" : "text-zinc-400 hover:text-white hover:bg-white/5"
                )}
              >
                {link.name}
              </Link>
            ))}
          </motion.div>
        )}
      </div>
    </nav>
  );
}
