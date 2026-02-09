// lib/token-utils.js
import { jwtDecode } from 'jwt-decode';

/**
 * Checks if a JWT token is expired.
 * @param {string} token - The JWT token to check
 * @returns {boolean} - True if the token is expired, false otherwise
 */
export function isTokenExpired(token) {
  try {
    const decoded = jwtDecode(token);
    const currentTime = Date.now() / 1000; // Convert to seconds
    return decoded.exp < currentTime;
  } catch (error) {
    console.error('Error decoding token:', error);
    return true; // If we can't decode it, treat as expired
  }
}

/**
 * Checks if a JWT token is about to expire (within the specified time).
 * @param {string} token - The JWT token to check
 * @param {number} minutes - The number of minutes to check for (default: 5)
 * @returns {boolean} - True if the token is about to expire, false otherwise
 */
export function isTokenAboutToExpire(token, minutes = 5) {
  try {
    const decoded = jwtDecode(token);
    const currentTime = Date.now() / 1000; // Convert to seconds
    const thresholdTime = currentTime + (minutes * 60); // Convert minutes to seconds
    return decoded.exp < thresholdTime;
  } catch (error) {
    console.error('Error decoding token:', error);
    return true; // If we can't decode it, treat as about to expire
  }
}

/**
 * Gets the expiration time of a JWT token.
 * @param {string} token - The JWT token to check
 * @returns {Date|null} - The expiration date or null if invalid
 */
export function getTokenExpiration(token) {
  try {
    const decoded = jwtDecode(token);
    return new Date(decoded.exp * 1000); // Convert seconds to milliseconds
  } catch (error) {
    console.error('Error decoding token:', error);
    return null;
  }
}

/**
 * Gets the time remaining before a JWT token expires.
 * @param {string} token - The JWT token to check
 * @returns {number|null} - The number of seconds remaining or null if invalid
 */
export function getTimeUntilExpiration(token) {
  try {
    const decoded = jwtDecode(token);
    const currentTime = Date.now() / 1000; // Convert to seconds
    return Math.max(0, decoded.exp - currentTime);
  } catch (error) {
    console.error('Error decoding token:', error);
    return null;
  }
}