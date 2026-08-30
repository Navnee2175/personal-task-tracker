# Personal Task Tracker

A simple full-stack task management application built with **FastAPI**, **Streamlit**, and **SQLite**.

The application allows users to create, view, edit, complete, reopen, and delete tasks through a browser-based interface. Task data is stored permanently in a local SQLite database.

## Features

- Create new tasks
- Add a title and description
- Set task priority:
  - Low
  - Medium
  - High
- Set task status:
  - To Do
  - In Progress
  - Completed
- Add an optional due date
- View all saved tasks
- Edit existing tasks
- Mark tasks as completed
- Reopen completed tasks
- Delete tasks
- View dashboard statistics:
  - Total tasks
  - Pending tasks
  - Completed tasks
  - Overdue tasks
- Persistent SQLite storage
- Automatic API documentation
- Custom Streamlit styling

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| FastAPI | Backend REST API |
| Streamlit | Browser-based user interface |
| SQLite | Local database |
| Pydantic | Request validation and data models |
| Requests | Communication between Streamlit and FastAPI |
| Uvicorn | Runs the FastAPI application |
| CSS | Customises the Streamlit interface |
| Git | Version control |

## Project Structure

```text
personal-task-tracker/
├── app/
│   ├── __init__.py
│   ├── database.py
│   └── main.py
├── assets/
│   └── style.css
├── .venv/
├── .gitignore
├── requirements.txt
├── streamlit_app.py
├── tasks.db
└── README.md
```

## What Each File Does

### `app/__init__.py`

Marks the `app` directory as a Python package.

This allows Python to import modules using paths such as:

```python
from app.database import get_connection
```

The file can remain empty.

### `app/database.py`

Manages the SQLite database.

Its responsibilities include:

- Defining the location of `tasks.db`
- Opening SQLite database connections
- Returning database rows in dictionary-like format
- Creating the `tasks` table when the application starts

The database connection uses:

```python
sqlite3.Row
```

This lets the application access database columns by name instead of only by position.

The `tasks` table contains:

| Column | Type | Description |
|---|---|---|
| `id` | Integer | Unique task identifier |
| `title` | Text | Required task title |
| `description` | Text | Optional task details |
| `due_date` | Text | Optional due date in ISO format |
| `priority` | Text | Low, Medium, or High |
| `status` | Text | To Do, In Progress, or Completed |
| `created_at` | Text | Date and time the task was created |
| `updated_at` | Text | Date and time the task was last updated |

### `app/main.py`

Contains the FastAPI backend.

Its responsibilities include:

- Creating the FastAPI application
- Initialising the database
- Defining request and response models
- Validating incoming task data
- Providing API endpoints
- Reading tasks from SQLite
- Writing task changes to SQLite
- Returning appropriate HTTP errors

The Pydantic models ensure that:

- A title is required
- Empty titles are rejected
- Titles and descriptions have length limits
- Only supported priorities are accepted
- Only supported statuses are accepted
- Due dates use a valid date format

### `streamlit_app.py`

Contains the Streamlit frontend.

It creates the website users interact with and communicates with FastAPI using HTTP requests.

Its responsibilities include:

- Displaying the task-creation form
- Sending new tasks to FastAPI
- Retrieving existing tasks
- Displaying task details
- Editing tasks
- Completing and reopening tasks
- Deleting tasks
- Calculating dashboard statistics
- Displaying API connection errors
- Loading the custom CSS file

Streamlit does not directly modify the SQLite database. It sends requests to FastAPI, and FastAPI performs the database operations.

The communication flow is:

```text
User → Streamlit → FastAPI → SQLite
```

The result then travels back:

```text
SQLite → FastAPI → Streamlit → User
```

### `assets/style.css`

Contains the custom visual styling for the Streamlit interface.

It can control:

- Background colours
- Fonts and headings
- Sidebar appearance
- Dashboard metric cards
- Task cards
- Buttons
- Input fields
- Borders
- Spacing
- Shadows
- Hover effects

Changing this file should not affect the backend logic or task data.

### `tasks.db`

The SQLite database file.

It is created automatically when FastAPI starts for the first time.

It contains all saved tasks. Tasks remain available after the application is stopped and restarted.

Do not manually edit this file. Use the application or a trusted SQLite database viewer.

Deleting `tasks.db` permanently deletes all locally stored tasks. FastAPI will create a new empty database the next time it starts.

### `requirements.txt`

Lists the Python packages required by the project.

Example:

