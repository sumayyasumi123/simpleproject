from django.shortcuts import render

def visitorform(request):
    return render(request, 'form.html')

def result(request):
    username = request.GET.get('username', '')
    return render(request, 'result.html', {
        'username': username,
        'data': request.GET
    })