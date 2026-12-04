import { Link } from 'react-router-dom'
import { Compass, Home, Search } from 'lucide-react'

export default function NotFound() {
  return (
    <div className="max-w-2xl mx-auto px-4 py-16 sm:py-24 text-center anim-fade-up">
      <img src="/learnsphere-logo.webp" alt="LearnSphere AI logo" className="mx-auto h-20 w-20 rounded-3xl object-cover shadow-xl shadow-indigo-200 mb-6" />
      <p className="text-6xl font-extrabold bg-gradient-to-r from-indigo-600 via-violet-600 to-amber-500 bg-clip-text text-transparent mb-3">404</p>
      <h1 className="text-2xl font-bold mb-3">This page is off your learning path</h1>
      <p className="text-slate-500 mb-8">The page you are looking for does not exist or may have moved. Let the AI guide you back to the right course.</p>
      <div className="flex flex-wrap justify-center gap-3">
        <Link to="/" className="btn-primary"><Home size={18} /> Back to Home</Link>
        <Link to="/recommend" className="btn-accent"><Search size={18} /> Find My Courses</Link>
      </div>
      <p className="mt-10 inline-flex items-center gap-2 text-sm text-slate-400"><Compass size={16} className="text-amber-500" /> LearnSphere AI — Your Personal Path to the Right Free Course</p>
    </div>
  )
}
