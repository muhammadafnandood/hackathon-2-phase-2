// Constants for JWT claims
export const JWT_CLAIMS = {
  USER_ID: 'user_id',
  EMAIL: 'email',
  EXPIRATION: 'exp',
  ISSUED_AT: 'iat',
  JWT_ID: 'jti'
};

// Default expiration time (7 days in seconds)
export const DEFAULT_JWT_EXPIRATION = 7 * 24 * 60 * 60; // 7 days in seconds

// JWT algorithm
export const JWT_ALGORITHM = 'HS256';

// Token type
export const TOKEN_TYPE = 'Bearer';