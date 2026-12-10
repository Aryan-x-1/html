from django.shortcuts import render

def welcome(request):
    if request.GET:
        username = request.GET.get('username')
        return render(request, 'result.html', {
            'username': username,
            'formData': request.GET
        })
    return render(request, 'index.html')