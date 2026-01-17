import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { authService } from '@/services/api'

const HomePage = () => {
  const [loading, setLoading] = useState(false)
  const navigate = useNavigate()
  const token = localStorage.getItem('token')

  const handleConnect = async () => {
    setLoading(true)
    try {
      const { authorization_url } = await authService.getAuthorizationUrl()
      window.location.href = authorization_url
    } catch (error) {
      console.error('Failed to get authorization URL:', error)
      setLoading(false)
    }
  }

  if (token) {
    navigate('/dashboard')
    return null
  }

  return (
    <div className="min-h-[calc(100vh-4rem)] flex items-center justify-center">
      <div className="max-w-4xl mx-auto px-4 text-center">
        <h1 className="text-5xl font-bold text-gray-900 mb-6">
          Welcome to <span className="text-primary-600">RepuFi.io</span>
        </h1>
        <p className="text-xl text-gray-600 mb-8">
          Analyze Twitter reputation scores and user behavior traits
        </p>

        <div className="grid md:grid-cols-3 gap-6 mb-12">
          <div className="card">
            <div className="text-4xl mb-4">📊</div>
            <h3 className="text-lg font-semibold mb-2">Reputation Scoring</h3>
            <p className="text-gray-600 text-sm">
              Aggregate reputation data from Ethos and other platforms
            </p>
          </div>

          <div className="card">
            <div className="text-4xl mb-4">🔍</div>
            <h3 className="text-lg font-semibold mb-2">Tweet Analysis</h3>
            <p className="text-gray-600 text-sm">
              Analyze your tweets to detect patterns and behavior traits
            </p>
          </div>

          <div className="card">
            <div className="text-4xl mb-4">🎯</div>
            <h3 className="text-lg font-semibold mb-2">Trait Detection</h3>
            <p className="text-gray-600 text-sm">
              Identify if you're a shill, reply guy, or serious poster
            </p>
          </div>
        </div>

        <button
          onClick={handleConnect}
          disabled={loading}
          className="btn btn-primary text-lg px-8 py-3 disabled:opacity-50"
        >
          {loading ? 'Connecting...' : 'Connect Twitter Account'}
        </button>

        <div className="mt-12 text-left max-w-2xl mx-auto">
          <h2 className="text-2xl font-bold mb-4">What we analyze:</h2>
          <ul className="space-y-3 text-gray-700">
            <li className="flex items-start">
              <span className="text-primary-600 mr-2">•</span>
              <span><strong>Shill Score:</strong> How often you promote projects or tokens</span>
            </li>
            <li className="flex items-start">
              <span className="text-primary-600 mr-2">•</span>
              <span><strong>Reply Guy Score:</strong> Your tendency to reply to others vs. original content</span>
            </li>
            <li className="flex items-start">
              <span className="text-primary-600 mr-2">•</span>
              <span><strong>Seriousness Score:</strong> How professional and thoughtful your tweets are</span>
            </li>
            <li className="flex items-start">
              <span className="text-primary-600 mr-2">•</span>
              <span><strong>Ethos Score:</strong> Your reputation from the Ethos Network</span>
            </li>
            <li className="flex items-start">
              <span className="text-primary-600 mr-2">•</span>
              <span><strong>Overall RepuFi Score:</strong> Combined reputation score based on all factors</span>
            </li>
          </ul>
        </div>
      </div>
    </div>
  )
}

export default HomePage
