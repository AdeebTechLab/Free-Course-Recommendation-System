import axios from 'axios'

const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000',
  headers: { 'Content-Type': 'application/json' },
})

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token')
  if (token) config.headers.Authorization = `Bearer ${token}`
  return config
})

api.interceptors.response.use(
  (res) => res,
  (err) => {
    if (err.response?.status === 401) {
      localStorage.removeItem('token')
      localStorage.removeItem('user')
      if (!window.location.pathname.startsWith('/login')) window.location.href = '/login'
    }
    return Promise.reject(err)
  }
)

export const getErrorMessage = (err, fallback = 'Something went wrong. Please try again.') => {
  const detail = err?.response?.data?.detail
  if (typeof detail === 'string' && detail.trim()) return detail
  if (Array.isArray(detail) && detail.length) {
    // FastAPI 422 validation errors: detail is a list of {type, loc, msg, input}
    return detail.map(d => {
      const field = Array.isArray(d?.loc) ? d.loc.filter(x => x !== 'body').join('.') : ''
      return field ? `${field}: ${d?.msg || 'invalid value'}` : (d?.msg || 'Invalid value')
    }).join('; ')
  }
  if (detail && typeof detail === 'object') return detail.message || detail.msg || fallback
  const msg = err?.response?.data?.message || err?.message
  return typeof msg === 'string' && msg.trim() ? msg : fallback
}

export default api
