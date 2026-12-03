# Ex03 Time Table
## Date:

## AIM
To write a html webpage page to display your slot timetable.

## ALGORITHM
### STEP 1
Create a Django-admin Interface.

### STEP 2
Create a static folder and inert HTML code.

### STEP 3
Create a simple table using ```<table>``` tag in html.

### STEP 4
Add header row using ```<th>``` tag.

### STEP 5
Add your timetable using ```<td>``` tag.

### STEP 6
Execute the program using runserver command.

## PROGRAM


## OUTPUT


## RESULT
The program for creating slot timetable using basic HTML tags is executed successfully.

## Run locally

This project uses Django 5.2 or later. In PowerShell, from this folder:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py runserver
```

If `python` does not start because Windows is using the Store alias, create
the environment with your installed Python executable instead. In the current
workspace, that command is:

```powershell
& "C:\Users\acer\AppData\Local\Python\bin\python.exe" -m venv .venv
```

Open <http://127.0.0.1:8000/> to view the timetable. The page uses example
subjects and times because the assignment files did not include an official
schedule. Update `SCHEDULE` and `PERIODS` in `timetable/views.py` with the
official slots when available. The timetable is display-only and does not
need database migrations.
