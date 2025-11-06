import React, { useState } from 'react'
import Result from './components/Result'
import { diffTokens } from './lib/diff'
import { API_BASE } from './config'

type NormalizeOut = {
  normalized: string
  tokens_before: string[]
  tokens_after: string[]
  applied_rules: string[]
  model_used: string
}

export default function App() {
  const [text, setText] = useState('plss yaar mujhe help karo naa')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [out, setOut] = useState<NormalizeOut | null>(null)
  const [history, setHistory] = useState<NormalizeOut[]>([])

  async function normalize() {
    setLoading(true); setError(null)
    try {
      const res = await fetch(`${API_BASE}/api/normalize`, {
        method: 'POST',
        headers: {'Content-Type':'application/json'},
        body: JSON.stringify({text})
      })
      if (!res.ok) throw new Error(`HTTP ${res.status}`)
      const data: NormalizeOut = await res.json()
      setOut(data)
      setHistory(h => [data, ...h].slice(0,10))
    } catch (e:any) {
      setError(e.message)
    } finally {
      setLoading(false)
    }
  }

  const rows = out ? diffTokens(out.tokens_before, out.tokens_after) : []

  return (
    <div style={{maxWidth:800, margin:'40px auto', fontFamily:'Inter, system-ui, sans-serif'}}>
      <h1>Hinglish Normalizer</h1>
      <p style={{opacity:0.8}}>by <b>Manit Doshi</b></p>

      <textarea
        value={text}
        onChange={(e)=>setText(e.target.value)}
        placeholder="Type Hinglish here…"
        style={{width:'100%', minHeight:120, padding:12, borderRadius:8, border:'1px solid #ccc'}}
      />

      <div style={{display:'flex', gap:8, marginTop:12}}>
        <button onClick={normalize} disabled={loading} style={{padding:'8px 14px', borderRadius:8}}>
          {loading ? 'Normalizing…' : 'Normalize'}
        </button>
        <button onClick={()=>{navigator.clipboard.writeText(out?.normalized ?? '')}} disabled={!out} style={{padding:'8px 14px', borderRadius:8}}>
          Copy Output
        </button>
      </div>

      {error && <p style={{color:'crimson'}}>Error: {error}</p>}

      {out && <Result normalized={out.normalized} rows={rows} />}

      {history.length > 0 && (
        <div style={{marginTop:32}}>
          <h3>Recent</h3>
          <ul>
            {history.map((h, i)=>(
              <li key={i} style={{margin:'6px 0'}}>{h.normalized}</li>
            ))}
          </ul>
        </div>
      )}
    </div>
  )
}