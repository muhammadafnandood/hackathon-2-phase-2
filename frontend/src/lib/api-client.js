import axios from 'axios';
import { isTokenExpired } from './token-utils';
import tokenRefreshService from './token-refresh-service';

// Create an Axios instance
const apiClient = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000',
});

// Request interceptor to attach JWT token
apiClient.interceptors.request.use(
  (config) => {
    // Get token from wherever it's stored (localStorage, cookie, etc.)
    const token = localStorage.getItem('auth-token'); // Adjust based on your storage method
    
    // Check if token is expired before making request
    if (token && isTokenExpired(token)) {
      // Token is expired, clear it and redirect to login
      localStorage.removeItem('auth-token');
      window.location.href = '/login';
      return Promise.reject(new Error('Token is expired'));
    }
    
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor to handle 401 responses and other token-related issues
apiClient.interceptors.response.use(
  (response) => {
    return response;
  },
  (error) => {
    if (error.response?.status === 401) {
      // Handle unauthorized - clear token and redirect to login
      localStorage.removeItem('auth-token');
      localStorage.removeItem('user');
      window.location.href = '/login';
    } else if (error.response?.status === 403) {
      // Handle forbidden access
      console.error('Forbidden access:', error.response.data);
    } else if (error.code === 'ECONNABORTED' || error.response?.status >= 500) {
      // Handle server errors
      console.error('Server error:', error);
    }
    
    return Promise.reject(error);
  }
);

export default apiClient;