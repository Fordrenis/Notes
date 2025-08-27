from django.shortcuts import render


def registration_page(request):
    render(request, 'registration.html')


def login_page(request):
    render(request, 'login.html')


def logout_function(request):
    pass


def notes_page(request):
    render(request, 'notes.html')


def addnotes_page(request):
    render(request, 'addnote.html')