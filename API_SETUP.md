# API Credentials Setup Guide

This guide will help you obtain the necessary API credentials to run RepuFi.io.

## Table of Contents

1. [Twitter API Credentials](#twitter-api-credentials)
2. [Ethos API Credentials](#ethos-api-credentials)
3. [Environment Configuration](#environment-configuration)

---

## Twitter API Credentials

RepuFi.io uses Twitter OAuth 2.0 to authenticate users and fetch their tweets for analysis.

### Step 1: Create a Twitter Developer Account

1. Go to [Twitter Developer Portal](https://developer.twitter.com/en/portal/dashboard)
2. Sign in with your Twitter account
3. If you don't have a developer account, click "Sign up" and complete the application
   - Describe your use case: "Building a reputation analysis tool for Twitter users"
   - Agree to the Developer Agreement and Policy

### Step 2: Create a New App

1. Once approved, go to the [Developer Portal Dashboard](https://developer.twitter.com/en/portal/dashboard)
2. Click on "Projects & Apps" in the left sidebar
3. Click "+ Create App" or "+ Add App"
4. Name your app (e.g., "RepuFi.io")
5. Save the API Key and API Secret that are displayed (you'll need these later)

### Step 3: Configure OAuth 2.0

1. In your app settings, find the "User authentication settings" section
2. Click "Set up" to configure OAuth 2.0
3. Configure the following settings:
   - **App permissions**: Read
   - **Type of App**: Web App, Automated App or Bot
   - **App info**:
     - Callback URI / Redirect URL: `http://localhost:3000/auth/callback` (for development)
     - For production, add: `https://yourdomain.com/auth/callback`
     - Website URL: `http://localhost:3000` (or your production URL)
4. Save your settings

### Step 4: Get Your Credentials

After setting up OAuth 2.0, you'll receive:
- **Client ID** (OAuth 2.0)
- **Client Secret** (OAuth 2.0)

Save these credentials. You'll add them to your `.env` file:

```env
TWITTER_CLIENT_ID=your_client_id_here
TWITTER_CLIENT_SECRET=your_client_secret_here
TWITTER_REDIRECT_URI=http://localhost:3000/auth/callback
```

### API Endpoints Used

RepuFi.io uses the following Twitter API v2 endpoints:
- `GET /2/users/me` - Get authenticated user's profile
- `GET /2/users/:id/tweets` - Fetch user's tweets (up to 100 recent tweets)

### Rate Limits

Twitter API has rate limits:
- **OAuth 2.0 User Context**: 15 requests per 15 minutes for user timeline
- **Basic/Free Tier**: 500,000 tweets per month

For production use, consider upgrading to Twitter API Pro or Enterprise for higher limits.

---

## Ethos API Credentials

Ethos is a reputation network that provides credibility scores for Twitter users and Ethereum addresses.

### Step 1: Visit Ethos Network

1. Go to [Ethos Network](https://ethos.network) or [Ethos API Documentation](https://docs.ethos.network)
2. Sign up for an account

### Step 2: Request API Access

1. Navigate to the API section or developer portal
2. Request API access
3. You may need to:
   - Describe your use case
   - Provide your Twitter handle
   - Link your Ethereum wallet

### Step 3: Get API Key

Once approved, you'll receive:
- **API Key**
- **API Base URL** (usually `https://api.ethos.network/v1`)

Add these to your `.env` file:

```env
ETHOS_API_KEY=your_ethos_api_key_here
ETHOS_API_URL=https://api.ethos.network/v1
```

### Note on Ethos Integration

**Important**: As of now, the exact Ethos API endpoints and authentication methods may vary. The current implementation in RepuFi.io includes:
- Fetching reputation by Twitter username
- Fetching reputation by Ethereum address

If the Ethos API structure differs from our implementation, you may need to adjust the `backend/app/services/ethos_service.py` file accordingly.

### Mock Data Fallback

RepuFi.io is configured to use mock data by default if Ethos API is not available. To enable this:

```env
USE_MOCK_DATA=true
```

This allows you to test the application without real Ethos API credentials.

---

## Environment Configuration

### Backend Configuration

Create a `.env` file in the `backend/` directory:

```bash
cd backend
cp .env.example .env
```

Edit the `.env` file with your credentials:

```env
# Flask Configuration
FLASK_ENV=development
SECRET_KEY=your-random-secret-key-change-this
JWT_SECRET_KEY=your-jwt-secret-key-change-this

# Database
DATABASE_URL=sqlite:///repufi_dev.db

# Twitter API
TWITTER_CLIENT_ID=your_twitter_client_id
TWITTER_CLIENT_SECRET=your_twitter_client_secret
TWITTER_REDIRECT_URI=http://localhost:3000/auth/callback

# Ethos API
ETHOS_API_KEY=your_ethos_api_key
ETHOS_API_URL=https://api.ethos.network/v1

# Application Settings
USE_MOCK_DATA=true
TWEETS_TO_ANALYZE=100

# Server
PORT=5000
```

### Frontend Configuration

Create a `.env` file in the `frontend/` directory:

```bash
cd frontend
cp .env.example .env
```

Edit the `.env` file:

```env
VITE_API_URL=http://localhost:5000/api
```

For production, change to your production API URL:

```env
VITE_API_URL=https://api.repufi.io/api
```

---

## Production Deployment

### Additional Steps for Production

1. **Generate Secure Keys**:
   ```bash
   python -c "import secrets; print(secrets.token_urlsafe(32))"
   ```
   Use this for `SECRET_KEY` and `JWT_SECRET_KEY`

2. **Update Redirect URIs**:
   - Add your production domain to Twitter App settings
   - Update `TWITTER_REDIRECT_URI` in your `.env`

3. **Database**:
   - Use PostgreSQL instead of SQLite for production
   - Update `DATABASE_URL` to your PostgreSQL connection string:
     ```env
     DATABASE_URL=postgresql://user:password@host:port/database
     ```

4. **Set Mock Data to False**:
   ```env
   USE_MOCK_DATA=false
   ```

5. **Enable HTTPS**:
   - Ensure your production deployment uses HTTPS
   - Update all URLs in your environment configuration

---

## Troubleshooting

### Twitter API Issues

**Issue**: "Invalid client_id"
- **Solution**: Verify your `TWITTER_CLIENT_ID` is correct and matches the one in the Twitter Developer Portal

**Issue**: "Callback URL mismatch"
- **Solution**: Ensure the redirect URI in your `.env` file matches exactly what's configured in your Twitter App settings

**Issue**: "403 Forbidden" when fetching tweets
- **Solution**: Check that your app has "Read" permissions enabled

### Ethos API Issues

**Issue**: "Ethos API key not configured"
- **Solution**: Set `USE_MOCK_DATA=true` to use mock data, or obtain valid Ethos API credentials

**Issue**: "404 Not Found" for Ethos endpoints
- **Solution**: Verify the `ETHOS_API_URL` is correct and the API version matches

### General Issues

**Issue**: CORS errors in browser
- **Solution**: The Flask backend has CORS enabled. Ensure the frontend is accessing the correct API URL

**Issue**: Database errors on startup
- **Solution**: Delete the database file and let Flask recreate it:
  ```bash
  rm backend/repufi_dev.db
  python backend/run.py
  ```

---

## Support

For additional help:
- Twitter API: [Twitter Developer Docs](https://developer.twitter.com/en/docs)
- Ethos Network: [Ethos Documentation](https://docs.ethos.network)
- RepuFi.io: [GitHub Issues](https://github.com/yourusername/RepuFi.io/issues)
