import { useState } from 'react'
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { useNavigate } from 'react-router-dom'
import { reputationService } from '@/services/api'
import ScoreCard from '@/components/ScoreCard'
import TraitCard from '@/components/TraitCard'
import type { DashboardData } from '@/types'

const DashboardPage = () => {
  const navigate = useNavigate()
  const queryClient = useQueryClient()
  const [analyzing, setAnalyzing] = useState(false)

  const { data, isLoading, error } = useQuery<DashboardData>({
    queryKey: ['dashboard'],
    queryFn: reputationService.getDashboard,
  })

  const analyzeMutation = useMutation({
    mutationFn: reputationService.analyzeUser,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['dashboard'] })
      setAnalyzing(false)
    },
    onError: () => {
      setAnalyzing(false)
    },
  })

  const handleAnalyze = () => {
    setAnalyzing(true)
    analyzeMutation.mutate()
  }

  if (!localStorage.getItem('token')) {
    navigate('/')
    return null
  }

  if (isLoading) {
    return (
      <div className="min-h-[calc(100vh-4rem)] flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin text-6xl mb-4">⏳</div>
          <p className="text-gray-600">Loading your dashboard...</p>
        </div>
      </div>
    )
  }

  if (error) {
    return (
      <div className="min-h-[calc(100vh-4rem)] flex items-center justify-center">
        <div className="card max-w-md text-center">
          <div className="text-6xl mb-4">⚠️</div>
          <h2 className="text-2xl font-bold text-red-600 mb-4">Error Loading Dashboard</h2>
          <p className="text-gray-600 mb-6">Please try again later</p>
        </div>
      </div>
    )
  }

  const hasData = data && data.last_analyzed

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      {/* User Header */}
      {data && (
        <div className="card mb-8">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-4">
              <img
                src={data.user.profile_image_url || 'https://via.placeholder.com/80'}
                alt={data.user.display_name}
                className="w-20 h-20 rounded-full"
              />
              <div>
                <h1 className="text-2xl font-bold">{data.user.display_name}</h1>
                <p className="text-gray-600">@{data.user.username}</p>
                <p className="text-sm text-gray-500 mt-1">
                  {data.user.followers_count.toLocaleString()} followers • {data.user.tweet_count.toLocaleString()} tweets
                </p>
              </div>
            </div>
            <button
              onClick={handleAnalyze}
              disabled={analyzing || analyzeMutation.isPending}
              className="btn btn-primary disabled:opacity-50"
            >
              {analyzing || analyzeMutation.isPending ? 'Analyzing...' : hasData ? 'Re-analyze' : 'Analyze Account'}
            </button>
          </div>
          {data.last_analyzed && (
            <p className="text-sm text-gray-500 mt-4">
              Last analyzed: {new Date(data.last_analyzed).toLocaleDateString()}
            </p>
          )}
        </div>
      )}

      {!hasData ? (
        <div className="card text-center py-12">
          <div className="text-6xl mb-4">📊</div>
          <h2 className="text-2xl font-bold mb-4">No Analysis Yet</h2>
          <p className="text-gray-600 mb-6">
            Click "Analyze Account" to start analyzing your Twitter reputation and traits
          </p>
        </div>
      ) : (
        <>
          {/* Reputation Scores */}
          <div className="mb-8">
            <h2 className="text-2xl font-bold mb-4">Reputation Scores</h2>
            <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
              {data?.reputation_scores?.repufi && (
                <ScoreCard
                  title="RepuFi Score"
                  score={data.reputation_scores.repufi.overall_score}
                  credibility={data.reputation_scores.repufi.credibility_score}
                  activity={data.reputation_scores.repufi.activity_score}
                  influence={data.reputation_scores.repufi.influence_score}
                  platform="repufi"
                />
              )}
              {data?.reputation_scores?.ethos && (
                <ScoreCard
                  title="Ethos Score"
                  score={data.reputation_scores.ethos.overall_score}
                  credibility={data.reputation_scores.ethos.credibility_score}
                  activity={data.reputation_scores.ethos.activity_score}
                  influence={data.reputation_scores.ethos.influence_score}
                  platform="ethos"
                />
              )}
            </div>
          </div>

          {/* User Traits */}
          <div>
            <h2 className="text-2xl font-bold mb-4">Behavior Traits</h2>
            <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
              {data?.traits?.shill && (
                <TraitCard
                  title="Shill Score"
                  value={data.traits.shill.trait_value}
                  label={data.traits.shill.trait_label}
                  description="How often you promote projects or tokens"
                  icon="💰"
                />
              )}
              {data?.traits?.reply_guy && (
                <TraitCard
                  title="Reply Guy Score"
                  value={data.traits.reply_guy.trait_value}
                  label={data.traits.reply_guy.trait_label}
                  description="Your tendency to reply vs. post original content"
                  icon="💬"
                />
              )}
              {data?.traits?.seriousness && (
                <TraitCard
                  title="Seriousness Score"
                  value={data.traits.seriousness.trait_value}
                  label={data.traits.seriousness.trait_label}
                  description="How professional and thoughtful your tweets are"
                  icon="🎯"
                />
              )}
              {data?.traits?.spam && (
                <TraitCard
                  title="Spam Score"
                  value={data.traits.spam.trait_value}
                  label={data.traits.spam.trait_label || 'N/A'}
                  description="Likelihood of spammy behavior"
                  icon="🚫"
                />
              )}
              {data?.traits?.originality && (
                <TraitCard
                  title="Originality"
                  value={data.traits.originality.trait_value}
                  label={data.traits.originality.trait_label || 'N/A'}
                  description="Ratio of original content vs. retweets"
                  icon="✨"
                />
              )}
            </div>
          </div>
        </>
      )}
    </div>
  )
}

export default DashboardPage
