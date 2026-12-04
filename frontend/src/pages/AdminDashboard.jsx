import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { BookOpen, Layers, FolderOpen, BadgeCheck, PlusCircle, List, BarChart3, Upload } from 'lucide-react'
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, PieChart, Pie, Cell, Legend } from 'recharts'
import Loading from '../components/Loading'
import { getAnalytics } from '../services/courseService'
import { getErrorMessage } from '../services/api'

const COLORS = ['#6366f1','#8b5cf6','#06b6d4','#10b981','#f59e0b','#ef4444','#ec4899','#14b8a6']
const toArr = (obj = {}) => Object.entries(obj || {}).map(([name, value]) => ({ name, value }))

export function AdminNav() {
  return <div className="flex flex-wrap gap-2 mb-6">
    <Link to="/admin" className="btn-secondary text-sm"><BarChart3 size={16}/>Dashboard</Link>
    <Link to="/admin/courses" className="btn-secondary text-sm"><List size={16}/>Manage Courses</Link>
    <Link to="/admin/add-course" className="btn-secondary text-sm"><PlusCircle size={16}/>Add Course</Link>
    <Link to="/admin/analytics" className="btn-secondary text-sm"><BarChart3 size={16}/>Analytics</Link>
  </div>
}

export default function AdminDashboard() {
  const [data, setData] = useState(null)
  const [error, setError] = useState('')
  useEffect(() => { getAnalytics().then(setData).catch(e=>setError(getErrorMessage(e))) }, [])
  if (error) return <div className="max-w-7xl mx-auto px-4 py-8 sm:py-10"><div className="bg-red-50 text-red-700 border border-red-200 rounded-xl px-4 py-3">{error}</div></div>
  if (!data) return <Loading text="Loading dashboard..." />
  const stats = [
    { label: 'Total Courses', value: data.total_courses, icon: BookOpen, color: 'bg-indigo-100 text-indigo-600' },
    { label: 'Total Platforms', value: data.total_platforms, icon: Layers, color: 'bg-violet-100 text-violet-600' },
    { label: 'Total Subjects', value: data.total_subjects, icon: FolderOpen, color: 'bg-cyan-100 text-cyan-600' },
    { label: 'Free Courses', value: data.total_free_courses, icon: BadgeCheck, color: 'bg-emerald-100 text-emerald-600' },
    { label: 'Beginner', value: data.by_difficulty?.Beginner || 0, icon: BookOpen, color: 'bg-green-100 text-green-600' },
    { label: 'Intermediate', value: data.by_difficulty?.Intermediate || 0, icon: BookOpen, color: 'bg-amber-100 text-amber-600' },
    { label: 'Advanced', value: data.by_difficulty?.Advanced || 0, icon: BookOpen, color: 'bg-red-100 text-red-600' },
  ]
  return (
    <div className="max-w-7xl mx-auto px-4 py-8 sm:py-10">
      <h1 className="text-2xl sm:text-3xl font-extrabold mb-1">Admin Dashboard</h1><p className="text-slate-500 mb-6">Live statistics from the MongoDB course dataset. The ML model rebuilds automatically after every change.</p>
      <AdminNav />
      <div className="grid grid-cols-2 lg:grid-cols-4 gap-4 mb-8">{stats.map(s=>(<div key={s.label} className="card !p-4 sm:!p-5 flex items-center gap-3 sm:gap-4"><span className={`p-2.5 sm:p-3 rounded-xl ${s.color}`}><s.icon size={22}/></span><div><p className="text-xl sm:text-2xl font-extrabold">{s.value ?? 0}</p><p className="text-xs text-slate-500 font-medium">{s.label}</p></div></div>))}</div>
      <div className="grid lg:grid-cols-2 gap-6">
        <div className="card"><h3 className="font-bold mb-4">Courses by Platform</h3><ResponsiveContainer width="100%" height={280}><BarChart data={toArr(data.by_platform)}><CartesianGrid strokeDasharray="3 3"/><XAxis dataKey="name" tick={{fontSize:11}} interval={0} angle={-25} textAnchor="end" height={60}/><YAxis allowDecimals={false}/><Tooltip/><Bar dataKey="value" fill="#6366f1" radius={[6,6,0,0]}/></BarChart></ResponsiveContainer></div>
        <div className="card"><h3 className="font-bold mb-4">Courses by Difficulty</h3><ResponsiveContainer width="100%" height={280}><PieChart><Pie data={toArr(data.by_difficulty)} dataKey="value" nameKey="name" outerRadius={95} label>{toArr(data.by_difficulty).map((_,i)=><Cell key={i} fill={COLORS[i%COLORS.length]}/>)}</Pie><Tooltip/><Legend/></PieChart></ResponsiveContainer></div>
      </div>
      <div className="card mt-6 flex flex-wrap items-center justify-between gap-3"><p className="text-sm text-slate-600 inline-flex items-center gap-2"><Upload size={16}/> Bulk import courses with a CSV file from Manage Courses.</p><Link to="/admin/courses" className="btn-primary text-sm !py-2">Go to Manage Courses</Link></div>
    </div>
  )
}
