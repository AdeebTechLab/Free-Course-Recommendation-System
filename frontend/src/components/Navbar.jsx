import { useState } from 'react'
import { Link, NavLink, useNavigate, useLocation } from 'react-router-dom'
import { Menu, X, LogOut, LayoutDashboard, Sparkles } from 'lucide-react'
import { useAuth } from '../context/AuthContext'

export default function Navbar() {
  const { isAuthenticated, logout } = useAuth()
  const [open, setOpen] = useState(false)
  const navigate = useNavigate()
  const { pathname } = useLocation()
  const inAdminArea = pathname.startsWith('/admin')
  const handleLogout = async () => { await logout(); navigate('/login') }
  const linkCls = ({ isActive }) => `px-3 py-2 rounded-lg text-sm font-medium ${isActive ? 'text-indigo-700 bg-indigo-50' : 'text-slate-600 hover:text-indigo-700'}`
  return (
    <header className="bg-white/90 backdrop-blur-md border-b border-slate-100 sticky top-0 z-50 shadow-sm">
      <div className="max-w-7xl mx-auto px-4 flex items-center justify-between h-16">
        <Link to="/" className="flex items-center gap-2 font-extrabold text-xl text-slate-900"><img src="/learnsphere-logo.webp" alt="LearnSphere AI logo" className="h-10 w-10 rounded-xl object-cover shadow-md shadow-indigo-200" />LearnSphere <span className="text-amber-500">AI</span></Link>
        <nav className="hidden md:flex items-center gap-1">
          <NavLink to="/" className={linkCls}>Home</NavLink>
          <NavLink to="/recommend" className={linkCls}>Find Courses</NavLink>
          <NavLink to="/assistant" className={linkCls}><span className="inline-flex items-center gap-1"><Sparkles size={15}/>AI Assistant</span></NavLink>
          {inAdminArea && isAuthenticated && (<><NavLink to="/admin" className={linkCls}><span className="inline-flex items-center gap-1"><LayoutDashboard size={16}/>Admin</span></NavLink><button onClick={handleLogout} className="ml-2 inline-flex items-center gap-1 text-sm font-medium text-red-600 hover:bg-red-50 px-3 py-2 rounded-lg"><LogOut size={16}/>Logout</button></>)}
        </nav>
        <button className="md:hidden p-2" onClick={() => setOpen(!open)}>{open ? <X/> : <Menu/>}</button>
      </div>
      {open && (<div className="md:hidden px-4 pb-4 flex flex-col gap-1 bg-white border-t">
        <NavLink to="/" className={linkCls} onClick={()=>setOpen(false)}>Home</NavLink>
        <NavLink to="/recommend" className={linkCls} onClick={()=>setOpen(false)}>Find Courses</NavLink>
        <NavLink to="/assistant" className={linkCls} onClick={()=>setOpen(false)}>AI Assistant</NavLink>
        {inAdminArea && isAuthenticated && (<><NavLink to="/admin" className={linkCls} onClick={()=>setOpen(false)}>Admin</NavLink><button onClick={handleLogout} className="text-left px-3 py-2 text-sm text-red-600">Logout</button></>)}
      </div>)}
    </header>
  )
}
