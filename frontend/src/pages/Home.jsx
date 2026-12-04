import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { getFilters, getCourses } from '../services/courseService'
import { Sparkles, Target, SlidersHorizontal, MousePointerClick, Code2, Database, Brain, Globe, Shield, Cloud, Smartphone, Cpu, BadgeCheck, ShieldCheck, Zap } from 'lucide-react'

const platforms = ['Coursera','edX','freeCodeCamp','Kaggle','Google','Microsoft Learn','Khan Academy','MIT OpenCourseWare']
const categories = [
  { icon: Code2, name: 'Programming', desc: 'Python, Java, C++ and more' },
  { icon: Database, name: 'Data Science', desc: 'Pandas, analysis & visualization' },
  { icon: Brain, name: 'Artificial Intelligence', desc: 'AI concepts and tools' },
  { icon: Cpu, name: 'Machine Learning', desc: 'Models, training & evaluation' },
  { icon: Globe, name: 'Web Development', desc: 'HTML, CSS, JavaScript, React' },
  { icon: Shield, name: 'Cyber Security', desc: 'Stay safe and ethical hacking basics' },
  { icon: Cloud, name: 'Cloud Computing', desc: 'AWS, Azure & Google Cloud' },
  { icon: Smartphone, name: 'Mobile Development', desc: 'Android, iOS & Flutter' },
]
const stepColors = ['bg-indigo-100 text-indigo-600', 'bg-amber-100 text-amber-600', 'bg-violet-100 text-violet-600', 'bg-amber-100 text-amber-600']
const steps = [
  { icon: Target, title: '1. Tell us about you', desc: 'Type your skills or any topic — like a Google search. The AI detects your subject automatically.' },
  { icon: Sparkles, title: '2. AI understands you', desc: 'Our ML engine turns your answers into a profile and compares it with every free course.' },
  { icon: SlidersHorizontal, title: '3. Get matched courses', desc: 'You receive the Top 5–10 courses ranked by match percentage, with direct free links.' },
  { icon: MousePointerClick, title: '4. Start learning free', desc: 'Click Open Course and start learning — no payment needed.' },
]

