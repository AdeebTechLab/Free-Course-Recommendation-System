import { Loader2 } from 'lucide-react'
export default function Loading({ text = 'Loading...' }) {
  return <div className="flex flex-col items-center justify-center py-16 text-indigo-600 gap-3"><Loader2 size={36} className="animate-spin"/><p className="text-sm font-medium text-slate-500">{text}</p></div>
}
