import {useState} from 'react'

export default function Login(){
  const [u, setU] = useState('')
  const [p, setP] = useState('')
  async function submit(e){
    e.preventDefault()
    const res = await fetch(process.env.NEXT_PUBLIC_API_URL + '/auth/login',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({username:u,password:p})})
    const data = await res.json()
    if (data.access_token) localStorage.setItem('token', data.access_token)
  }
  return (
    <form onSubmit={submit} className="p-6">
      <input value={u} onChange={e=>setU(e.target.value)} placeholder="username" />
      <input value={p} onChange={e=>setP(e.target.value)} placeholder="password" type="password" />
      <button type="submit">Login</button>
    </form>
  )
}
