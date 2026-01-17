interface ScoreCardProps {
  title: string;
  score: number;
  credibility: number;
  activity: number;
  influence: number;
  platform: string;
}

const ScoreCard = ({ title, score, credibility, activity, influence, platform }: ScoreCardProps) => {
  const getScoreColor = (score: number) => {
    if (score >= 70) return 'text-green-600'
    if (score >= 40) return 'text-yellow-600'
    return 'text-red-600'
  }

  const getScoreLabel = (score: number) => {
    if (score >= 80) return 'Excellent'
    if (score >= 60) return 'Good'
    if (score >= 40) return 'Fair'
    if (score >= 20) return 'Poor'
    return 'Very Poor'
  }

  return (
    <div className="score-card">
      <div className="flex items-center justify-between mb-4">
        <h3 className="text-lg font-semibold">{title}</h3>
        <span className="text-xs opacity-75 uppercase">{platform}</span>
      </div>

      <div className="text-center mb-6">
        <div className="text-5xl font-bold mb-2">{Math.round(score)}</div>
        <div className="text-sm opacity-90">{getScoreLabel(score)}</div>
      </div>

      <div className="space-y-3">
        <div>
          <div className="flex justify-between text-sm mb-1">
            <span>Credibility</span>
            <span>{Math.round(credibility)}</span>
          </div>
          <div className="w-full bg-white bg-opacity-30 rounded-full h-2">
            <div
              className="bg-white h-2 rounded-full transition-all"
              style={{ width: `${credibility}%` }}
            />
          </div>
        </div>

        <div>
          <div className="flex justify-between text-sm mb-1">
            <span>Activity</span>
            <span>{Math.round(activity)}</span>
          </div>
          <div className="w-full bg-white bg-opacity-30 rounded-full h-2">
            <div
              className="bg-white h-2 rounded-full transition-all"
              style={{ width: `${activity}%` }}
            />
          </div>
        </div>

        <div>
          <div className="flex justify-between text-sm mb-1">
            <span>Influence</span>
            <span>{Math.round(influence)}</span>
          </div>
          <div className="w-full bg-white bg-opacity-30 rounded-full h-2">
            <div
              className="bg-white h-2 rounded-full transition-all"
              style={{ width: `${influence}%` }}
            />
          </div>
        </div>
      </div>
    </div>
  )
}

export default ScoreCard
