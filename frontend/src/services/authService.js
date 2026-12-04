import api from './api'

export const login = async (username, password) => {
  const { data } = await api.post('/api/auth/login', { username, password })
  return data
}
export const getMe = async () => { const { data } = await api.get('/api/auth/me'); return data }
export const logout = async () => { try { await api.post('/api/auth/logout') } catch { /* ignore */ } }
export default { login, getMe, logout }
