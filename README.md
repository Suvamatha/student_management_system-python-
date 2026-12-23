# Student Management System

A student management app built with Python and OOP. It runs in two ways: as a terminal menu, and as a web page backed by a small Flask API. Student data is saved to a JSON file.

![Screenshot](screenshot.png)

## Features

**Terminal app (`main.py`)**
- Register, display, search, update the email of, and delete students
- Enroll students in multiple courses
- Add grades, then calculate the average and the letter grade
- Prevent duplicate student IDs
- Handle invalid number input without crashing

**Web app (`api.py`)**
- See all students in a table
- Add a student, with an error message if the ID already exists
- Delete a student, with a confirmation step
- Data is stored in `students.json` and survives restarts

## Built With

- Python 3 (OOP, JSON, exception handling, `unittest`)
- Flask (REST API)
- HTML, CSS and JavaScript (no frameworks)

## Project Structure

```
student_management_system/
    models.py          User (abstract), Student and Teacher classes
    service.py         StudentService: add, search, update, delete, save, load
    main.py            Terminal menu
    api.py             Flask API and web server
    templates/
        index.html     Web page
    test_models.py     Unit tests
    requirements.txt   Python packages needed
```

The code is split into three layers: the models describe one student or teacher, the service manages the whole collection, and `main.py` or `api.py` talks to the user. Both interfaces use the same models and service.

## How to Run

1. Make sure Python 3 is installed.
2. Clone the project and open a terminal in its folder:

```
git clone https://github.com/YOUR_USERNAME/student-management-system.git
cd student-management-system
```

3. Install the requirements:

```
pip install -r requirements.txt
```

4. Start the web app:

```
python api.py
```

5. Open `http://127.0.0.1:5000/` in your browser.

To use the terminal version instead:

```
python main.py
```

## API Endpoints

| Method | Address | What it does |
|---|---|---|
| GET | `/students` | List all students |
| GET | `/students/<id>` | Get one student (404 if not found) |
| POST | `/students` | Add a student (409 if the ID already exists) |
| DELETE | `/students/<id>` | Delete a student (404 if not found) |

Example request body for adding a student:

```json
{
    "student_id": 1,
    "name": "Suvam",
    "email": "suvam@gmail.com",
    "courses": ["Python"]
}
```

## Run the Tests

```
python test_models.py
```

## What I Learned

Replace this section with 3-4 points in your own words. For example: what abstract classes and `@property` are for, how a service class differs from a model, how a frontend talks to an API, and what you found hardest.

## Known Limitations

- Data is stored in a JSON file, so this is meant for one user running it locally, not for a live deployment.
- The web page can add and delete students. Updating emails, enrolling in courses and adding grades are only available in the terminal app for now.

## Future Improvements

- Update emails, enroll in courses and add grades from the web page
- Replace the JSON file with a database
- Add search and filtering to the web page
- Deploy the app online