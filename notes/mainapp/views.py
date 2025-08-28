from django.shortcuts import render


def registration_page(request):
    return render(request, 'registration.html')


def login_page(request):
    return render(request, 'login.html')


def logout_function(request):
    pass


def notes_page(request):
    return render(request, 'notes.html')


def addnotes_page(request):
    return render(request, 'addnote.html')