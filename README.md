# RepuFi.io - Twitter Reputation Analyzer

RepuFi.io is a comprehensive web application that analyzes Twitter accounts to provide reputation scores and behavioral trait analysis. By integrating with reputation systems like Ethos and analyzing tweet patterns, RepuFi.io gives users insights into their Twitter presence and credibility.

## Features

### Reputation Scoring
- **RepuFi Score**: Overall reputation score based on multiple factors
- **Ethos Integration**: Pulls reputation data from Ethos Network
- **Multi-dimensional Analysis**: Credibility, Activity, and Influence metrics

### Behavioral Trait Detection
- **Shill Score**: Identifies promotional and shilling behavior
- **Reply Guy Score**: Measures tendency to reply vs. create original content
- **Seriousness Score**: Evaluates professionalism and thoughtfulness
- **Spam Detection**: Identifies spammy patterns in tweets
- **Originality Ratio**: Measures original content vs. retweets

### Tweet Analysis
- Analyzes up to 100 recent tweets
- Detects patterns, keywords, and engagement metrics
- Sentiment analysis
- Spam likelihood assessment

## Tech Stack

### Backend
- **Flask** - Python web framework
- **SQLAlchemy** - Database ORM
- **Flask-JWT-Extended** - JWT authentication
- **Tweepy** - Twitter API integration
- **TextBlob** - Natural language processing
- **PostgreSQL** - Production database (SQLite for development)

### Frontend
- **React 18** - UI library
- **TypeScript** - Type-safe JavaScript
- **Vite** - Build tool and dev server
- **TailwindCSS** - Utility-first CSS framework
- **React Query** - Data fetching and caching
- **React Router** - Client-side routing
- **Axios** - HTTP client

## Project Structure

```
RepuFi.io/
├── backend/                    # Flask backend
│   ├── app/
│   │   ├── models/            # Database models
│   │   ├── routes/            # API endpoints
│   │   ├── services/          # Business logic
│   │   ├── utils/             # Helper functions
│   │   ├── __init__.py        # App factory
│   │   └── config.py          # Configuration
│   ├── migrations/            # Database migrations
│   ├── tests/                 # Backend tests
│   ├── .env.example           # Environment template
│   ├── requirements.txt       # Python dependencies
│   └── run.py                 # Entry point
│
├── frontend/                  # React frontend
│   ├── src/
│   │   ├── components/       # React components
│   │   ├── pages/            # Page components
│   │   ├── services/         # API services
│   │   ├── types/            # TypeScript types
│   │   ├── styles/           # CSS styles
│   │   ├── App.tsx           # Root component
│   │   └── main.tsx          # Entry point
│   ├── public/               # Static assets
│   ├── .env.example          # Environment template
│   ├── package.json          # Node dependencies
│   ├── tsconfig.json         # TypeScript config
│   ├── vite.config.ts        # Vite config
│   └── tailwind.config.js    # Tailwind config
│
├── API_SETUP.md              # API credentials guide
├── README.md                 # This file
└── LICENSE                   # Apache 2.0 License
```

## Getting Started

### Prerequisites

- Python 3.9+
- Node.js 18+
- npm or yarn
- Twitter Developer Account
- (Optional) Ethos API access

### Installation

#### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/X-tra-Telegram.git
cd X-tra-Telegram
```

#### 2. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Edit .env with your API credentials (see API_SETUP.md)
# At minimum, set:
# - SECRET_KEY
# - JWT_SECRET_KEY
# - TWITTER_CLIENT_ID
# - TWITTER_CLIENT_SECRET

# Initialize database
python run.py
```

The backend will start on `http://localhost:5000`

#### 3. Frontend Setup

```bash
# Navigate to frontend directory (in a new terminal)
cd frontend

# Install dependencies
npm install

# Create .env file
cp .env.example .env

# Start development server
npm run dev
```

The frontend will start on `http://localhost:3000`

### Getting API Credentials

See [API_SETUP.md](./API_SETUP.md) for detailed instructions on obtaining:
- Twitter API credentials (OAuth 2.0)
- Ethos API credentials

For quick testing, you can use mock data by setting `USE_MOCK_DATA=true` in the backend `.env` file.

## Usage

### 1. Connect Twitter Account

1. Visit `http://localhost:3000`
2. Click "Connect Twitter Account"
3. Authorize the application via Twitter OAuth
4. You'll be redirected to your dashboard

### 2. Analyze Your Account

1. On the dashboard, click "Analyze Account"
2. The app will:
   - Fetch your recent tweets (up to 100)
   - Analyze each tweet for patterns
   - Calculate behavioral traits
   - Fetch Ethos reputation score (if available)
   - Generate overall RepuFi score

### 3. View Results

Your dashboard will display:
- **Profile Overview**: Followers, tweets, account info
- **Reputation Scores**: RepuFi and Ethos scores
- **Behavioral Traits**: Detailed breakdown of your Twitter behavior

### 4. Share Your Profile

Users can view your public profile at:
```
http://localhost:3000/profile/{your_username}
```

## API Endpoints

### Authentication
- `GET /api/auth/twitter/authorize` - Get Twitter OAuth URL
- `POST /api/auth/twitter/callback` - Handle OAuth callback
- `POST /api/auth/logout` - Logout

### User
- `GET /api/user/me` - Get current user
- `GET /api/user/{username}` - Get user by username
- `GET /api/user/me/stats` - Get user statistics

### Reputation
- `POST /api/reputation/analyze` - Analyze user's Twitter account
- `GET /api/reputation/dashboard` - Get full dashboard data
- `GET /api/reputation/dashboard/{username}` - Public dashboard
- `GET /api/reputation/scores` - Get reputation scores
- `GET /api/reputation/traits` - Get user traits

## Development

### Running Tests

```bash
# Backend tests
cd backend
pytest

# Frontend tests (if added)
cd frontend
npm run test
```

### Database Migrations

```bash
cd backend
flask db init
flask db migrate -m "Migration message"
flask db upgrade
```

### Building for Production

#### Backend

```bash
cd backend
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 "app:create_app('production')"
```

#### Frontend

```bash
cd frontend
npm run build
# Serve the dist/ folder with your web server
```

## How It Works

### Analysis Pipeline

1. **Data Collection**
   - Authenticate user via Twitter OAuth 2.0
   - Fetch user profile and recent tweets (up to 100)
   - Fetch Ethos reputation score

2. **Tweet Analysis**
   - Parse each tweet for content, mentions, hashtags, URLs
   - Detect promotional keywords and patterns
   - Calculate seriousness score based on language
   - Analyze sentiment using TextBlob
   - Identify spam indicators

3. **Trait Calculation**
   - **Shill Score**: Count promotional keywords, excessive emojis, ticker symbols
   - **Reply Guy Score**: Ratio of replies to original tweets
   - **Seriousness Score**: Professional language, proper grammar, thoughtful content
   - **Spam Score**: High mention count, excessive hashtags, repetitive content

4. **Reputation Scoring**
   - Combine Ethos score (if available)
   - Factor in behavioral traits
   - Consider account metrics (followers, age, verification)
   - Generate overall RepuFi score (0-100)

5. **Storage & Display**
   - Store all results in database
   - Display on user dashboard
   - Make available via public profile

## License

This project is licensed under the Apache License 2.0 - see the [LICENSE](LICENSE) file for details.

---

Built with ❤️ for the crypto and Web3 community
