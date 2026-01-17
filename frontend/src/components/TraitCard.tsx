interface TraitCardProps {
  title: string;
  value: number;
  label: string;
  description: string;
  icon: string;
}

const TraitCard = ({ title, value, label, description, icon }: TraitCardProps) => {
  const getTraitColor = (value: number, traitName: string) => {
    // For shill and spam, lower is better
    if (traitName.includes('Shill') || traitName.includes('Spam')) {
      if (value < 20) return 'trait-low'
      if (value < 50) return 'trait-medium'
      return 'trait-high'
    }

    // For seriousness and originality, higher is better
    if (traitName.includes('Seriousness') || traitName.includes('Originality')) {
      if (value >= 70) return 'trait-low' // Green for good
      if (value >= 40) return 'trait-medium'
      return 'trait-high' // Red for bad
    }

    // Default
    if (value < 30) return 'trait-low'
    if (value < 70) return 'trait-medium'
    return 'trait-high'
  }

  return (
    <div className="card hover:shadow-lg transition-shadow">
      <div className="flex items-start justify-between mb-4">
        <div className="text-4xl">{icon}</div>
        <span className={`trait-badge ${getTraitColor(value, title)}`}>
          {label}
        </span>
      </div>

      <h3 className="text-lg font-semibold mb-2">{title}</h3>
      <p className="text-sm text-gray-600 mb-4">{description}</p>

      <div className="flex items-center justify-between">
        <div className="flex-1 bg-gray-200 rounded-full h-3 mr-3">
          <div
            className="bg-primary-500 h-3 rounded-full transition-all"
            style={{ width: `${value}%` }}
          />
        </div>
        <span className="text-lg font-bold text-primary-600">{Math.round(value)}</span>
      </div>
    </div>
  )
}

export default TraitCard
