import { useEffect, useRef, useState } from 'react'
import { useLocation } from 'react-router-dom'
import { X, Send } from 'lucide-react'
import { chatAi } from '../services/courseService'
import { getErrorMessage } from '../services/api'
import { renderRich } from '../pages/Assistant'

// WhatsApp-style floating AI Assistant: a round button with the
// LearnSphere logo image sits at the bottom-right of every public page;
// clicking it opens a compact chat panel with the AI tutor. The full
// /assistant page stays untouched for long conversations.
const WELCOME = 'Assalam-o-Alaikum! I am your LearnSphere AI tutor. Ask me ANYTHING about any subject — or ask me what to learn next.'
const CHIPS = ['I want to learn Python', 'What is Machine Learning?', 'Best free courses for Biology?']

export default function AssistantWidget() {
  const location = useLocation()
  const [open, setOpen] = useState(false)
  const [messages, setMessages] = useState([{ role: 'model', text: WELCOME }])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)
  const [disabled, setDisabled] = useState(false)
  const bottomRef = useRef(null)

  useEffect(() => { if (open) bottomRef.current?.scrollIntoView({ behavior: 'smooth' }) }, [messages, loading, open])

  if (location.pathname === '/assistant') return null

  const send = async (raw) => {
    const text = (raw ?? input).trim()
    if (!text || loading) return
    const history = messages.slice(-10)
    setMessages(m => [...m, { role: 'user', text }])
    setInput(''); setLoading(true)
    try {
      const data = await chatAi(text, history)
      if (!data?.enabled) { setDisabled(true); setMessages(m => [...m, { role: 'model', text: 'AI chat is not switched on yet. The admin needs to add the free Gemini API key (GEMINI_API_KEY) to the backend — then I can answer everything here.' }]) }
      else if (data.reply) setMessages(m => [...m, { role: 'model', text: data.reply }])
      else setMessages(m => [...m, { role: 'model', text: 'Sorry, I could not answer just now. Please try again in a moment.' }])
    } catch (err) {
      setMessages(m => [...m, { role: 'model', text: getErrorMessage(err, 'Connection problem — please try again.') }])
    } finally { setLoading(false) }
  }

  return (
    <>
      {open && (
        <div className="fixed z-50 bottom-24 right-4 sm:right-6 w-[calc(100vw-2rem)] max-w-[380px] h-[540px] max-h-[70vh] flex flex-col rounded-3xl overflow-hidden shadow-2xl border border-slate-200 bg-white">
          <div className="flex items-center gap-3 px-4 py-3 bg-gradient-to-r from-indigo-600 to-violet-600 text-white shrink-0">
            <span className="relative shrink-0">
              <img src="/learnsphere-logo.webp" alt="LearnSphere AI" className="w-10 h-10 rounded-full bg-white object-cover ring-2 ring-white/60" />
              <span className="absolute bottom-0 right-0 w-3 h-3 rounded-full bg-emerald-400 ring-2 ring-white" />
            </span>
            <span className="flex-1 min-w-0">
              <span className="block font-bold leading-tight truncate">LearnSphere AI Tutor</span>
              <span className="block text-[11px] text-indigo-100">Online — replies instantly</span>
            </span>
            <button onClick={() => setOpen(false)} aria-label="Close chat" className="p-1.5 rounded-full hover:bg-white/20 transition"><X size={18} /></button>
          </div>

          <div className="flex-1 overflow-y-auto px-3 py-3 bg-[#ECE5DD]/60 space-y-2.5">
            {messages.map((m, i) => (
              <div key={i} className={`flex ${m.role === 'user' ? 'justify-end' : 'justify-start'}`}>
                <div className={`max-w-[85%] px-3 py-2 rounded-2xl text-sm leading-relaxed shadow-sm ${m.role === 'user' ? 'bg-indigo-600 text-white rounded-br-md' : 'bg-white text-slate-700 rounded-bl-md'}`}>
                  {m.role === 'model' ? renderRich(m.text) : m.text}
                </div>
              </div>
            ))}
            {loading && (
              <div className="flex justify-start"><div className="bg-white px-3.5 py-2.5 rounded-2xl rounded-bl-md shadow-sm flex gap-1">
                <span className="w-2 h-2 rounded-full bg-slate-400 animate-bounce" /><span className="w-2 h-2 rounded-full bg-slate-400 animate-bounce [animation-delay:120ms]" /><span className="w-2 h-2 rounded-full bg-slate-400 animate-bounce [animation-delay:240ms]" />
              </div></div>
            )}
            <div ref={bottomRef} />
          </div>

          {messages.length === 1 && !disabled && (
            <div className="px-3 py-2 flex flex-wrap gap-1.5 bg-white border-t border-slate-100 shrink-0">
              {CHIPS.map(c => <button key={c} onClick={() => send(c)} className="text-[11px] font-semibold px-2.5 py-1.5 rounded-full bg-indigo-50 text-indigo-700 hover:bg-indigo-100 transition">{c}</button>)}
            </div>
          )}

          <form onSubmit={(e) => { e.preventDefault(); send() }} className="flex items-center gap-2 p-2.5 bg-white border-t border-slate-200 shrink-0">
            <input value={input} onChange={(e) => setInput(e.target.value)} placeholder="Ask anything..." className="flex-1 rounded-full bg-slate-100 px-4 py-2.5 text-sm outline-none focus:ring-2 focus:ring-indigo-400" style={{ fontSize: '16px' }} />
            <button type="submit" disabled={loading || !input.trim()} aria-label="Send message" className="shrink-0 w-10 h-10 rounded-full bg-indigo-600 hover:bg-indigo-500 disabled:opacity-40 text-white flex items-center justify-center transition"><Send size={17} /></button>
          </form>
        </div>
      )}

      <button onClick={() => setOpen(o => !o)} aria-label="Chat with the AI tutor"
        className="fixed z-50 bottom-5 right-4 sm:right-6 group flex items-center gap-2.5 rounded-full bg-white pl-1.5 pr-4 py-1.5 shadow-xl ring-1 ring-slate-200 hover:shadow-2xl hover:-translate-y-0.5 transition-all">
        <span className="relative shrink-0">
          <img src="/learnsphere-logo.webp" alt="LearnSphere AI Assistant" className="w-11 h-11 rounded-full object-cover" />
          <span className="absolute bottom-0 right-0 w-3.5 h-3.5 rounded-full bg-emerald-500 ring-2 ring-white" />
        </span>
        <span className="text-left leading-tight">
          <span className="block text-[13px] font-bold text-slate-800">AI Assistant</span>
          <span className="block text-[11px] text-emerald-600 font-semibold">Online — ask anything</span>
        </span>
      </button>
    </>
  )
}
