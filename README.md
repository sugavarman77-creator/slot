# Ex03 Time Table
## Date:3/12/2026
## REG NO:26015785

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

```html
{% load static %}
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Slot Time Table</title>
    <link rel="stylesheet" href="{% static 'timetable/styles.css' %}">
</head>
<body>
    <main class="page">
        <header class="site-header">
            <img class="college-logo" src="{% static 'timetable/logo.png' %}" alt="Saveetha Autonomous Engineering College">
            <h2>SLOT TIME TABLE - SUGAVARMAN K P (26015785)</h2>
        </header>
        <div class="table-wrap">
            <table class="timetable">
                <tr>
                    <th>Day/Time</th><th>Monday</th><th>Tuesday</th>
                    <th>Wednesday</th><th>Thursday</th><th>Friday</th>
                </tr>
                {% for row in rows %}
                <tr>
                    <th class="slot">{{ row.time }}</th>
                    {% if row.lunch %}
                    <td colspan="5">L U N C H</td>
                    {% else %}
                        {% for cell in row.cells %}
                        <td class="{{ cell.kind }}" colspan="{{ cell.span }}">{{ cell.label }}</td>
                        {% endfor %}
                    {% endif %}
                </tr>
                {% endfor %}
            </table>
        </div>
        <div class="table-wrap subjects-wrap">
            <table class="subjects">
                <tr><th>S. No.</th><th>Subject Code</th><th>Subject Name</th></tr>
                {% for subject in subjects %}
                <tr>
                    <td>{{ forloop.counter }}.</td>
                    <td>{{ subject.code }}</td>
                    <td class="subject-name">{{ subject.name }}</td>
                </tr>
                {% endfor %}
            </table>
        </div>
    </main>
</body>
</html>
```

## OUTPUT

![Sugavarman Timetable](images/timetable.svg)
## RESULT
The program for creating slot timetable using basic HTML tags is executed successfully.


~~~
