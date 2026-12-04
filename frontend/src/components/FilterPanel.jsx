import { Search, RotateCcw } from 'lucide-react'

export default function FilterPanel({ filters, setFilters, options = { platforms: [], subjects: [], difficulties: [] }, onClear }) {
  const upd = (k, v) => setFilters((f) => ({ ...f, [k]: v }))
  return (
    <div className="card !p-4">
      <div className="grid sm:grid-cols-2 lg:grid-cols-5 gap-3">
        <div className="relative lg:col-span-2"><Search size={16} className="absolute left-3 top-1/2 -translate-y-1/2 text-slate-400"/><input className="input !pl-9" placeholder="Search courses..." value={filters.search || ''} onChange={(e)=>upd('search', e.target.value)} /></div>
        <select className="input" value={filters.platform || ''} onChange={(e)=>upd('platform', e.target.value)}><option value="">All Platforms</option>{(options.platforms||[]).map(p=><option key={p} value={p}>{p}</option>)}</select>
        <select className="input" value={filters.difficulty || ''} onChange={(e)=>upd('difficulty', e.target.value)}><option value="">All Levels</option>{(options.difficulties?.length ? options.difficulties : ['Beginner','Intermediate','Advanced']).map(d=><option key={d} value={d}>{d}</option>)}</select>
        <select className="input" value={filters.subject || ''} onChange={(e)=>upd('subject', e.target.value)}><option value="">All Subjects</option>{(options.subjects||[]).map(s=><option key={s} value={s}>{s}</option>)}</select>
      </div>
      <button onClick={onClear} className="mt-3 inline-flex items-center gap-1 text-sm font-medium text-indigo-600 hover:text-indigo-800"><RotateCcw size={14}/> Clear filters</button>
    </div>
  )
}
