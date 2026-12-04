import api from './api'

export const getRecommendations = async (payload) => { const { data } = await api.post('/api/recommendations', payload); return data }
export const getFilters = async () => { const { data } = await api.get('/api/recommendations/filters'); return data }
export const getYoutubeVideos = async (topic) => { const { data } = await api.get('/api/external/youtube', { params: { topic } }); return data }
export const getAiGuide = async (topic, level) => { const { data } = await api.get('/api/external/ai-guide', { params: { topic, level } }); return data }
export const chatAi = async (message, history) => { const { data } = await api.post('/api/external/chat', { message, history }); return data }
export const getCourses = async (params = {}) => { const { data } = await api.get('/api/courses', { params }); return data }
export const getCourse = async (id) => { const { data } = await api.get(`/api/courses/${id}`); return data }

// Admin
export const adminGetCourses = async (params = {}) => { const { data } = await api.get('/api/admin/courses', { params }); return data }
export const adminCreateCourse = async (payload) => { const { data } = await api.post('/api/admin/courses', payload); return data }
export const adminUpdateCourse = async (id, payload) => { const { data } = await api.put(`/api/admin/courses/${id}`, payload); return data }
export const adminDeleteCourse = async (id) => { const { data } = await api.delete(`/api/admin/courses/${id}`); return data }
export const adminUploadCSV = async (file, mode = 'merge') => {
  const form = new FormData(); form.append('file', file); form.append('mode', mode)
  const { data } = await api.post('/api/admin/courses/upload', form, { headers: { 'Content-Type': 'multipart/form-data' } }); return data
}
export const adminExportURL = () => `${import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000'}/api/admin/courses/export`
export const getAnalytics = async () => { const { data } = await api.get('/api/admin/analytics'); return data }

export default { getRecommendations, getFilters, getCourses, getCourse, adminGetCourses, adminCreateCourse, adminUpdateCourse, adminDeleteCourse, adminUploadCSV, adminExportURL, getAnalytics }
