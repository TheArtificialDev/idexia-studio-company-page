export interface Project {
  id: string;
  title: string;
  description: string;
  category: string;
  platform: 'iOS' | 'Android' | 'Web' | 'Desktop' | 'Cross-platform';
  url?: string;
  image: string;
  tags: string[];
}

export interface Service {
  id: string;
  title: string;
  description: string;
  icon: string;
}

export interface BlogPost {
  id: string;
  title: string;
  date: string;
  excerpt: string;
  content: string;
  slug: string;
}

export const PROJECTS: Project[] = [
  {
    id: 'flow',
    title: 'Flow',
    description: 'Intelligent scheduling that analyzes your habits to suggest the optimal time for every task in your day.',
    category: 'Mobile App',
    platform: 'Cross-platform',
    image: 'https://images.unsplash.com/photo-1506784983877-45594efa4cbe?auto=format&fit=crop&q=80&w=800',
    tags: ['React Native', 'Algorithms', 'UX']
  },
  {
    id: 'settleup',
    title: 'SettleUp',
    description: 'A social finance tool that simplifies group debts by calculating net balances and settling accounts instantly.',
    category: 'Mobile App',
    platform: 'iOS',
    image: 'https://images.unsplash.com/photo-1554224155-672d80483853?auto=format&fit=crop&q=80&w=800',
    tags: ['Fintech', 'SwiftUI', 'Social']
  },
  {
    id: 'devpath',
    title: 'DevPath',
    description: 'Personalized curriculum generator that transforms your learning goals into actionable tasks and schedules.',
    category: 'Mobile App',
    platform: 'Android',
    image: 'https://images.unsplash.com/photo-1516116216624-53e697fedbea?auto=format&fit=crop&q=80&w=800',
    tags: ['Education', 'Kotlin', 'Productivity']
  },
  {
    id: 'reimagine',
    title: 'Reimagine AI',
    description: 'Advanced image synthesis tool that allows users to transform photos using curated aesthetic presets.',
    category: 'Mobile App',
    platform: 'Cross-platform',
    image: 'https://images.unsplash.com/photo-1550684848-fac1c5b4e853?auto=format&fit=crop&q=80&w=800',
    tags: ['Gen AI', 'Image Processing', 'Creative']
  },
  {
    id: 'bookify',
    title: 'Bookify',
    description: 'The ultimate repository for non-fiction authors to capture, structure, and implement knowledge from their drafts.',
    category: 'SaaS',
    platform: 'Web',
    image: 'https://images.unsplash.com/photo-1456513080510-7bf3a84b82f8?auto=format&fit=crop&q=80&w=800',
    tags: ['Authors', 'Knowledge Mgmt', 'React']
  },
  {
    id: 'fictional',
    title: 'Fictional',
    description: 'A comprehensive world-building engine for fiction writers to define lore, geography, and characters before the first word.',
    category: 'SaaS',
    platform: 'Web',
    image: 'https://images.unsplash.com/photo-1519681393784-d120267933ba?auto=format&fit=crop&q=80&w=800',
    tags: ['Fiction', 'Creative Writing', 'Cloud']
  },
  {
    id: 'pathfinder',
    title: 'Pathfinder',
    description: 'An AI-powered cognitive assistant designed to accelerate the learning process through adaptive feedback loops.',
    category: 'SaaS',
    platform: 'Web',
    image: 'https://images.unsplash.com/photo-1485827404703-89b55fcc595e?auto=format&fit=crop&q=80&w=800',
    tags: ['AI', 'EdTech', 'Machine Learning']
  }
];

export const SERVICES: Service[] = [
  {
    id: 's1',
    title: 'Mobile App Development',
    description: 'Crafting high-performance native and cross-platform mobile applications with a focus on UX.',
    icon: 'Smartphone'
  },
  {
    id: 's2',
    title: 'UI/UX Design',
    description: 'Creating minimalist, intuitive interfaces that follow modern design principles and glassmorphism.',
    icon: 'Layout'
  },
  {
    id: 's3',
    title: 'Brand Identity',
    description: 'Developing cohesive visual languages for digital products that resonate with users.',
    icon: 'Framer'
  }
];

export const BLOG_POSTS: BlogPost[] = [
  {
    id: 'b1',
    title: 'Building Idexia Studio: The Journey',
    date: '2024-05-20',
    excerpt: 'How I started my solo journey and what I learned in the first year.',
    content: 'Long content about the journey...',
    slug: 'building-idexia-studio'
  }
];
