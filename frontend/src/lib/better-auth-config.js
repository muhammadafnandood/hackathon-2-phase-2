// lib/better-auth-config.js
import { betterAuth } from "better-auth";
import { JWT } from 'jose';

// Initialize Better Auth with JWT configuration
export const auth = betterAuth({
  secret: process.env.BETTER_AUTH_SECRET,
  database: {
    provider: 'sqlite', // This would be configured based on your needs
    url: process.env.DATABASE_URL,
  },
  // JWT configuration
  jwt: {
    secret: process.env.BETTER_AUTH_SECRET,
    expiresIn: '7d', // 7 days expiry
  },
  socialProviders: {
    // Add social providers if needed
  },
  emailAndPassword: {
    enabled: true,
  }
});