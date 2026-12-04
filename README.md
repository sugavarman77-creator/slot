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
```
timetable.html

{% load static %}
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="A weekly slot timetable. View classes by weekday and period.">
  <title>My Slot Timetable</title>
  <link rel="stylesheet" href="{% static 'css/style.css' %}">
</head>
<body>
  <div class="page-shell">
    <header class="topbar">
      <a class="brand" href="/" aria-label="Slot timetable home">
        <img src="{% static 'images/logo.png' %}" alt="College logo">
        <span>My Timetable</span>
      </a>
      <span class="term-tag">WEEKLY SLOTS</span>
    </header>

    <main>
      <section class="intro" aria-labelledby="page-title">
        <div>
          <p class="eyebrow">Plan your week</p>
          <h1 id="page-title">Slot Timetable</h1>
          <p class="subtitle">Your classes, arranged by day and period.</p>
        </div>
        <button class="print-button" type="button" onclick="window.print()">Print timetable</button>
      </section>

      <aside class="sample-note" role="note">
        <strong>Example schedule</strong>
        <span>Replace these sample subjects and times with your official timetable.</span>
      </aside>

      <section class="timetable-card" aria-label="Weekly class timetable">
        <div class="table-scroll" tabindex="0" aria-label="Scrollable timetable">
          <table>
            <caption class="sr-only">Example weekly timetable from Monday to Friday</caption>
            <thead>
              <tr>
                <th class="period-heading" scope="col">Period</th>
                {% for day in days %}<th scope="col">{{ day }}</th>{% endfor %}
              </tr>
            </thead>
            <tbody>
              {% for row in rows %}
              <tr>
                <th class="period-cell" scope="row">
                  <span class="period-number">Period {{ row.number }}</span>
                  <span class="period-time">{{ row.time }}</span>
                </th>
                {% for subject in row.classes %}
                <td><span class="subject-pill {{ subject.kind }}">{{ subject.name }}</span></td>
                {% endfor %}
              </tr>
              {% endfor %}
            </tbody>
          </table>
        </div>
        <footer class="card-footer">
          <span><i class="legend-dot lecture-dot"></i> Class</span>
          <span><i class="legend-dot practical-dot"></i> Lab or project</span>
          <span><i class="legend-dot activity-dot"></i> Activity</span>
        </footer>
      </section>
    </main>

    <footer class="site-footer">
      <span>Built with Django, HTML and CSS</span>
      <span>Monday – Friday · 6 periods</span>
    </footer>
  </div>
</body>
</html>

```

## OUTPUT

![alt text](<Screenshot (8).png>)
## RESULT
The program for creating slot timetable using basic HTML tags is executed successfully.


~~~
