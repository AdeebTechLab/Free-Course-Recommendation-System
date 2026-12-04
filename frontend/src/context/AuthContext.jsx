import { createContext, useContext, useEffect, useState } from 'react'
import * as authService from '../services/authService'

const AuthContext = createContext(null)

export function AuthProvider({ children }) {
  const [user, setUser] = useState(() => { try { return JSON.parse(localStorage.getItem('user')) } catch { return null } })
  const [token, setToken] = useState(() => localStorage.getItem('token'))
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const init = async () => {
      if (token) { try { const me = await authService.getMe(); setUser(me); localStorage.setItem('user', JSON.stringify(me)) } catch { setToken(null); setUser(null); localStorage.removeItem('token'); localStorage.removeItem('user') } }
      setLoading(false)
    }
    init()
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [])

  const login = async (username, password) => {
    const data = await authService.login(username, password)
    localStorage.setItem('token', data.access_token); setToken(data.access_token)
    try { const me = await authService.getMe(); setUser(me); localStorage.setItem('user', JSON.stringify(me)) } catch { setUser({ username }) }
    return data
  }
  const logout = async () => { await authService.logout(); localStorage.removeItem('token'); localStorage.removeItem('user'); setToken(null); setUser(null) }

  return <AuthContext.Provider value={{ user, token, loading, login, logout, isAuthenticated: !!token }}>{children}</AuthContext.Provider>
}
export const useAuth = () => useContext(AuthContext)
export default AuthContext
