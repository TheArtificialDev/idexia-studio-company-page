import React from 'react';
import { motion } from 'motion/react';
import { Mail, Send, MapPin, ExternalLink } from 'lucide-react';

export default function Contact() {
  const [formState, setFormState] = React.useState({
    name: '',
    email: '',
    subject: 'General Inquiry',
    message: ''
  });

  const [isSubmitting, setIsSubmitting] = React.useState(false);
  const [submitStatus, setSubmitStatus] = React.useState<'idle' | 'success' | 'error'>('idle');

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setIsSubmitting(true);
    setSubmitStatus('idle');

    try {
      const response = await fetch('/api/contact', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(formState),
      });

      if (response.ok) {
        setSubmitStatus('success');
        setFormState({ name: '', email: '', subject: 'General Inquiry', message: '' });
      } else {
        setSubmitStatus('error');
      }
    } catch (error) {
      console.error('Submission error:', error);
      setSubmitStatus('error');
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <div className="pt-32 pb-24 px-4 md:px-6 max-w-7xl mx-auto">
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-12 md:gap-16">
        <motion.div
          initial={{ opacity: 0, x: -20 }}
          animate={{ opacity: 1, x: 0 }}
        >
          <div className="label-caps mb-8 text-zinc-500">Contact</div>
          <h1 className="font-display text-4xl md:text-8xl font-bold tracking-tighter mb-10 md:mb-12 uppercase">Inquiry.</h1>
          <p className="text-base md:text-lg text-zinc-400 mb-10 md:mb-12 max-w-md leading-relaxed">
            Whether you want to collaborate on a new project or just have a question about my apps, I'd love to hear from you.
          </p>

          <div className="space-y-10">
            <div className="flex items-start gap-6">
              <div className="w-14 h-14 glass rounded-2xl flex items-center justify-center text-zinc-500">
                <Mail size={24} />
              </div>
              <div>
                <h4 className="label-caps mb-2 text-zinc-500">Direct Message</h4>
                <p className="text-xl font-display font-medium tracking-tight">hello@idexia.studio</p>
              </div>
            </div>
            
            <div className="flex items-start gap-6">
              <div className="w-14 h-14 glass rounded-2xl flex items-center justify-center text-zinc-500">
                <MapPin size={24} />
              </div>
              <div>
                <h4 className="label-caps mb-2 text-zinc-500">Studio HQ</h4>
                <p className="text-xl font-display font-medium tracking-tight">Digital Nomad / Remote</p>
              </div>
            </div>
          </div>
        </motion.div>

        <motion.div
          initial={{ opacity: 0, x: 20 }}
          animate={{ opacity: 1, x: 0 }}
          className="glass rounded-[32px] md:rounded-[40px] p-6 md:p-16"
        >
          <form onSubmit={handleSubmit} className="space-y-8">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
              <div className="space-y-3">
                <label className="label-caps px-1">Full Name</label>
                <input 
                  type="text" 
                  required
                  placeholder="John Doe"
                  className="w-full bg-white/5 border border-white/10 rounded-2xl px-6 py-4 focus:outline-none focus:ring-2 focus:ring-white/20 transition-all text-zinc-200 placeholder:text-zinc-700"
                  value={formState.name}
                  onChange={(e) => setFormState({...formState, name: e.target.value})}
                />
              </div>
              <div className="space-y-3">
                <label className="label-caps px-1">Email Address</label>
                <input 
                  type="email" 
                  required
                  placeholder="john@studio.com"
                  className="w-full bg-white/5 border border-white/10 rounded-2xl px-6 py-4 focus:outline-none focus:ring-2 focus:ring-white/20 transition-all text-zinc-200 placeholder:text-zinc-700"
                  value={formState.email}
                  onChange={(e) => setFormState({...formState, email: e.target.value})}
                />
              </div>
            </div>

            <div className="space-y-3">
              <label className="label-caps px-1">Reason for Entry</label>
              <select 
                className="w-full bg-white/5 border border-white/10 rounded-2xl px-6 py-4 focus:outline-none focus:ring-2 focus:ring-white/20 transition-all text-zinc-200 appearance-none select-none"
                value={formState.subject}
                onChange={(e) => setFormState({...formState, subject: e.target.value})}
              >
                <option value="General Inquiry">General Inquiry</option>
                <option value="Project Collaboration">Project Collaboration</option>
                <option value="App Support">App Support</option>
                <option value="Other">Other</option>
              </select>
            </div>

            <div className="space-y-3">
              <label className="label-caps px-1">Detailed Message</label>
              <textarea 
                required
                rows={6}
                placeholder="How can Idexia Studio contribute to your vision?"
                className="w-full bg-white/5 border border-white/10 rounded-2xl px-6 py-4 focus:outline-none focus:ring-2 focus:ring-white/20 transition-all resize-none text-zinc-200 placeholder:text-zinc-700"
                value={formState.message}
                onChange={(e) => setFormState({...formState, message: e.target.value})}
              />
            </div>

            <button 
              type="submit"
              disabled={isSubmitting}
              className="w-full py-5 bg-white text-black font-bold text-xs uppercase tracking-widest rounded-2xl flex items-center justify-center gap-3 hover:bg-zinc-200 transition-all active:scale-[0.98] disabled:opacity-50 disabled:cursor-not-allowed"
            >
              {isSubmitting ? 'Transmitting...' : submitStatus === 'success' ? 'Transmission Complete' : 'Dispatch Message'}
              {!isSubmitting && submitStatus !== 'success' && <Send size={16} />}
            </button>
            {submitStatus === 'success' && (
              <p className="text-center text-xs font-bold uppercase tracking-widest text-emerald-500">
                Data packet received successfully.
              </p>
            )}
            {submitStatus === 'error' && (
              <p className="text-center text-xs font-bold uppercase tracking-widest text-rose-500">
                Transmission failure. Please retry.
              </p>
            )}
          </form>
        </motion.div>
      </div>
    </div>
  );
}
