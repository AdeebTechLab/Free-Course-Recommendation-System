import { Component } from 'react'
import { Link } from 'react-router-dom'
import { AlertTriangle, Home, RotateCcw } from 'lucide-react'

// Safety net: if any page ever crashes while rendering, the user sees this
// friendly screen (with the real error message) instead of a blank white page.
export default class ErrorBoundary extends Component {
  constructor(props) { super(props); this.state = { error: null } }
  static getDerivedStateFromError(error) { return { error } }
  componentDidCatch(error, info) { console.error('Page crash caught by ErrorBoundary:', error, info) }
  render() {
    if (this.state.error) {
      return (
        <div className="max-w-xl mx-auto px-4 py-20 text-center">
          <div className="card">
            <div className="mx-auto w-14 h-14 rounded-2xl bg-red-100 text-red-600 flex items-center justify-center mb-4"><AlertTriangle size={26} /></div>
            <h1 className="text-2xl font-bold mb-2">Something went wrong on this page</h1>
            <p className="text-sm text-slate-500 mb-4">The rest of LearnSphere AI is fine. This message is the exact error — you can screenshot it for support:</p>
            <pre className="text-left text-xs bg-slate-50 border border-slate-200 rounded-xl p-3 overflow-x-auto text-red-700 mb-6">{String(this.state.error && this.state.error.message ? this.state.error.message : this.state.error)}</pre>
            <div className="flex flex-wrap justify-center gap-3">
              <button onClick={() => window.location.reload()} className="btn-primary"><RotateCcw size={16} /> Reload Page</button>
              <Link to="/" className="btn-secondary"><Home size={16} /> Go Home</Link>
            </div>
          </div>
        </div>
      )
    }
    return this.props.children
  }
}
