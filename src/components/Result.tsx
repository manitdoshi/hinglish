import React from 'react'

type Row = { before?: string; after?: string; changed: boolean }

export default function Result({normalized, rows}:{normalized:string, rows: Row[]}) {
  return (
    <div style={{border:'1px solid #ddd', padding:16, borderRadius:8, marginTop:16}}>
      <h3>Normalized</h3>
      <p style={{fontSize:18}}>{normalized}</p>
      <h4 style={{marginTop:16}}>Token Diff</h4>
      <table style={{width:'100%', borderCollapse:'collapse'}}>
        <thead>
          <tr><th style={{textAlign:'left'}}>Before</th><th style={{textAlign:'left'}}>After</th></tr>
        </thead>
        <tbody>
          {rows.map((r,idx)=>(
            <tr key={idx} style={{background:r.changed?'#fff7e6':'transparent'}}>
              <td style={{padding:6, borderTop:'1px solid #eee'}}>{r.before ?? ''}</td>
              <td style={{padding:6, borderTop:'1px solid #eee', fontWeight:r.changed?600:400}}>{r.after ?? ''}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}