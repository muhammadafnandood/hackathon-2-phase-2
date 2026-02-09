# Data Model: Backend REST API & Data Layer

## Database Schema

### User Model
- **id** (UUID, Primary Key): Unique identifier for the user
  - Type: UUID (or String for simplicity)
  - Required: Yes
  - Unique: Yes
  - Purpose: Primary identifier for user records

### Task Model
- **id** (UUID, Primary Key): Unique identifier for the task
  - Type: UUID (or Integer for simplicity)
  - Required: Yes
  - Unique: Yes
  - Purpose: Primary identifier for task records

- **title** (String): Title of the task
  - Type: String (max length 255)
  - Required: Yes
  - Purpose: Brief description of the task

- **description** (Text): Detailed description of the task
  - Type: Text (optional)
  - Required: No
  - Purpose: Extended details about the task

- **completed** (Boolean): Completion status of the task
  - Type: Boolean
  - Required: Yes
  - Default: False
  - Purpose: Track whether the task is completed

- **user_id** (UUID, Foreign Key): Owner of the task
  - Type: UUID (references User.id)
  - Required: Yes
  - Purpose: Establish ownership relationship

- **created_at** (DateTime): Timestamp when task was created
  - Type: DateTime with timezone
  - Required: Yes
  - Default: Current timestamp
  - Purpose: Track creation time

- **updated_at** (DateTime): Timestamp when task was last updated
  - Type: DateTime with timezone
  - Required: Yes
  - Default: Current timestamp, updated on change
  - Purpose: Track last modification time

## Relationships
- **User to Tasks**: One-to-Many (One user can have many tasks)
- **Task to User**: Many-to-One (Many tasks belong to one user)

## Validation Rules
- Task title must not be empty
- User_id must correspond to an existing user
- Task ownership cannot be changed after creation
- Only the owner can modify or delete a task

## State Transitions
- **Task Creation**: New task with completed=False
- **Task Completion**: completed changes from False to True
- **Task Reopening**: completed changes from True to False
- **Task Deletion**: Task record removed from database