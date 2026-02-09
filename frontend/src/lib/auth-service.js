// lib/auth-service.js
import { signOut } from './auth'; // Import signOut from auth module

class AuthService {
  /**
   * Checks if we're running in a browser environment
   */
  static isBrowser() {
    return typeof window !== 'undefined';
  }

  /**
   * Handles user login and stores the JWT token
   */
  static async login(email, password) {
    try {
      const response = await fetch('/api/auth/login', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ email, password }),
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Login failed');
      }

      const data = await response.json();

      // Store the token only in browser environment
      if (this.isBrowser()) {
        localStorage.setItem('auth-token', data.token);

        // Store user info
        localStorage.setItem('user', JSON.stringify(data.user));
      }

      return data;
    } catch (error) {
      console.error('Login error:', error);
      throw error;
    }
  }

  /**
   * Handles user signup and automatically logs in
   */
  static async signup(email, password) {
    try {
      const response = await fetch('/api/auth/signup', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ email, password }),
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Signup failed');
      }

      const data = await response.json();
      
      // After successful signup, automatically login
      return await this.login(email, password);
    } catch (error) {
      console.error('Signup error:', error);
      throw error;
    }
  }

  /**
   * Handles user logout and clears the JWT token
   */
  static async logout() {
    try {
      // Clear the stored token only in browser environment
      if (this.isBrowser()) {
        localStorage.removeItem('auth-token');
        localStorage.removeItem('user');
      }

      // Call the signOut function from better-auth if needed
      if (typeof signOut !== 'undefined') {
        await signOut();
      }
    } catch (error) {
      console.error('Logout error:', error);
      throw error;
    }
  }

  /**
   * Gets the current user's token
   */
  static getToken() {
    if (this.isBrowser()) {
      return localStorage.getItem('auth-token');
    }
    return null;
  }

  /**
   * Checks if the user is authenticated
   */
  static isAuthenticated() {
    const token = this.getToken();
    if (!token) {
      return false;
    }

    // Check if token is expired
    try {
      const currentTime = Math.floor(Date.now() / 1000);
      // Simple check: if we can't parse the token or it's expired, return false
      const base64Url = token.split('.')[1];
      const base64 = base64Url.replace(/-/g, '+').replace(/_/g, '/');
      const payload = JSON.parse(atob(base64));
      return payload.exp > currentTime;
    } catch (error) {
      console.error('Token validation error:', error);
      return false;
    }
  }

  /**
   * Gets the current user's information
   */
  static getUser() {
    if (this.isBrowser()) {
      const userStr = localStorage.getItem('user');
      return userStr ? JSON.parse(userStr) : null;
    }
    return null;
  }
}

export default AuthService;