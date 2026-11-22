from django.shortcuts import render

def employee_list(request):

    employees = [
        {
            'name': 'Arun',
            'job_title': 'Software Developer',
            'salary': 45000,
            'employment_type': 'Full-Time'
        },
        {
            'name': 'Rahul',
            'job_title': 'UI Designer',
            'salary': 30000,
            'employment_type': 'Part-Time'
        },
        {
            'name': 'Anjali',
            'job_title': 'Data Analyst',
            'salary': 50000,
            'employment_type': 'Full-Time'
        }
    ]

    return render(request, 'employees/index.html', {'employees': employees})