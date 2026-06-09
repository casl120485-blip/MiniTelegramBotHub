import { useState } from 'react'
import { Search, Loader } from 'lucide-react'
import './SearchBar.css'

interface SearchBarProps {
  onSearch: (input: string) => void
  loading: boolean
}

export default function SearchBar({ onSearch, loading }: SearchBarProps) {
  const [input, setInput] = useState('')

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    onSearch(input)
  }

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    setInput(e.target.value)
  }

  return (
    <form onSubmit={handleSubmit} className="search-form">
      <div className="search-input-wrapper">
        <input
          type="text"
          value={input}
          onChange={handleChange}
          placeholder="Ingresa número de teléfono, URL, email o IP..."
          className="search-input"
          disabled={loading}
        />
        <button
          type="submit"
          disabled={loading}
          className="search-button"
        >
          {loading ? (
            <Loader className="icon-spinning" size={20} />
          ) : (
            <Search size={20} />
          )}
        </button>
      </div>
      <div className="search-examples">
        <p>Ejemplos: +34612345678 | https://example.com | test@email.com | 192.168.1.1</p>
      </div>
    </form>
  )
}
