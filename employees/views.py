from django.http import HttpResponse, JsonResponse


def home(request):
    return HttpResponse('Welcome to Employee Management System')


def about(request):
    return HttpResponse('This application is developed using Django')


def contact(request):
    return HttpResponse('Contact Tech Amplifiers')


def employee_details(request):
    employee = {
        'id': 101,
        'name': 'Rahul',
        'department': 'IT',
        'salary': 50000,
    }
    return JsonResponse(employee)
