import { useEffect, useRef, useState } from 'react'
import { Send, Sparkles, Bot, User, KeyRound } from 'lucide-react'
import { chatAi } from '../services/courseService'
import { getErrorMessage } from '../services/api'

const SUGGESTIONS = [
  'Explain Biology in simple words',
  'Best free Python courses for a beginner?',
  'Give me a roadmap to learn Machine Learning',
  'Quiz me on Operating Systems',
  'How do I start Software Engineering?',
]

// Tiny safe formatter: **bold**, line breaks, and "- " bullet lines.
// Builds React nodes only — never injects raw HTML.
export function renderRich(text) {
  const bold = (s, k0) => s.split(/(\*\*[^*]+\*\*)/g).map((part, i) =>
    part.startsWith('**') && part.endsWith('**')
      ? <strong key={`${k0}-${i}`}>{part.slice(2, -2)}</strong>
      : <span key={`${k0}-${i}`}>{part}</span>)
  return text.split('\n').map((line, i) => {
    const t = line.trim()
    if (!t) return <div key={i} className="h-2" />
    if (t.startsWith('- ') || t.startsWith('• '))
      return <div key={i} className="flex gap-2 my-0.5"><span className="text-indigo-500">•</span><span>{bold(t.slice(2), i)}</span></div>
    return <p key={i} className="my-0.5">{bold(t, i)}</p>
  })
}

export default function Assistant() {
  const [messages, setMessages] = useState([
    { role: 'model', text: 'Assalam-o-Alaikum! I am your LearnSphere AI tutor. Ask me ANYTHING about any subject — Computer Science, AI, Biology, Business, anything — or ask me what to learn next.' },
  ])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)
  const [disabled, setDisabled] = useState(false)
  const bottomRef = useRef(null)

  useEffect(() => { bottomRef.current?.scrollIntoView({ behavior: 'smooth' }) }, [messages, loading])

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
    <div className="max-w-4xl mx-auto px-4 py-10">
      <div className="text-center mb-6">
        <h1 className="text-3xl md:text-4xl font-extrabold mb-2 flex items-center justify-center gap-2"><Sparkles className="text-violet-600" /> AI Assistant</h1>
        <div className="mx-auto h-1 w-16 rounded bg-gradient-to-r from-amber-400 to-orange-400 mb-3" />
        <p className="text-slate-500">Your ChatGPT-style study tutor — ask any question, about any subject, in your own words.</p>
      </div>

      {disabled && (<div className="mb-4 flex items-center gap-2 rounded-xl border border-amber-300 bg-amber-50 text-amber-800 px-4 py-3 text-sm font-medium"><KeyRound size={16}/> AI chat needs the free Gemini API key on the backend (GEMINI_API_KEY). Everything else on the site keeps working.</div>)}

      <div className="card !p-0 overflow-hidden">
        <div className="h-[480px] overflow-y-auto p-4 sm:p-5 space-y-4 bg-slate-50/60">
          {messages.map((m, i) => (
            <div key={i} className={`flex gap-2.5 ${m.role === 'user' ? 'flex-row-reverse' : ''}`}>
              <span className={`shrink-0 w-8 h-8 rounded-full flex items-center justify-center ${m.role === 'user' ? 'bg-amber-100 text-amber-600' : 'bg-indigo-100 text-indigo-600'}`}>{m.role === 'user' ? <User size={16}/> : <Bot size={16}/>}</span>
              <div className={`max-w-[85%] rounded-2xl px-4 py-3 text-sm leading-relaxed shadow-sm ${m.role === 'user' ? 'bg-gradient-to-r from-amber-400 to-orange-400 text-slate-950 rounded-tr-sm' : 'bg-white border border-slate-200 text-slate-700 rounded-tl-sm'}`}>
                {m.role === 'model' ? renderRich(m.text) : m.text}
              </div>
            </div>
          ))}
          {loading && (<div className="flex gap-2.5"><span className="shrink-0 w-8 h-8 rounded-full bg-indigo-100 text-indigo-600 flex items-center justify-center"><Bot size={16}/></span><div className="bg-white border border-slate-200 rounded-2xl rounded-tl-sm px-4 py-3 text-sm text-slate-400 shadow-sm">Thinking<span className="animate-pulse">…</span></div></div>)}
          <div ref={bottomRef} />
        </div>

        <div className="border-t border-slate-100 p-3 sm:p-4 bg-white">
          <div className="flex flex-wrap gap-2 mb-3">
            {SUGGESTIONS.map(s => (<button key={s} onClick={() => send(s)} disabled={loading} className="text-xs font-semibold px-3 py-1.5 rounded-full border border-indigo-200 text-indigo-700 hover:bg-indigo-50 disabled:opacity-50 transition">{s}</button>))}
          </div>
          <div className="flex gap-2">
            <input className="input flex-1" placeholder="Ask anything… e.g. What is a compiler?" value={input} onChange={e => setInput(e.target.value)} onKeyDown={e => { if (e.key === 'Enter') send() }} />
            <button onClick={() => send()} disabled={loading || !input.trim()} className="btn-accent shrink-0 !px-5"><Send size={17}/> Send</button>
          </div>
          <p className="text-[11px] text-slate-400 mt-2 text-center">Powered by Google Gemini · The tutor names real free courses but never invents links — find them via Find Courses and the platform cards.</p>
        </div>
      </div>
    </div>
  )
}