```text
fastapi
uvicorn
streamlit
requests
pydantic
```

For reproducible installations, package versions can be pinned:

```text
fastapi==installed-version
uvicorn==installed-version
streamlit==installed-version
requests==installed-version
pydantic==installed-version
```

To see installed versions, run:

```bash
python3 -m pip freeze
```

### `.venv/`

Contains the project's virtual Python environment.

It keeps this project's packages separate from other Python projects and from the system Python installation.

Do not commit `.venv` to GitHub.

### `.gitignore`

Tells Git which files should not be committed.

Recommended content:

```gitignore
.venv/
__pycache__/
*.pyc
.DS_Store
tasks.db
.env
```

The database is ignored because it may contain personal task data.

### `README.md`

Provides project documentation, installation instructions, usage guidance, and technical information.

## Prerequisites

Before running the project, ensure you have:

- Python 3.9 or newer
- `pip`
- A terminal
- A web browser
- VS Code or another code editor

Check your Python version:

```bash
python3 --version
```

## Installation

### 1. Open the project directory

```bash
cd ~/Documents/Projects/personal-task-tracker
```

Confirm the files are present:

```bash
ls
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

This only needs to be done once.

### 3. Activate the virtual environment

On macOS or Linux:

```bash
source .venv/bin/activate
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

After activation, the terminal normally shows:

```text
(.venv)
```

### 4. Upgrade pip

```bash
python3 -m pip install --upgrade pip
```

### 5. Install the dependencies

```bash
python3 -m pip install -r requirements.txt
```

## Running the Application

FastAPI and Streamlit are separate applications. They must run simultaneously in two terminals.

### Terminal 1: Start FastAPI

Open a terminal in the project folder:

```bash
cd ~/Documents/Projects/personal-task-tracker
```

Activate the environment:

```bash
source .venv/bin/activate
```

Start FastAPI:

```bash
python3 -m uvicorn app.main:app --reload
```

FastAPI should run at:

```text
http://127.0.0.1:8000
```

Keep this terminal open.

### Terminal 2: Start Streamlit

Open another terminal:

```bash
cd ~/Documents/Projects/personal-task-tracker
```

Activate the same environment:

```bash
source .venv/bin/activate
```

Start Streamlit:

```bash
python3 -m streamlit run streamlit_app.py
```

The website should open automatically at:

```text
http://localhost:8501
```

If it does not open automatically, copy the URL from the terminal and open it manually.

## How to Use the Application

### Create a task

1. Open the Streamlit website.
2. Find the **Add a task** form in the sidebar.
3. Enter a task title.
4. Enter an optional description.
5. Select a priority.
6. Select a status.
7. Enable the due-date option if needed.
8. Choose a due date.
9. Click **Add task**.

The task is sent to FastAPI and stored in SQLite.

### View tasks

All saved tasks appear in the main section.

Each task displays:

- Title
- Description
- Priority
- Status
- Due date

Click a task's expandable section to see its complete information and available actions.

### Edit a task

1. Expand the required task.
2. Open the editing form.
3. Change the required fields.
4. Click **Save changes**.

The task's `updated_at` value is automatically updated.

### Complete a task

1. Expand the task.
2. Click **Complete**.

Its status changes to `Completed`.

### Reopen a task

1. Expand a completed task.
2. Click **Reopen**.

Its status changes back to `To Do`.

### Delete a task

1. Expand the task.
2. Click **Delete**.

The task is permanently removed from SQLite.

Deletion currently has no undo capability.

### Read the dashboard

The dashboard displays:

- **Total:** Number of all tasks
- **Pending:** Tasks not marked as completed
- **Completed:** Completed tasks
- **Overdue:** Incomplete tasks whose due date has passed

## API Endpoints

FastAPI provides the following endpoints:

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Checks whether the API is running |
| `GET` | `/tasks` | Returns all tasks |
| `GET` | `/tasks/{task_id}` | Returns one task |
| `POST` | `/tasks` | Creates a new task |
| `PUT` | `/tasks/{task_id}` | Updates a complete task |
| `PATCH` | `/tasks/{task_id}/complete` | Marks a task as completed |
| `PATCH` | `/tasks/{task_id}/reopen` | Reopens a completed task |
| `DELETE` | `/tasks/{task_id}` | Deletes a task |

## API Documentation

FastAPI automatically generates interactive documentation.

After starting FastAPI, open:

```text
http://127.0.0.1:8000/docs
```

