## Student Management System
 
A simple command-line Student Management System built with Python. It lets you add, search, update, delete, and display student records, with data persisted to a local JSON file so nothing is lost between runs.
 
## Features
 
- **Add Student** — Add one or multiple students in a single session (roll number, name, marks)
- **Search Student** — Look up a student's details by roll number
- **Update Marks** — Update an existing student's marks
- **Delete Student** — Remove a student record
- **Display All Students** — View all stored student records in a readable format
- **Persistent Storage** — All data is saved to `student_data.json`, so records persist across program runs
- **Execution Time Tracking** — Displays how long the session lasted when you exit
## Requirements
 
- Python 3.x (no external libraries required — uses only the standard library: `json`, `time`)
## Getting Started
 
1. Clone the repository:
```bash
   git clone https://github.com/<your-username>/<your-repo>.git
   cd <your-repo>
```
 
2. Run the program:
```bash
   python student_management.py
```
 
On first run, a `student_data.json` file will be created automatically with sample student records.
 
## Usage
 
When you run the program, you'll see a menu:
 
```
-------------------- MENU --------------------
 
1. Add Student
2. Search Student
3. Update Marks
4. Delete Student
5. Display All Students
6. Exit
```
 
Enter the number corresponding to the action you want to perform, and follow the on-screen prompts.
 
### Example: Adding a Student
 
```
Choose your option: 1
Enter Roll No: s106
Enter Student Name: anil
Enter Student Marks: 88
Student added successfully.
Add another student? (yes/no): no
```
 
### Example: Searching a Student
 
```
Choose your option: 2
Enter Roll No: s101
{'name': 'sam', 'marks': 90}
```
 
## Data Storage
 
Student records are stored in `student_data.json` in the following format:
 
```json
{
    "s101": {
        "name": "sam",
        "marks": 90
    },
    "s102": {
        "name": "ram",
        "marks": 80
    }
}
```
 
This file is created automatically if it doesn't already exist, and is updated every time you add, update, or delete a student.
 
## Known Issues / Notes
 
- If `student_data.json` is missing or corrupted, the program currently sets default sample data inside `load_data()` but does not `return` it — this will cause a `TypeError` when `save_data()` is called. Make sure `load_data()` returns the `data` dictionary in this fallback case.
- Roll numbers and inputs are not validated against special characters or empty strings.
- Marks are expected to be integers; entering non-numeric marks will raise a `ValueError`, which is caught at the menu level but will interrupt the current action.
## Future Improvements
 
- Add input validation for names and roll numbers
- Support sorting/filtering students by marks
- Add a grade calculation feature
- Export student data to CSV
- Add unit tests
## License
 
This project is open source and available.
