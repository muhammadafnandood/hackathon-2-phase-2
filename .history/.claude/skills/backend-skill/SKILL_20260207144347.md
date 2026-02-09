---
name: backend-skill
description: Build backend systems by generating routes, handling requests and responses, and connecting applications to databases. Designed for scalable, production-ready APIs.
---

# Backend Skill Design

## Instructions

### 1. Routing
- Generate RESTful API routes
- Organize routes by feature or resource
- Support CRUD operations
- Apply versioning where necessary

### 2. Request & Response Handling
- Parse and validate incoming requests
- Handle query parameters, headers, and body data
- Return structured and meaningful responses
- Implement consistent error handling

### 3. Database Connectivity
- Connect backend services to databases
- Execute queries safely and efficiently
- Manage connections and pooling
- Integrate with ORMs or query builders

## Best Practices
- Follow REST or API design standards
- Keep controllers thin and reusable
- Validate inputs at the boundary
- Use environment variables for configuration
- Handle async operations safely
- Design APIs to be frontend- and mobile-friendly

## Example Structure
```js
// Route definition
GET /users

// Controller
export const getUsers = async (req, res) => {
  const users = await db.users.findMany();
  res.status(200).json(users);
};
