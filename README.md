# Ex08 CAMU Schedule using Bootstrap
## Date:26 Nov 2026

## AIM:
To design a responsive and visually appealing CAMU Schedule using Bootstrap.

## DESIGN STEPS:

### Step 1:
Clone the repository from GitHub.

### Step 2:
Create Django Admin project.

### Step 3:
Create a New App under the Django Admin project.

### Step 4:
Add the Bootstrap CDN link inside the ```<head>``` section.

### Step 5:
Insert a table element with Bootstrap table classes.

### Step 6:
Construct the complete table.

### Step 7:
Add a header/footer displaying copyright information.

### Step 8:
Publish the website in the LocalHost.

## PROGRAM :
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>CAMU - Student Schedule</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        body { background: #f3f6fb; font-family: Arial, sans-serif; color: #253247; }
        .navbar { background: #173b70; }
        .brand-mark { font-weight: 700; letter-spacing: .5px; }
        .page-wrap { max-width: 1200px; margin: 32px auto; }
        .page-title { color: #173b70; font-weight: 700; }
        .info-card { border: 0; border-radius: 12px; box-shadow: 0 3px 14px rgba(20,45,80,.07); }
        .info-label { color: #758198; font-size: .82rem; text-transform: uppercase; letter-spacing: .5px; }
        .info-value { color: #243b60; font-weight: 600; }
        .table-card { border: 0; border-radius: 12px; overflow: hidden; box-shadow: 0 3px 14px rgba(20,45,80,.07); }
        .table thead th { background: #eaf0fa; color: #24446f; white-space: nowrap; padding: 15px 12px; }
        .table td { padding: 13px 12px; vertical-align: middle; min-width: 135px; }
        .time-cell { min-width: 145px; color: #53627a; font-weight: 600; white-space: nowrap; }
        .subject { font-weight: 600; color: #263e65; }
        .details { display: block; margin-top: 4px; color: #78859a; font-size: .78rem; }
        .break-row td { background: #fff7e6; color: #94631c; font-weight: 700; text-align: center; letter-spacing: 1px; }
        .day-badge { background: #dce9ff; color: #214d88; }
        @media (max-width: 767px) {
            .page-wrap { margin: 20px 10px; }
            .table td, .table th { padding: 10px 8px; }
        }
    </style>
</head>
<body>
<nav class="navbar navbar-dark">
    <div class="container-fluid px-4">
        <span class="navbar-brand brand-mark">CAMU <span class="fw-light">| Student Portal</span></span>
        <span class="text-white small">Academic Schedule</span>
    </div>
</nav>

<main class="container-fluid page-wrap px-3 px-lg-4">
    <div class="d-flex flex-wrap justify-content-between align-items-center gap-2 mb-4">
        <div>
            <h2 class="page-title mb-1">My Class Timetable</h2>
            <p class="text-secondary mb-0">View your weekly academic schedule</p>
        </div>
        <span class="badge rounded-pill day-badge px-3 py-2">Weekly Schedule</span>
    </div>

    <div class="row g-3 mb-4">
        <div class="col-12 col-md-6 col-lg-3">
            <div class="card info-card h-100"><div class="card-body">
                <div class="info-label">Student</div>
                <div class="info-value">{{ student_name }}</div>
            </div></div>
        </div>
        <div class="col-12 col-md-6 col-lg-3">
            <div class="card info-card h-100"><div class="card-body">
                <div class="info-label">Department</div>
                <div class="info-value">{{ department }}</div>
            </div></div>
        </div>
        <div class="col-12 col-md-6 col-lg-3">
            <div class="card info-card h-100"><div class="card-body">
                <div class="info-label">Semester</div>
                <div class="info-value">{{ semester }}</div>
            </div></div>
        </div>
        <div class="col-12 col-md-6 col-lg-3">
            <div class="card info-card h-100"><div class="card-body">
                <div class="info-label">Academic Year</div>
                <div class="info-value">{{ academic_year }}</div>
            </div></div>
        </div>
    </div>

    <div class="card table-card">
        <div class="card-header bg-white border-0 px-3 px-lg-4 pt-4">
            <h5 class="mb-1 fw-bold">Daily Class Schedule</h5>
            <p class="text-secondary small mb-2">Monday to Friday</p>
        </div>
        <div class="table-responsive">
            <table class="table table-bordered table-hover text-center mb-0">
                <thead>
                    <tr>
                        <th>Time</th>
                        <th>Monday</th>
                        <th>Tuesday</th>
                        <th>Wednesday</th>
                        <th>Thursday</th>
                        <th>Friday</th>
                    </tr>
                </thead>
                <tbody>
                    {% for slot in schedule %}
                        {% if slot.is_break %}
                        <tr class="break-row">
                            <td class="time-cell">{{ slot.time }}</td>
                            <td colspan="5">{{ slot.label }}</td>
                        </tr>
                        {% else %}
                        <tr>
                            <td class="time-cell">{{ slot.time }}</td>
                            {% for day in "monday,tuesday,wednesday,thursday,friday"|make_list %}{% endfor %}
                            <td><span class="subject">{{ slot.monday.0 }}</span><span class="details">{{ slot.monday.1 }} · {{ slot.monday.2 }}</span></td>
                            <td><span class="subject">{{ slot.tuesday.0 }}</span><span class="details">{{ slot.tuesday.1 }} · {{ slot.tuesday.2 }}</span></td>
                            <td><span class="subject">{{ slot.wednesday.0 }}</span><span class="details">{{ slot.wednesday.1 }} · {{ slot.wednesday.2 }}</span></td>
                            <td><span class="subject">{{ slot.thursday.0 }}</span><span class="details">{{ slot.thursday.1 }} · {{ slot.thursday.2 }}</span></td>
                            <td><span class="subject">{{ slot.friday.0 }}</span><span class="details">{{ slot.friday.1 }} · {{ slot.friday.2 }}</span></td>
                        </tr>
                        {% endif %}
                    {% endfor %}
                </tbody>
            </table>
        </div>
        <div class="card-footer bg-white border-0 text-secondary small px-4 py-3">
            Note: This is a sample timetable for the CAMU Schedule webpage assignment.
        </div>
    </div>
</main>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>

## OUTPUT:
<img width="1907" height="897" alt="image" src="https://github.com/user-attachments/assets/e6273b0d-cd3a-4e39-8f02-449d44fb62f2" />




## RESULT:
A responsive and visually appealing CAMU Schedule web page using Bootstrap is designed successfully.