export default function Home() {
  const [live, setLive] = useState({ courses: 48, subjects: 10, platforms: 12 })
  const [subjectList, setSubjectList] = useState([])
  useEffect(() => {
    getFilters().then(d => {
      const subs = Array.isArray(d?.subjects) ? d.subjects : []
      const plats = Array.isArray(d?.platforms) ? d.platforms : []
      if (subs.length) setSubjectList(subs)
      setLive(prev => ({ ...prev, subjects: subs.length || prev.subjects, platforms: plats.length || prev.platforms }))
    }).catch(() => {})
    getCourses({ limit: 1 }).then(d => { if (d?.total) setLive(prev => ({ ...prev, courses: d.total })) }).catch(() => {})
  }, [])
  return (
    <div>
      <section className="relative overflow-hidden bg-gradient-to-br from-indigo-800 via-indigo-700 to-violet-800 text-white">
        <div className="pointer-events-none absolute -top-24 -right-24 h-96 w-96 rounded-full bg-amber-400/20 blur-3xl" />
        <div className="pointer-events-none absolute -bottom-32 -left-24 h-96 w-96 rounded-full bg-fuchsia-500/20 blur-3xl" />
        <div className="relative max-w-7xl mx-auto px-4 py-16 lg:py-24 grid lg:grid-cols-12 gap-12 items-center">
          <div className="text-center lg:text-left anim-fade-up lg:col-span-7">
          <span className="inline-flex items-center gap-2 bg-white/15 px-4 py-1.5 rounded-full text-sm font-medium mb-6"><Sparkles size={16} className="text-amber-300"/> Powered by Machine Learning — TF-IDF + Cosine Similarity</span>
          <h1 className="text-4xl md:text-6xl font-extrabold leading-tight mb-5">Find the Perfect <span className="text-amber-300">Free Course</span><br/>Made Just for You</h1>
          <p className="text-indigo-100 text-lg max-w-2xl mx-auto lg:mx-0 mb-8">Stop wasting hours searching scattered websites. Tell us your skills and goals, and our AI recommends the most relevant free courses from top platforms — in seconds.</p>
          <div className="flex flex-wrap gap-4 justify-center lg:justify-start">
            <Link to="/recommend" className="inline-flex w-full sm:w-auto justify-center items-center gap-2 bg-gradient-to-r from-amber-400 to-orange-400 text-slate-950 font-bold px-8 py-4 rounded-xl hover:from-amber-300 hover:to-orange-300 transition shadow-lg shadow-amber-500/30 text-lg">Start Learning — It's Free</Link>
            <a href="#how-it-works" className="inline-flex w-full sm:w-auto justify-center items-center gap-2 bg-white/10 border border-white/25 text-white font-semibold px-8 py-4 rounded-xl hover:bg-white/20 transition text-lg">How It Works</a>
          </div>
          <div className="flex flex-wrap justify-center lg:justify-start gap-6 mt-10 text-sm text-indigo-100"><span><span className="text-amber-300 font-bold">✓</span> 100% Free Courses</span><span><span className="text-amber-300 font-bold">✓</span> Personalized by AI</span><span><span className="text-amber-300 font-bold">✓</span> Top 5–10 Matches</span><span><span className="text-amber-300 font-bold">✓</span> No Sign-up Needed</span></div>
          </div>
          <div className="relative anim-fade-up anim-delay-2 mt-4 lg:mt-0 lg:col-span-5">
            <div className="relative mx-auto w-64 h-64 sm:w-80 sm:h-80 lg:w-[26rem] lg:h-[26rem]">
              <div className="absolute -inset-6 bg-gradient-to-tr from-amber-400/40 via-fuchsia-500/30 to-indigo-500/40 rounded-full blur-2xl" />
              <div className="absolute -inset-3 rounded-full border-2 border-dashed border-white/30" />
              <div className="absolute inset-0 rounded-full bg-gradient-to-tr from-amber-400 via-fuchsia-500 to-indigo-500 p-[5px] shadow-2xl">
                <img src="/learnsphere-banner.png" alt="LearnSphere AI — AI-Powered Personalized Free Course Recommendation System" className="w-full h-full rounded-full object-cover object-[68%_center] border-4 border-white/40" />
              </div>
              <div className="absolute -bottom-4 -left-4 sm:-left-10 bg-white text-slate-800 rounded-2xl shadow-xl px-5 py-3.5 hidden sm:flex items-center gap-3"><span className="text-2xl font-extrabold text-amber-500">{live.courses}</span><span className="text-sm font-semibold leading-tight">Curated Free<br/>Courses</span></div>
              <div className="absolute -top-3 -right-2 sm:-right-8 bg-white text-slate-800 rounded-2xl shadow-xl px-4 py-2.5 hidden sm:flex items-center gap-2 text-sm font-semibold"><Sparkles size={16} className="text-indigo-600"/> AI-Powered Matching</div>
            </div>
          </div>
        </div>
      </section>

      <section className="bg-white border-b border-slate-100">
        <div className="max-w-7xl mx-auto px-4 py-10 grid grid-cols-2 lg:grid-cols-4 gap-8 text-center">
          <div><p className="text-3xl md:text-4xl font-extrabold text-amber-500">{live.courses}</p><p className="text-sm text-slate-500 font-medium mt-1">Curated Free Courses</p></div>
          <div><p className="text-3xl md:text-4xl font-extrabold text-indigo-600">{live.subjects}</p><p className="text-sm text-slate-500 font-medium mt-1">Learning Subjects</p></div>
          <div><p className="text-3xl md:text-4xl font-extrabold text-violet-600">{live.platforms}</p><p className="text-sm text-slate-500 font-medium mt-1">Top Global Platforms</p></div>
          <div><p className="text-3xl md:text-4xl font-extrabold text-amber-500">100%</p><p className="text-sm text-slate-500 font-medium mt-1">Free — No Sign-up</p></div>
        </div>
      </section>

      <section id="how-it-works" className="max-w-7xl mx-auto px-4 py-16">
        <h2 className="text-3xl font-bold text-center mb-2">How It Works</h2><div className="mx-auto h-1 w-16 rounded bg-gradient-to-r from-amber-400 to-orange-400 mb-3" />
        <p className="text-center text-slate-500 mb-10">Four simple steps to your personalized learning path.</p>
        <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-6">{steps.map((s,i)=>(<div key={s.title} className="card text-center hover:shadow-lg transition"><div className={`mx-auto w-14 h-14 rounded-2xl ${stepColors[i % stepColors.length]} flex items-center justify-center mb-4`}><s.icon size={26}/></div><h3 className="font-bold mb-2">{s.title}</h3><p className="text-sm text-slate-500">{s.desc}</p></div>))}</div>
      </section>


      <section className="max-w-7xl mx-auto px-4 pb-16">
        <h2 className="text-3xl font-bold text-center mb-2">Why LearnSphere AI</h2>
        <div className="mx-auto h-1 w-16 rounded bg-gradient-to-r from-amber-400 to-orange-400 mb-10" />
        <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-6">
          <div className="card text-center hover:shadow-lg hover:-translate-y-1 transition"><div className="mx-auto w-14 h-14 rounded-2xl bg-amber-100 text-amber-600 flex items-center justify-center mb-4"><BadgeCheck size={26}/></div><h3 className="font-bold mb-2">100% Free, Always</h3><p className="text-sm text-slate-500">Every recommended course can be accessed completely free — no hidden paywalls.</p></div>
          <div className="card text-center hover:shadow-lg hover:-translate-y-1 transition"><div className="mx-auto w-14 h-14 rounded-2xl bg-indigo-100 text-indigo-600 flex items-center justify-center mb-4"><Brain size={26}/></div><h3 className="font-bold mb-2">AI-Personalized</h3><p className="text-sm text-slate-500">TF-IDF + Cosine Similarity match courses to YOUR skills, goal and level — not generic lists.</p></div>
          <div className="card text-center hover:shadow-lg hover:-translate-y-1 transition"><div className="mx-auto w-14 h-14 rounded-2xl bg-violet-100 text-violet-600 flex items-center justify-center mb-4"><Zap size={26}/></div><h3 className="font-bold mb-2">Instant Results</h3><p className="text-sm text-slate-500">Your Top 5–10 matches with a gold match-score, ready in seconds — no sign-up needed.</p></div>
          <div className="card text-center hover:shadow-lg hover:-translate-y-1 transition"><div className="mx-auto w-14 h-14 rounded-2xl bg-emerald-100 text-emerald-600 flex items-center justify-center mb-4"><ShieldCheck size={26}/></div><h3 className="font-bold mb-2">Trusted Platforms</h3><p className="text-sm text-slate-500">Only well-known learning platforms like Coursera, edX, freeCodeCamp and Kaggle.</p></div>
        </div>
      </section>
      <section className="bg-white border-y border-slate-100"><div className="max-w-5xl mx-auto px-4 py-16">
        <h2 className="text-3xl font-bold text-center mb-4">How the AI Works — In Simple Words</h2>
        <div className="space-y-4 text-slate-600 leading-relaxed">
          <p><strong className="text-slate-900">1. Courses become word lists.</strong> For every course we combine its title, description, tags and subject into one cleaned text.</p>
          <p><strong className="text-slate-900">2. TF-IDF gives important words more weight.</strong> Common words like "the" count for almost nothing, while rare, meaningful words like "pandas" or "neural network" count a lot. Each course becomes a list of numbers (a vector).</p>
          <p><strong className="text-slate-900">3. Your profile becomes numbers too.</strong> Your skills + goal + subject are converted using the exact same TF-IDF system.</p>
          <p><strong className="text-slate-900">4. Cosine Similarity finds the closest match.</strong> It measures the angle between your vector and each course vector. A small angle = very similar = a high match percentage. Courses are sorted by this score, filtered by your level, and the best ones are shown to you.</p>
        </div>
      </div></section>

      <section className="max-w-7xl mx-auto px-4 py-16">
        <h2 className="text-3xl font-bold text-center mb-2">Popular Learning Categories</h2><div className="mx-auto h-1 w-16 rounded bg-gradient-to-r from-amber-400 to-orange-400 mb-8" />
        <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-5">{categories.map((c,i)=>(<Link key={c.name} to="/recommend" className="card hover:shadow-lg hover:-translate-y-0.5 transition"><c.icon className={`${i % 2 ? "text-amber-500" : "text-indigo-600"} mb-3`} size={28}/><h3 className="font-bold">{c.name}</h3><p className="text-sm text-slate-500">{c.desc}</p></Link>))}</div>
      </section>



      <section className="max-w-7xl mx-auto px-4 pb-16">
        <h2 className="text-3xl font-bold text-center mb-2">Explore All Subjects</h2>
        <div className="mx-auto h-1 w-16 rounded bg-gradient-to-r from-amber-400 to-orange-400 mb-8" />
        <div className="flex flex-wrap justify-center gap-2.5">
          {(subjectList.length ? subjectList : categories.map(c => c.name)).map(s => (
            <Link key={s} to="/recommend" className="px-4 py-2 rounded-full border border-indigo-200 bg-white text-indigo-700 font-semibold text-sm hover:bg-amber-100 hover:border-amber-300 hover:text-amber-700 transition shadow-sm">{s}</Link>
          ))}
        </div>
        <p className="text-center text-sm text-slate-500 mt-5">This list is live — every subject the admin adds appears here automatically.</p>
      </section>
      <section className="max-w-7xl mx-auto px-4 pb-16">
        <div className="relative overflow-hidden rounded-3xl bg-gradient-to-br from-slate-950 via-indigo-950 to-violet-950 text-white px-6 py-12 text-center">
          <div className="pointer-events-none absolute -top-20 left-1/4 h-56 w-56 rounded-full bg-indigo-600/30 blur-3xl" />
          <div className="pointer-events-none absolute -bottom-24 right-1/4 h-56 w-56 rounded-full bg-amber-500/20 blur-3xl" />
          <h2 className="relative text-2xl md:text-3xl font-bold mb-3">Built on a Professional AI Stack</h2>
          <p className="relative text-indigo-200 text-sm md:text-base mb-8">The same technologies used in real-world recommendation systems.</p>
          <div className="relative flex flex-wrap justify-center gap-2.5">
            {['React','FastAPI','Python','MongoDB Atlas','scikit-learn','TF-IDF','Cosine Similarity','JWT Security','Tailwind CSS'].map(t=><span key={t} className="rounded-full border border-white/15 bg-white/5 px-4 py-1.5 text-sm font-medium text-indigo-100 hover:border-amber-400/50 hover:text-white transition">{t}</span>)}
          </div>
        </div>
      </section>
      <section className="max-w-7xl mx-auto px-4 pb-16"><div className="card text-center">
        <h2 className="text-2xl font-bold mb-4">Supported Platforms</h2>
        <div className="flex flex-wrap justify-center gap-3">{platforms.map(p=><span key={p} className="px-4 py-2 bg-indigo-50 text-indigo-700 font-semibold rounded-full text-sm hover:bg-amber-100 hover:text-amber-700 transition">{p}</span>)}</div>
        <p className="text-sm text-slate-500 mt-4">Only courses that can genuinely be accessed for free are recommended.</p>
      </div></section>
    </div>
  )
}
