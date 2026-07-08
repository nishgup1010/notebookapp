import {useState,useEffect} from 'react'
import {useRouter} from 'next/router'
import ReactMarkdown from 'react-markdown'

export default function Note(){
  const r = useRouter()
  const {id} = r.query
  const [note,setNote] = useState(null)
  useEffect(()=>{if(!id) return; fetch(process.env.NEXT_PUBLIC_API_URL+'/notes/'+id,{headers:{Authorization:'Bearer '+localStorage.getItem('token')}}).then(r=>r.json()).then(setNote)},[id])
  if(!note) return <div>Loading...</div>
  return (
    <div className="p-6">
      <h1>{note.title}</h1>
      <ReactMarkdown>{note.body}</ReactMarkdown>
    </div>
  )
}
