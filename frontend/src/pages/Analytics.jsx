import { useEffect, useState } from 'react'
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, PieChart, Pie, Cell, Legend } from 'recharts'
import { AdminNav } from './AdminDashboard'
import Loading from '../components/Loading'
import { getAnalytics } from '../services/courseService'
import { getErrorMessage } from '../services/api'

const COLORS = ['#6366f1','#8b5cf6','#06b6d4','#10b981','#f59e0b','#ef4444','#ec4899','#14b8a6','#f97316','#84cc16']
const toArr = (obj={}) => Object.entries(obj||{}).map(([name,value])=>({name,value}))

export default function Analytics() {
  const [data, setData] = useState(null)
  const [error, setError] = useState('')
  useEffect(()=>{ getAnalytics().then(setData).catch(e=>setError(getErrorMessage(e))) },[])
  if (error) return <div className="max-w-7xl mx-auto px-4 py-8 sm:py-10"><div className="bg-red-50 text-red-700 border border-red-200 rounded-xl px-4 py-3">{error}</div></div>
  if (!data) return <Loading text="Loading analytics..." />
  const ChartCard = ({ title, children }) => <div className="card"><h3 className="font-bold mb-4">{title}</h3>{children}</div>
  return (
    <div className="max-w-7xl mx-auto px-4 py-8 sm:py-10">
      <h1 className="text-2xl sm:text-3xl font-extrabold mb-1">Analytics</h1><p className="text-slate-500 mb-6">All numbers come live from MongoDB and update after every course change.</p>
      <AdminNav />
      <div className="grid grid-cols-2 lg:grid-cols-4 gap-4 mb-6">
        {[['Total Courses',data.total_courses],['Free Courses',data.total_free_courses],['Platforms',data.total_platforms],['Subjects',data.total_subjects]].map(([l,v])=>(<div key={l} className="card !p-4 sm:!p-5 text-center"><p className="text-2xl sm:text-3xl font-extrabold text-indigo-600">{v??0}</p><p className="text-xs text-slate-500 font-medium mt-1">{l}</p></div>))}
      </div>
      <div className="grid lg:grid-cols-2 gap-6">
        <ChartCard title="Courses by Platform"><ResponsiveContainer width="100%" height={300}><BarChart data={toArr(data.by_platform)}><CartesianGrid strokeDasharray="3 3"/><XAxis dataKey="name" tick={{fontSize:11}} interval={0} angle={-25} textAnchor="end" height={65}/><YAxis allowDecimals={false}/><Tooltip/><Bar dataKey="value" fill="#6366f1" radius={[6,6,0,0]}/></BarChart></ResponsiveContainer></ChartCard>
        <ChartCard title="Courses by Subject"><ResponsiveContainer width="100%" height={300}><BarChart data={toArr(data.by_subject)} layout="vertical"><CartesianGrid strokeDasharray="3 3"/><XAxis type="number" allowDecimals={false}/><YAxis type="category" dataKey="name" width={130} tick={{fontSize:11}}/><Tooltip/><Bar dataKey="value" fill="#8b5cf6" radius={[0,6,6,0]}/></BarChart></ResponsiveContainer></ChartCard>
        <ChartCard title="Courses by Difficulty"><ResponsiveContainer width="100%" height={300}><PieChart><Pie data={toArr(data.by_difficulty)} dataKey="value" nameKey="name" outerRadius={100} label>{toArr(data.by_difficulty).map((_,i)=><Cell key={i} fill={COLORS[i%COLORS.length]}/>)}</Pie><Tooltip/><Legend/></PieChart></ResponsiveContainer></ChartCard>
        <ChartCard title="Courses by Subject (Share)"><ResponsiveContainer width="100%" height={300}><PieChart><Pie data={toArr(data.by_subject)} dataKey="value" nameKey="name" outerRadius={100} label>{toArr(data.by_subject).map((_,i)=><Cell key={i} fill={COLORS[i%COLORS.length]}/>)}</Pie><Tooltip/><Legend/></PieChart></ResponsiveContainer></ChartCard>
      </div>
    </div>
  )
}
