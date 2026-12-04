import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { User } from 'lucide-react'
import { useAuth } from '../context/AuthContext'
import { getErrorMessage } from '../services/api'

export default function Login() {
  const [username, setUsername] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)
  const { login } = useAuth()
  const navigate = useNavigate()

  const handleSubmit = async (e) => {
    e.preventDefault(); setError(''); setLoading(true)
    try { await login(username, password); navigate('/admin') } catch (err) { setError(getErrorMessage(err, 'Invalid username or password.')) } finally { setLoading(false) }
  }
  return (
    <div className="max-w-md mx-auto px-4 py-10 sm:py-16">
      <form onSubmit={handleSubmit} className="card relative overflow-hidden"><div className="absolute inset-x-0 top-0 h-1.5 bg-gradient-to-r from-indigo-500 via-fuchsia-500 to-amber-400" />
        <div className="text-center mb-6"><img src="/learnsphere-logo.webp" alt="LearnSphere AI logo" className="mx-auto h-16 w-16 rounded-2xl object-cover shadow-lg shadow-indigo-200 mb-3" /><h1 className="text-2xl font-bold">Admin Login</h1><p className="text-sm text-slate-500">Only authorized administrators can access the panel.</p></div>
        {error && <div className="bg-red-50 text-red-700 border border-red-200 rounded-xl px-4 py-3 text-sm mb-4">{error}</div>}
        <label className="label">Username</label>
        <div className="relative mb-4"><User size={16} className="absolute left-3 top-1/2 -translate-y-1/2 text-slate-400"/><input className="input !pl-9" value={username} onChange={e=>setUsername(e.target.value)} required placeholder="Admin username" /></div>
        <label className="label">Password</label>
        <input type="password" className="input mb-6" value={password} onChange={e=>setPassword(e.target.value)} required placeholder="••••••••" />
        <button disabled={loading} className="btn-primary w-full">{loading ? 'Signing in...' : 'Login'}</button>
      </form>
    </div>
  )
}
