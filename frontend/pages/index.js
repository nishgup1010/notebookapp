import useSWR from 'swr'
import Link from 'next/link'

const fetcher = (url) => fetch(url).then(r=>r.json())

export default function Home(){
  const {data} = useSWR(process.env.NEXT_PUBLIC_API_URL + '/notes', fetcher)
  return (
    <div className="p-6">
      <h1 className="text-2xl">Notes</h1>
      <Link href="/login">Login</Link>
      <ul>
        {data && data.map(n => <li key={n.id}><Link href={'/notes/'+n.id}>{n.title}</Link></li>)}
      </ul>
    </div>
  )
}
