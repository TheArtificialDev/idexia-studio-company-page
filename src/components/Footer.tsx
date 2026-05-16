import { Link } from 'react-router-dom';
import { Github, Twitter, Linkedin } from 'lucide-react';

export default function Footer() {
  return (
    <footer className="border-t border-white/5 bg-zinc-950 py-20 px-6">
      <div className="max-w-7xl mx-auto grid grid-cols-1 md:grid-cols-4 gap-16">
        <div className="col-span-1 md:col-span-2">
          <Link to="/" className="flex items-center gap-3 mb-8">
            <div className="w-8 h-8 rounded-lg bg-white flex items-center justify-center overflow-hidden">
              <img src="/logo.svg" alt="Idexia Studio" className="w-full h-full object-contain p-1" />
            </div>
            <span className="font-display font-bold text-xl tracking-tighter uppercase font-light tracking-tighter">IDEXIA STUDIO</span>
          </Link>
          <p className="text-zinc-500 max-w-sm mb-8 leading-relaxed">
            A launchpad for experimental mobile applications and specialized digital tools across various formats.
          </p>
          <div className="flex items-center gap-6">
            <a href="#" className="text-zinc-500 hover:text-white transition-colors">
              <Twitter size={18} />
            </a>
            <a href="#" className="text-zinc-500 hover:text-white transition-colors">
              <Github size={18} />
            </a>
            <a href="#" className="text-zinc-500 hover:text-white transition-colors">
              <Linkedin size={18} />
            </a>
          </div>
        </div>

        <div>
          <div className="label-caps mb-8 text-zinc-400">Navigation</div>
          <ul className="space-y-4 text-xs font-bold uppercase tracking-[0.2em]">
            <li><Link to="/projects" className="text-zinc-500 hover:text-white transition-colors">Showcase</Link></li>
            <li><Link to="/contact" className="text-zinc-500 hover:text-white transition-colors">Capabilities</Link></li>
            <li><Link to="/blog" className="text-zinc-500 hover:text-white transition-colors">Journal</Link></li>
            <li><Link to="/contact" className="text-zinc-500 hover:text-white transition-colors">Contact</Link></li>
          </ul>
        </div>

        <div>
          <div className="label-caps mb-8 text-zinc-400">Legal Documents</div>
          <ul className="space-y-4 text-xs font-bold uppercase tracking-[0.2em]">
            <li><Link to="/privacy" className="text-zinc-500 hover:text-white transition-colors">Privacy Policy</Link></li>
            <li><Link to="/terms" className="text-zinc-500 hover:text-white transition-colors">Terms of Service</Link></li>
            <li><a href="#" className="text-zinc-500 hover:text-white transition-colors">Store Verification</a></li>
          </ul>
        </div>
      </div>
      
      <div className="max-w-7xl mx-auto mt-20 pt-12 border-t border-white/5 flex flex-col md:flex-row justify-between items-center gap-6">
        <div className="text-zinc-600 text-[10px] uppercase tracking-[0.25em] font-bold">
          © {new Date().getFullYear()} IDEXIA STUDIO. ALL RIGHTS RESERVED.
        </div>
        <div className="text-zinc-500 text-[10px] uppercase tracking-[0.1em]">
          PRECISION DESIGNED BY IDEXIA
        </div>
      </div>
    </footer>
  );
}
