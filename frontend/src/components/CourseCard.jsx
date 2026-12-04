import { ExternalLink, BarChart3, Layers, Tag } from 'lucide-react'

const diffColor = { Beginner: 'bg-emerald-100 text-emerald-700', Intermediate: 'bg-amber-100 text-amber-700', Advanced: 'bg-red-100 text-red-700' }

export default function CourseCard({ course }) {
  const pct = course.similarity_score != null ? Math.round(course.similarity_score <= 1 ? course.similarity_score * 100 : course.similarity_score) : null
  const tags = Array.isArray(course.tags) ? course.tags : (typeof course.tags === 'string' ? course.tags.split(',').map(s=>s.trim()).filter(Boolean) : [])
  return (
    <div className="card group relative overflow-hidden flex flex-col hover:shadow-xl hover:-translate-y-1 transition duration-300"><div className="absolute inset-x-0 top-0 h-1 bg-gradient-to-r from-indigo-500 via-violet-500 to-amber-400 opacity-0 group-hover:opacity-100 transition" />
      <div className="flex items-start justify-between gap-2 mb-3">
        <span className="text-xs font-semibold px-2.5 py-1 rounded-full bg-indigo-100 text-indigo-700">{course.platform}</span>
        <span className="badge-free">{course.price_type || 'Free'}</span>
      </div>
      <h3 className="font-bold text-slate-900 group-hover:text-indigo-700 transition text-lg leading-snug mb-1">{course.title}</h3>
      <p className="text-xs text-slate-500 mb-2 flex items-center gap-3"><span className="inline-flex items-center gap-1"><Layers size={12}/>{course.subject}</span><span className={`px-2 py-0.5 rounded-full font-semibold ${diffColor[course.difficulty] || 'bg-slate-100'}`}>{course.difficulty}</span></p>
      <p className="text-sm text-slate-600 line-clamp-3 flex-1">{course.description}</p>
      {tags.length > 0 && <div className="flex flex-wrap gap-1.5 mt-3">{tags.slice(0,5).map((t,i)=><span key={i} className="inline-flex items-center gap-1 text-[11px] bg-slate-100 text-slate-600 px-2 py-0.5 rounded-full"><Tag size={10}/>{t}</span>)}</div>}
      {pct != null && <div className="mt-4"><div className="flex justify-between text-xs font-semibold mb-1"><span className="inline-flex items-center gap-1 text-amber-600"><BarChart3 size={12}/>Match Score</span><span className="text-amber-600">{pct}%</span></div><div className="h-2 bg-slate-100 rounded-full overflow-hidden"><div className="h-full bg-gradient-to-r from-amber-400 to-orange-500 rounded-full" style={{ width: `${pct}%` }} /></div></div>}
      <a href={course.url} target="_blank" rel="noopener noreferrer" className="btn-primary w-full mt-5 !py-2.5 text-sm">Open Course <ExternalLink size={16}/></a>
    </div>
  )
}
