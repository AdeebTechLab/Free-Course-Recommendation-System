import { Link } from 'react-router-dom'
import { Heart, Sparkles, Brain, Database, Zap } from 'lucide-react'

const platforms = ['Coursera', 'edX', 'freeCodeCamp', 'Kaggle', 'Google', 'Microsoft Learn', 'Khan Academy', 'MIT OpenCourseWare', 'Udacity', 'AWS']

export default function Footer() {
  return (
    <footer className="relative mt-auto overflow-hidden text-slate-300">
      {/* rich gradient background */}
      <div className="absolute inset-0 bg-gradient-to-br from-slate-950 via-indigo-950 to-violet-950" />
      {/* soft glowing blobs */}
      <div className="pointer-events-none absolute -top-24 -left-24 h-72 w-72 rounded-full bg-indigo-600/30 blur-3xl" />
      <div className="pointer-events-none absolute -bottom-28 -right-16 h-80 w-80 rounded-full bg-fuchsia-600/20 blur-3xl" />
      <div className="pointer-events-none absolute top-1/3 left-1/2 h-56 w-56 rounded-full bg-cyan-500/10 blur-3xl" />
      {/* gradient hairline on top */}
      <div className="absolute inset-x-0 top-0 h-1 bg-gradient-to-r from-indigo-500 via-fuchsia-500 to-amber-400" />

      <div className="relative max-w-7xl mx-auto px-4 pt-14 pb-10 grid gap-10 md:grid-cols-4">
        {/* brand */}
        <div className="md:col-span-2">
          <div className="flex items-center gap-2 font-extrabold text-white text-xl mb-3">
            <img src="/learnsphere-logo.webp" alt="LearnSphere AI logo" className="h-10 w-10 rounded-xl object-cover shadow-lg shadow-indigo-900/50" />
            LearnSphere <span className="bg-gradient-to-r from-indigo-400 to-fuchsia-400 bg-clip-text text-transparent">AI</span>
          </div>
          <p className="text-sm leading-relaxed text-slate-400 max-w-md">AI-powered personalized recommendations for genuinely free online courses — matched to your skills, goals and experience level.</p>
          <div className="mt-5 flex flex-wrap gap-2">
            <span className="inline-flex items-center gap-1.5 rounded-full border border-white/10 bg-white/5 px-3 py-1 text-xs font-medium text-indigo-200"><Brain size={13} className="text-indigo-400" /> TF-IDF + Cosine Similarity</span>
            <span className="inline-flex items-center gap-1.5 rounded-full border border-white/10 bg-white/5 px-3 py-1 text-xs font-medium text-emerald-200"><Database size={13} className="text-emerald-400" /> MongoDB Atlas</span>
            <span className="inline-flex items-center gap-1.5 rounded-full border border-white/10 bg-white/5 px-3 py-1 text-xs font-medium text-amber-200"><Zap size={13} className="text-amber-400" /> FastAPI Backend</span>
          </div>
        </div>

        {/* quick links */}
        <div>
          <h4 className="font-semibold text-white mb-1">Quick Links</h4>
          <div className="mb-4 h-0.5 w-10 rounded bg-gradient-to-r from-indigo-500 to-fuchsia-500" />
          <ul className="space-y-2.5 text-sm">
            <li><Link to="/" className="text-slate-400 transition hover:text-white hover:pl-1">Home</Link></li>
            <li><Link to="/recommend" className="text-slate-400 transition hover:text-white hover:pl-1">Find My Courses</Link></li>
            <li><Link to="/recommend" className="text-slate-400 transition hover:text-white hover:pl-1">Top Categories</Link></li>
          </ul>
        </div>

        {/* platforms */}
        <div>
          <h4 className="font-semibold text-white mb-1">Free Platforms</h4>
          <div className="mb-4 h-0.5 w-10 rounded bg-gradient-to-r from-indigo-500 to-fuchsia-500" />
          <div className="flex flex-wrap gap-1.5">
            {platforms.map((p) => (
              <span key={p} className="rounded-full border border-white/10 bg-white/5 px-2.5 py-1 text-xs text-slate-300 transition hover:border-indigo-400/40 hover:bg-indigo-500/20 hover:text-white">{p}</span>
            ))}
          </div>
        </div>
      </div>

      {/* bottom bar */}
      <div className="relative border-t border-white/10 bg-black/30">
        <div className="max-w-7xl mx-auto px-4 py-4 flex flex-col sm:flex-row items-center justify-between gap-2 text-xs text-slate-400">
          <span>© {new Date().getFullYear()} LearnSphere AI — All recommended courses are free.</span>
          <span className="inline-flex items-center gap-1.5"><Sparkles size={13} className="text-fuchsia-400" /> Made with <Heart size={13} className="text-red-500 fill-red-500" /> for learners everywhere</span>
        </div>
      </div>
    </footer>
  )
}
