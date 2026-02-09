/** @type {import('next').NextConfig} */
const nextConfig = {
  basePath: '',
  trailingSlash: false,
  reactStrictMode: true,
  async rewrites() {
    return [
      {
        source: '/api/:path*',
        destination: 'http://localhost:8001/api/:path*', // Proxy to backend
      },
    ]
  },
}

module.exports = nextConfig