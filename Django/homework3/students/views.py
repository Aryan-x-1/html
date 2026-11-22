from django.shortcuts import render

def student_list(request):

    students = [
        {
            'name': 'Arun',
            'grade': 'A',
            'passed': True
        },
        {
            'name': 'Rahul',
            'grade': 'C',
            'passed': False
        },
        {
            'name': 'Anjali',
            'grade': 'B',
            'passed': True
        }
    ]

    return render(request, 'students/index.html', {'students': students})