The Swagger interface allows you to inspect and test every endpoint.

Alternative ReDoc documentation is available at:

```text
http://127.0.0.1:8000/redoc
```

## Example API Request

Create a task:

```bash
curl -X POST "http://127.0.0.1:8000/tasks" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Finish README",
    "description": "Document the task manager project",
    "due_date": "2026-09-01",
    "priority": "High",
    "status": "In Progress"
  }'
```

Retrieve all tasks:

```bash
curl "http://127.0.0.1:8000/tasks"
```

## Stopping the Application

In each running terminal, press:

```text
Control + C
```

After stopping both servers, deactivate the virtual environment:

```bash
deactivate
```

## Development Workflow

Before making significant changes, save the working version in Git:

```bash
git add .
git commit -m "Complete working Phase 1 task manager"
```

Create a separate branch for UI work:

```bash
git switch -c improve-ui
```

After testing the changes:

```bash
git add .
git commit -m "Improve Streamlit UI styling"
```

This protects the working version and makes it easier to undo mistakes.

## Troubleshooting

### Uvicorn is not installed

Error:

```text
No module named uvicorn
```

Solution:

```bash
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

### Streamlit is not installed

Error:

```text
No module named streamlit
```

Solution:

```bash
source .venv/bin/activate
python3 -m pip install streamlit
```

### FastAPI cannot find `app`

Error:

```text
Attribute "app" not found in module "app.main"
```

Confirm `app/main.py` contains:

```python
app = FastAPI(...)
```

Run Uvicorn from the main project folder:

```bash
python3 -m uvicorn app.main:app --reload
```

### Unsupported `date | None` syntax

On Python 3.9 or older, use:

```python
from typing import Optional

due_date: Optional[date] = None
```

instead of:

```python
due_date: date | None = None
```

### Streamlit page is blank

Confirm `streamlit_app.py` has been saved.

In VS Code, press:

```text
Control + S
```

On macOS, the standard shortcut is usually:

```text
Command + S
```

Enable automatic saving through:

```text
File → Auto Save
```

### Streamlit cannot connect to FastAPI

Make sure FastAPI is running in the first terminal at:

```text
http://127.0.0.1:8000
```

Test it by opening:

```text
http://127.0.0.1:8000/docs
```

Also confirm `streamlit_app.py` contains:

```python
API_URL = "http://127.0.0.1:8000"
```

### Tasks disappear

Tasks should remain in `tasks.db`.

If they disappear, check whether:

- `tasks.db` was deleted
- The application was started from another project copy
- The database path was changed
- A different database file was created elsewhere

### CSS changes are not visible

Ensure the CSS file is saved and the path is correct:

```python
load_css("assets/style.css")
```

The expected location is:

```text
personal-task-tracker/assets/style.css
```

Refresh the browser after saving.

## Data and Security Notes

This project is designed for local development.

Current limitations:

- No user login
- No password protection
- No user-specific task separation
- No database encryption
- No cloud backup
- No role-based permissions
- No delete confirmation
- No production deployment configuration

Do not expose the application publicly without adding authentication, security configuration, production hosting, and proper secret management.

Never store database passwords or API secrets directly in source code. If external services are added later, store secrets in a local `.env` file and exclude it from Git.

SQLite does not require a username or password for this local project. Access is controlled through operating-system file permissions.

## Current Project Scope

This version covers Phase 1:

- Task creation
- Task viewing
- Task editing
- Task deletion
- Task completion
- Task reopening
- Priority
- Status
- Description
- Due date
- SQLite persistence
- Dashboard statistics
- Streamlit user interface
- FastAPI backend

## Possible Future Improvements

- Search tasks
- Filter by status
- Filter by priority
- Sort by due date
- Task categories
- Tags
- Subtasks
- Recurring tasks
- Reminder notifications
- Delete confirmation
- Archive instead of immediate deletion
- Calendar view
- Dark mode
- User accounts
- Password authentication
- Automated tests
- Docker support
- Cloud deployment
- Database migrations
- PostgreSQL support

## Important Design Decision

The project separates the interface, backend, and storage responsibilities:

- Streamlit handles presentation and user interaction.
- FastAPI handles business logic, validation, and API operations.
- SQLite handles persistent data storage.
- CSS handles presentation styling.

This separation makes the project easier to understand, test, maintain, and extend.

## Author

**Shreyshi Upadhyay**

Built as a practical Python project to develop experience with REST APIs, frontend integration, SQLite databases, validation, and application structure.