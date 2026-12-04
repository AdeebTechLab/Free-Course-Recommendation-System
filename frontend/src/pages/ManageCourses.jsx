import { useEffect, useRef, useState } from 'react'
import { Link } from 'react-router-dom'
import { Pencil, Trash2, Upload, Download, ExternalLink } from 'lucide-react'
import { AdminNav } from './AdminDashboard'
import FilterPanel from '../components/FilterPanel'
import Loading from '../components/Loading'
import api, { getErrorMessage } from '../services/api'
import { adminGetCourses, adminDeleteCourse, adminUploadCSV, getFilters } from '../services/courseService'

export default function ManageCourses() {
  const [courses, setCourses] = useState([])
  const [total, setTotal] = useState(0)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [success, setSuccess] = useState('')
  const [filters, setFilters] = useState({ search:'', platform:'', difficulty:'', subject:'' })
  const [options, setOptions] = useState({ platforms:[], subjects:[], difficulties:[] })
  const [mode, setMode] = useState('merge')
  const [uploading, setUploading] = useState(false)
  const fileRef = useRef()

  const load = async () => {
    setLoading(true)
    try { const d = await adminGetCourses({ ...filters, limit: 200 }); setCourses(d.courses||[]); setTotal(d.total ?? (d.courses||[]).length) } catch(e){ setError(getErrorMessage(e)) } finally { setLoading(false) }
  }
  useEffect(()=>{ getFilters().then(setOptions).catch(()=>{}) },[])
  useEffect(()=>{ const t=setTimeout(load,300); return ()=>clearTimeout(t) },[filters]) // eslint-disable-line

  const handleDelete = async (c) => {
    if (!window.confirm(`Delete "${c.title}"? This will rebuild the recommendation model.`)) return
    try { await adminDeleteCourse(c.id); setSuccess('Course deleted and model rebuilt.'); load() } catch(e){ setError(getErrorMessage(e)) }
  }
  const handleUpload = async (e) => {
    const file = e.target.files?.[0]; if(!file) return
    setUploading(true); setError(''); setSuccess('')
    try { const stats = await adminUploadCSV(file, mode); setSuccess(`CSV imported: ${JSON.stringify(stats)} — model rebuilt.`); load() } catch(err){ setError(getErrorMessage(err)) } finally { setUploading(false); if(fileRef.current) fileRef.current.value='' }
  }
  const handleExport = async () => {
    try { const res = await api.get('/api/admin/courses/export', { responseType:'blob' }); const url = URL.createObjectURL(res.data); const a=document.createElement('a'); a.href=url; a.download='courses_export.csv'; a.click(); URL.revokeObjectURL(url) } catch(e){ setError(getErrorMessage(e)) }
  }

  return (
    <div className="max-w-7xl mx-auto px-4 py-8 sm:py-10">
      <h1 className="text-2xl sm:text-3xl font-extrabold mb-6">Manage Courses <span className="text-base font-medium text-slate-500">({total} total)</span></h1>
      <AdminNav />
      {error && <div className="bg-red-50 text-red-700 border border-red-200 rounded-xl px-4 py-3 text-sm mb-4">{error}</div>}
      {success && <div className="bg-emerald-50 text-emerald-700 border border-emerald-200 rounded-xl px-4 py-3 text-sm mb-4">{success}</div>}
      <div className="card !p-4 mb-5 flex flex-wrap items-center gap-3">
        <label className="font-semibold text-sm">Bulk CSV Upload:</label>
        <select className="input !w-auto" value={mode} onChange={e=>setMode(e.target.value)}><option value="merge">Merge (add new)</option><option value="replace">Replace all</option></select>
        <input ref={fileRef} type="file" accept=".csv" onChange={handleUpload} className="hidden" id="csv-upload" />
        <label htmlFor="csv-upload" className="btn-primary !py-2 text-sm cursor-pointer"><Upload size={16}/>{uploading?'Uploading...':'Upload CSV'}</label>
        <button onClick={handleExport} className="btn-secondary text-sm"><Download size={16}/>Export CSV</button>
        <Link to="/admin/add-course" className="btn-secondary text-sm ml-auto">+ Add Course</Link>
      </div>
      <div className="mb-5"><FilterPanel filters={filters} setFilters={setFilters} options={options} onClear={()=>setFilters({search:'',platform:'',difficulty:'',subject:''})} /></div>
      {loading ? <Loading/> : courses.length===0 ? <div className="card text-center py-10 text-slate-500">No courses found. Add one or upload a CSV.</div> : (
        <div className="card !p-0 overflow-x-auto"><table className="w-full text-sm min-w-[800px]">
          <thead><tr className="bg-slate-50 text-left text-slate-600">{['ID','Title','Platform','Subject','Difficulty','Free','URL','Actions'].map(h=><th key={h} className="px-4 py-3 font-semibold">{h}</th>)}</tr></thead>
          <tbody>{courses.map(c=>(<tr key={c.id} className="border-t border-slate-100 hover:bg-slate-50">
            <td className="px-4 py-3 text-slate-400 max-w-[90px] truncate" title={String(c.id)}>{String(c.id).slice(-6)}</td>
            <td className="px-4 py-3 font-medium max-w-[260px]">{c.title}</td>
            <td className="px-4 py-3">{c.platform}</td><td className="px-4 py-3">{c.subject}</td><td className="px-4 py-3">{c.difficulty}</td>
            <td className="px-4 py-3"><span className="badge-free">{c.price_type||'Free'}</span></td>
            <td className="px-4 py-3"><a href={c.url} target="_blank" rel="noreferrer" className="text-indigo-600 inline-flex items-center gap-1 hover:underline">Open <ExternalLink size={12}/></a></td>
            <td className="px-4 py-3"><div className="flex gap-2"><Link to={`/admin/add-course?edit=${c.id}`} className="p-2 bg-indigo-50 text-indigo-600 rounded-lg hover:bg-indigo-100"><Pencil size={15}/></Link><button onClick={()=>handleDelete(c)} className="p-2 bg-red-50 text-red-600 rounded-lg hover:bg-red-100"><Trash2 size={15}/></button></div></td>
          </tr>))}</tbody></table></div>
      )}
    </div>
  )
}
