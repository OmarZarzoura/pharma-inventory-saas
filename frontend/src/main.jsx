import React from 'react'
import { createRoot } from 'react-dom/client'

function App(){
  return <div style={{padding:20}}>
    <h1>Pharma Inventory Dashboard</h1>
    <p>Connect this UI to the FastAPI backend.</p>
  </div>
}

createRoot(document.getElementById('root')).render(<App/>)
