// lib/token-refresh-service.js
import { isTokenExpired, isTokenAboutToExpire } from './token-utils';
import AuthService from './auth-service';

class TokenRefreshService {
  constructor() {
    this.refreshThreshold = 5 * 60; // Refresh if token expires in 5 minutes (seconds)
    this.refreshInterval = null;
  }

  /**
   * Starts monitoring the token for expiration.
   */
  startMonitoring() {
    // Check if monitoring is already running
    if (this.refreshInterval) {
      clearInterval(this.refreshInterval);
    }

    // Set up interval to check token status
    this.refreshInterval = setInterval(() => {
      this.checkTokenStatus();
    }, 30000); // Check every 30 seconds
  }

  /**
   * Stops monitoring the token.
   */
  stopMonitoring() {
    if (this.refreshInterval) {
      clearInterval(this.refreshInterval);
      this.refreshInterval = null;
    }
  }

  /**
   * Checks the token status and takes appropriate action.
   */
  async checkTokenStatus() {
    const token = AuthService.getToken();

    if (!token) {
      // No token, nothing to monitor
      return;
    }

    if (isTokenExpired(token)) {
      // Token is already expired, redirect to login
      console.log('Token is expired, redirecting to login...');
      await this.handleExpiredToken();
    } else if (isTokenAboutToExpire(token, this.refreshThreshold / 60)) {
      // Token is about to expire, try to refresh it
      console.log('Token is about to expire, attempting refresh...');
      await this.attemptTokenRefresh();
    }
  }

  /**
   * Handles expired token scenario.
   */
  async handleExpiredToken() {
    // Clear the expired token
    AuthService.logout();
    
    // Redirect to login page
    window.location.href = '/login';
  }

  /**
   * Attempts to refresh the token.
   * Note: This is a simplified implementation.
   * In a real application, you would typically use refresh tokens.
   */
  async attemptTokenRefresh() {
    // In a real implementation, you would call an API endpoint
    // to get a new token using a refresh token.
    // For this implementation, we'll just redirect to login
    // since we're not implementing refresh tokens.
    
    // For now, we'll just check if the user is still authenticated
    // by making a lightweight API call
    try {
      const response = await fetch('/api/auth/verify', {
        method: 'GET',
        headers: {
          'Authorization': `Bearer ${AuthService.getToken()}`
        }
      });
      
      if (!response.ok) {
        // Token is no longer valid, redirect to login
        await this.handleExpiredToken();
      }
    } catch (error) {
      console.error('Error verifying token:', error);
      // If there's an error verifying the token, redirect to login
      await this.handleExpiredToken();
    }
  }

  /**
   * Sets the refresh threshold (in seconds).
   * @param {number} threshold - The number of seconds before expiration to refresh
   */
  setRefreshThreshold(threshold) {
    this.refreshThreshold = threshold;
  }
}

// Create a singleton instance
const tokenRefreshService = new TokenRefreshService();

export default tokenRefreshService;