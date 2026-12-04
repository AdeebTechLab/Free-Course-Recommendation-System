import { useEffect, useState } from 'react'
import { useNavigate, useSearchParams } from 'react-router-dom'
import { Save } from 'lucide-react'
import { AdminNav } from './AdminDashboard'
import Loading from '../components/Loading'
import { adminCreateCourse, adminUpdateCourse, adminGetCourses, getFilters } from '../services/courseService'
import { getErrorMessage } from '../services/api'

const BASE_SUBJECTS = ['Programming','Python','Data Science','Artificial Intelligence','Machine Learning','Web Development','Cyber Security','Cloud Computing','Database Management','Mobile App Development','Other']
const NEW_SUBJECT = '__new__'
const empty = { title:'', platform:'', subject:'Programming', description:'', tags:'', difficulty:'Beginner', url:'', price_type:'Free' }

export default function AddCourse() {
  const [params] = useSearchParams()
  const editId = params.get('edit')
  const [form, setForm] = useState(empty)
  const [subjects, setSubjects] = useState(BASE_SUBJECTS)
  const [customSubject, setCustomSubject] = useState('')
  const [loading, setLoading] = useState(!!editId)
  const [saving, setSaving] = useState(false)
  const [error, setError] = useState('')
  const [success, setSuccess] = useState('')
  const navigate = useNavigate()
  const upd = (k, v) => setForm(f => ({ ...f, [k]: v }))

  // Subject list = built-in subjects + every subject already in the database
  // (so subjects added by CSV upload also appear here). Never crashes:
  // if the API is unreachable, the built-in list is used.
  useEffect(() => {
    let alive = true
    getFilters()
      .then(d => {
        if (!alive) return
        const fromDb = Array.isArray(d?.subjects) ? d.subjects : []
        setSubjects(prev => {
          const merged = [...prev]
          fromDb.forEach(s => { if (s && !merged.includes(s)) merged.push(s) })
          return merged
        })
      })
      .catch(() => { /* keep built-in list */ })
    return () => { alive = false }
  }, [])

  useEffect(() => {
    if (!editId) return
    adminGetCourses({ limit: 1000 }).then(d => {
      const c = (d.courses || []).find(x => String(x.id) === String(editId) || String(x._id) === String(editId))
      if (c) {
        const subj = c.subject || 'Programming'
        setSubjects(prev => (prev.includes(subj) ? prev : [...prev, subj]))
        setForm({ title: c.title || '', platform: c.platform || '', subject: subj, description: c.description || '', tags: Array.isArray(c.tags) ? c.tags.join(', ') : (c.tags || ''), difficulty: c.difficulty || 'Beginner', url: c.url || '', price_type: c.price_type || 'Free' })
      } else setError('Course not found.')
    }).catch(e => setError(getErrorMessage(e))).finally(() => setLoading(false))
  }, [editId])

  const handleSubmit = async (e) => {
    e.preventDefault(); setError(''); setSuccess('')
    const finalSubject = form.subject === NEW_SUBJECT ? customSubject.trim() : form.subject
    if (!finalSubject) { setError('Please type the new subject name.'); return }
    setSaving(true)
    const payload = { ...form, subject: finalSubject, tags: form.tags.split(',').map(s => s.trim()).filter(Boolean).join(', ') }
    try {
      if (editId) { await adminUpdateCourse(editId, payload); setSuccess('Course updated successfully. The recommendation model has been rebuilt.') }
      else { await adminCreateCourse(payload); setSuccess('Course added successfully. The recommendation model has been rebuilt.'); setForm(empty); setCustomSubject('') }
      setTimeout(() => navigate('/admin/courses'), 1200)
    } catch (err) { setError(getErrorMessage(err)) } finally { setSaving(false) }
  }

  if (loading) return <Loading text="Loading course..." />
  return (
    <div className="max-w-3xl mx-auto px-4 py-8 sm:py-10">
      <h1 className="text-2xl sm:text-3xl font-extrabold mb-6">{editId ? 'Edit Course' : 'Add New Course'}</h1>
      <AdminNav />
      <form onSubmit={handleSubmit} className="card space-y-4">
        {error && <div className="bg-red-50 text-red-700 border border-red-200 rounded-xl px-4 py-3 text-sm">{error}</div>}
        {success && <div className="bg-emerald-50 text-emerald-700 border border-emerald-200 rounded-xl px-4 py-3 text-sm">{success}</div>}
        <div><label className="label">Title *</label><input className="input" value={form.title} onChange={e => upd('title', e.target.value)} required /></div>
        <div className="grid sm:grid-cols-2 gap-4">
          <div><label className="label">Platform *</label><input className="input" placeholder="e.g. Coursera, YouTube, freeCodeCamp" value={form.platform} onChange={e => upd('platform', e.target.value)} required /></div>
          <div>
            <label className="label">Subject *</label>
            <select className="input" value={form.subject} onChange={e => upd('subject', e.target.value)}>
              {subjects.map(s => <option key={s} value={s}>{s}</option>)}
              <option value={NEW_SUBJECT}>＋ Add new subject…</option>
            </select>
            {form.subject === NEW_SUBJECT && (
              <input className="input mt-2" placeholder="Type the new subject name, e.g. DevOps" value={customSubject} onChange={e => setCustomSubject(e.target.value)} required />
            )}
          </div>
          <div><label className="label">Difficulty *</label><select className="input" value={form.difficulty} onChange={e => upd('difficulty', e.target.value)}><option>Beginner</option><option>Intermediate</option><option>Advanced</option></select></div>
          <div><label className="label">Price Type</label><select className="input" value={form.price_type} onChange={e => upd('price_type', e.target.value)}><option>Free</option></select></div>
        </div>
        <div><label className="label">Description *</label><textarea className="input" rows={4} value={form.description} onChange={e => upd('description', e.target.value)} required /></div>
        <div><label className="label">Tags (comma separated)</label><input className="input" placeholder="Python, Pandas, Data Science" value={form.tags} onChange={e => upd('tags', e.target.value)} /></div>
        <div><label className="label">Course URL *</label><input type="url" className="input" placeholder="https://..." value={form.url} onChange={e => upd('url', e.target.value)} required /></div>
        <button disabled={saving} className="btn-primary w-full"><Save size={18} />{saving ? 'Saving...' : (editId ? 'Update Course' : 'Add Course')}</button>
      </form>
    </div>
  )
}
