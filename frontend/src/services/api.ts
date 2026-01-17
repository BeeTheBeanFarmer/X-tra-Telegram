import axios from 'axios';
import type { AuthResponse, DashboardData, AnalysisResponse, User } from '@/types';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:5000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to requests
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Handle token expiration
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token');
      window.location.href = '/';
    }
    return Promise.reject(error);
  }
);

export const authService = {
  async getAuthorizationUrl() {
    const response = await api.get('/auth/twitter/authorize');
    return response.data;
  },

  async handleCallback(code: string, state: string): Promise<AuthResponse> {
    const response = await api.post('/auth/twitter/callback', { code, state });
    return response.data;
  },

  async logout() {
    const response = await api.post('/auth/logout');
    localStorage.removeItem('token');
    return response.data;
  },
};

export const userService = {
  async getCurrentUser(): Promise<User> {
    const response = await api.get('/user/me');
    return response.data.user;
  },

  async getUserByUsername(username: string): Promise<User> {
    const response = await api.get(`/user/${username}`);
    return response.data.user;
  },

  async getUserStats() {
    const response = await api.get('/user/me/stats');
    return response.data;
  },
};

export const reputationService = {
  async analyzeUser(): Promise<AnalysisResponse> {
    const response = await api.post('/reputation/analyze');
    return response.data;
  },

  async getDashboard(): Promise<DashboardData> {
    const response = await api.get('/reputation/dashboard');
    return response.data;
  },

  async getPublicDashboard(username: string): Promise<DashboardData> {
    const response = await api.get(`/reputation/dashboard/${username}`);
    return response.data;
  },

  async getReputationScores() {
    const response = await api.get('/reputation/scores');
    return response.data.scores;
  },

  async getUserTraits() {
    const response = await api.get('/reputation/traits');
    return response.data.traits;
  },
};

export default api;
