---
name: database-skill
description: Design and manage databases including table creation, schema design, and migrations. Built for scalable, production-ready applications.
---

# Database Skill Design

## Instructions

### 1. Schema Design
- Design normalized and efficient database schemas
- Define tables, columns, data types, and constraints
- Establish primary keys and foreign key relationships

### 2. Table Management
- Create and update database tables
- Apply indexes for performance optimization
- Enforce data integrity with constraints

### 3. Migrations
- Create and run database migrations
- Handle schema changes safely over time
- Support rollback and version control of migrations

## Best Practices
- Follow normalization principles (avoid data redundancy)
- Use meaningful table and column names
- Keep migrations small and reversible
- Index frequently queried columns
- Design schemas with scalability in mind
- Maintain environment parity (dev, staging, prod)

## Example Structure

```sql
-- Create table
CREATE TABLE users (
  id UUID PRIMARY KEY,
  email VARCHAR(255) UNIQUE NOT NULL,
  password_hash TEXT NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Migration example
ALTER TABLE users
ADD COLUMN is_active BOOLEAN DEFAULT true;
