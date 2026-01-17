export interface User {
  id: number;
  twitter_id: string;
  username: string;
  display_name: string;
  profile_image_url: string;
  bio: string;
  followers_count: number;
  following_count: number;
  tweet_count: number;
  verified: boolean;
  created_at: string;
  last_analyzed_at?: string;
}

export interface ReputationScore {
  id: number;
  platform: string;
  overall_score: number;
  credibility_score: number;
  activity_score: number;
  influence_score: number;
  fetched_at: string;
}

export interface UserTrait {
  id: number;
  trait_name: string;
  trait_value: number;
  trait_label: string;
  evidence?: any;
  confidence: number;
  analyzed_at: string;
}

export interface DashboardData {
  user: User;
  reputation_scores: Record<string, ReputationScore>;
  traits: Record<string, UserTrait>;
  last_analyzed: string | null;
}

export interface AuthResponse {
  token: string;
  user: User;
}

export interface AnalysisResponse {
  message: string;
  tweets_analyzed: number;
  traits: Record<string, number>;
}
