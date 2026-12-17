# TaskMaster

A modern, feature-rich task management application built with Django. TaskMaster helps you stay organized by providing an intuitive interface for managing your daily tasks with advanced features like due dates, priority levels, filtering, sorting, and search capabilities.

## Author

Developed by [Your Name] - A passionate developer focused on creating intuitive and efficient web applications.

- GitHub: [Your GitHub Profile]
- LinkedIn: [Your LinkedIn Profile]
- Email: [Your Email]

## Features

### Core Functionality
- **Task Management**: Create, edit, and delete tasks with ease
- **Task Completion**: Toggle task completion status with a single click
- **Task Notes**: Add optional notes to tasks for additional context

### Advanced Features
- **Due Dates**: Set deadlines for tasks with a user-friendly date picker
- **Overdue Highlighting**: Tasks past their due date are highlighted in red for easy identification
- **Priority Levels**: Assign priority to tasks (Low/Medium/High) with color-coded tags:
  - 🔴 High - Red tag
  - 🟡 Medium - Yellow tag
  - 🟢 Low - Green tag

### Filtering & Sorting
- **Filter by Status**: View All tasks, Active tasks only, or Completed tasks only
- **Sort Options**: 
  - Sort by creation date (newest first)
  - Sort by priority (High → Medium → Low)
  - Sort by due date

### Search
- **Real-time Search**: Find tasks instantly by typing in the search bar
- **Case-insensitive**: Search works regardless of letter case

### Progress Tracking
- **Visual Progress Bar**: Shows completion progress with a visual indicator
- **Task Counter**: Displays "X of Y done" to track your productivity

### User Interface
- **Modern Dark Theme**: Beautiful dark mode interface for reduced eye strain
- **Responsive Design**: Works seamlessly on desktop and mobile devices
- **Clean Layout**: Intuitive and clutter-free user experience
- **Color-coded Elements**: Visual cues for priority, overdue status, and completion

## Technologies Used

- **Backend**: Django 4.2.7
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Database**: SQLite (default Django database)
- **Python**: 3.x

## Installation

### Prerequisites
- Python 3.x installed
- pip (Python package manager)

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd storefront
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run migrations**
   ```bash
   python manage.py makemigrations TaskMaster
   python manage.py migrate
   ```

4. **Create a superuser (optional)**
   ```bash
   python manage.py createsuperuser
   ```

5. **Run the development server**
   ```bash
   python manage.py runserver
   ```

6. **Access the application**
   Open your browser and navigate to: `http://127.0.0.1:8000/todo/`

## Usage

### Adding a Task
1. Enter a task title in the "What needs doing?" field
2. Optionally add a note for additional context
3. Set a due date (optional) using the date picker
4. Select a priority level (default: Medium)
5. Click "Add task" to create the task

### Managing Tasks
- **Complete a Task**: Click the circle button next to a task to toggle completion
- **Edit a Task**: Click "Edit" to modify task details
- **Delete a Task**: Click "Delete" and confirm to remove a task

### Filtering Tasks
- Click "All" to view all tasks
- Click "Active" to view only incomplete tasks
- Click "Completed" to view only completed tasks

### Sorting Tasks
- Use the dropdown to sort by:
  - Created (default)
  - Priority
  - Due Date

### Searching Tasks
- Type in the search box to find tasks by title
- Click the search button (🔍) or press Enter to search
- Search is case-insensitive

## Project Structure

```
TaskMaster/
├── __init__.py
├── admin.py                 # Django admin configuration
├── apps.py                   # App configuration
├── forms.py                  # Form definitions for task creation/editing
├── migrations/               # Database migrations
│   ├── 0001_initial.py
│   ├── 0002_task_due_date_task_priority_alter_task_id.py
│   └── 0003_alter_task_due_date.py
├── models.py                 # Task model definition
├── templates/                # HTML templates
│   └── TaskMaster/
│       ├── to.html           # Main task list template
│       ├── to2.html          # Task edit template
│       └── task_confirm_delete.html  # Delete confirmation template
├── tests.py                  # Unit tests
├── urls.py                   # URL routing configuration
└── views.py                  # View functions for handling requests
```

## Database Schema

### Task Model
- `title` (CharField): Task title (max 200 characters)
- `note` (TextField): Optional task notes
- `completed` (BooleanField): Task completion status (default: False)
- `due_date` (DateField): Optional due date for the task
- `priority` (CharField): Priority level (Low/Medium/High, default: Medium)
- `created_at` (DateTimeField): Timestamp when task was created
- `updated_at` (DateTimeField): Timestamp when task was last updated

## API Endpoints

- `GET /todo/` - View task list with optional filtering, sorting, and search
- `POST /todo/` - Create a new task
- `GET /todo/edit/<id>/` - View task edit form
- `POST /todo/edit/<id>/` - Update an existing task
- `POST /todo/delete/<id>/` - Delete a task
- `POST /todo/toggle/<id>/` - Toggle task completion status

## Customization

### Changing the Color Theme
Edit the CSS variables in `templates/TaskMaster/to.html`:
```css
:root {
    --bg:#0f172a;           /* Background color */
    --surface:#1e293b;       /* Card/surface color */
    --text:#f1f5f9;          /* Text color */
    --accent:#14b8a6;        /* Primary accent color */
    --danger:#f87171;        /* Error/danger color */
    --warning:#fbbf24;       /* Warning color */
    --success:#34d399;       /* Success color */
}
```

### Modifying Priority Levels
Update the `PRIORITY_CHOICES` in `models.py`:
```python
PRIORITY_CHOICES = [
    ('low', 'Low'),
    ('medium', 'Medium'),
    ('high', 'High'),
    # Add more choices here
]
```

## Development

### Running Tests
```bash
python manage.py test TaskMaster
```

### Creating New Migrations
```bash
python manage.py makemigrations TaskMaster
python manage.py migrate
```

### Django Admin
Access the admin panel at `http://127.0.0.1:8000/admin/` to manage tasks through the Django admin interface.

## Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Built with Django - The web framework for perfectionists with deadlines
- Inspired by modern task management applications
- Dark theme design for better user experience

## Support

For issues, questions, or suggestions, please open an issue on the GitHub repository.

## Roadmap

Future enhancements planned:
- [ ] User authentication and multiple user support
- [ ] Task categories and tags
- [ ] Subtasks and task dependencies
- [ ] Email notifications for due dates
- [ ] Calendar view for tasks
- [ ] Mobile app version
- [ ] Export tasks to CSV/PDF
- [ ] Task templates for recurring tasks
