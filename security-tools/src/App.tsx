import { useState } from 'react'
import SearchBar from './components/SearchBar'
import ResultsDisplay from './components/ResultsDisplay'
import { analyzeInput } from './services/analyzer'
import './App.css'

export interface AnalysisResult {
  type: 'phone' | 'url' | 'email' | 'ip' | 'unknown'
  value: string
  riskLevel: 'safe' | 'warning' | 'danger'
  reports: number
  platforms: string[]
  details: {
    verified: boolean
    lastChecked: string
    description: string
    recommendations: string[]
  }
}

function App() {
  const [results, setResults] = useState<AnalysisResult | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const handleSearch = async (input: string) => {
    if (!input.trim()) {
      setError('Por favor ingresa un valor para analizar')
      return
    }

    setLoading(true)
    setError(null)
    
    try {
      const result = await analyzeInput(input)
      setResults(result)
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Error al analizar la información')
      setResults(null)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="app-container">
      <div className="app-card">
        <header className="app-header">
          <h1>🛡️ Security Tools</h1>
          <p>Extractor de Información y Análisis de Riesgos</p>
        </header>

        <SearchBar onSearch={handleSearch} loading={loading} />

        {error && <div className="error-message">{error}</div>}

        {results && <ResultsDisplay result={results} />}
      </div>
    </div>
  )
}

export default App
