# AssignmentHub

## 1. Project Overview

AssignmentHub is a Student Assignment Management System developed using
Django and MySQL. It provides a platform for administrators, lecturers
and students to manage academic activities.

The system allows lecturers to create courses and assignments, students
to enrol in courses and submit assignments, and lecturers to review
submissions and provide grades and feedback.

## 2. Main Features

### Admin

-   Access the admin dashboard.
-   Manage users and system access, where implemented.

### Lecturer

-   Access the lecturer dashboard.
-   Create and manage courses.
-   View enrolled students.
-   Create and manage assignments.
-   View student submissions.
-   Provide grades and feedback.

### Student

-   Register and log in.
-   Access the student dashboard.
-   View available courses.
-   Enrol in courses.
-   View enrolled courses and assignments.
-   Submit assignments.
-   View submission status, grades and feedback.

### General Features

-   User authentication and role-based access.
-   Separate dashboards for each user role.
-   Assignment file uploads.
-   Local media storage for uploaded files.
-   Database management using MySQL.

## 3. Technologies Used

-   Python
-   Django
-   MySQL
-   HTML
-   CSS
-   JavaScript
-   Bootstrap 5
-   Font Awesome
-   Git and GitHub

## 4. Requirements

Before running the project, ensure that the following software is
installed:

-   Python 3.11 or later
-   MySQL Server
-   Git (required only when cloning from GitHub)
-   Visual Studio Code (recommended)
-   MySQL Workbench (optional)

## 5. Running the Project by Downloading from GitHub

Follow these steps to download and run the project.

### Step 1: Clone the Repository

Open the terminal and execute:

``` bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project directory:

``` bash
cd AssignmentHub
```

### Step 2: Create a Virtual Environment

``` bash
python -m venv venv
```

### Step 3: Activate the Virtual Environment

For Windows PowerShell:

``` powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

``` bash
pip install -r requirements.txt
```

### Step 5: Configure the MySQL Database

1.  Start your MySQL Server.
2.  Create the database required by the project.
3.  Update the database name, username and password in the Django
    settings or environment configuration, depending on the project's
    setup.

### Step 6: Apply Database Migrations

``` bash
python manage.py makemigrations
python manage.py migrate
```

### Step 7: Create an Admin User (Optional)

``` bash
python manage.py createsuperuser
```

Follow the instructions in the terminal to create the account.

### Step 8: Run the Development Server

``` bash
python manage.py runserver
```

Open the following address in your browser:

``` text
http://127.0.0.1:8000/
```

## 6. Running the Project Using a Locally Available ZIP File

If the project ZIP file is already available on your computer, follow
these steps.

### Step 1: Extract the ZIP File

Extract the AssignmentHub ZIP file to your preferred location.

### Step 2: Open the Project

Open the extracted AssignmentHub folder in Visual Studio Code.

Make sure the terminal is opened in the main project directory
containing `manage.py`.

### Step 3: Create a Virtual Environment

``` bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

``` powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

``` bash
pip install -r requirements.txt
```

### Step 6: Configure the MySQL Database

Start MySQL Server and configure the database credentials according to
the project's settings.

### Step 7: Apply Database Migrations

``` bash
python manage.py makemigrations
python manage.py migrate
```

### Step 8: Create an Admin User (Optional)

``` bash
python manage.py createsuperuser
```

### Step 9: Start the Project

``` bash
python manage.py runserver
```

Open the application in your browser:

``` text
http://127.0.0.1:8000/
```

## 7. Important Notes

-   Ensure that MySQL Server is running before starting the application.
-   Check that the database credentials match the project configuration.
-   Install all dependencies from `requirements.txt`.
-   Apply database migrations before running the application.
-   Uploaded assignment files are stored locally.
-   Keep the virtual environment activated while running the project.
-   Do not share database passwords or other sensitive configuration
    details.

## 8. Conclusion

AssignmentHub provides a centralised platform for managing student
assignments and academic activities. It simplifies course management,
assignment submission, grading and communication between lecturers and
students.
