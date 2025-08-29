from django.shortcuts import render, HttpResponse, HttpResponseRedirect
from django.contrib.auth import authenticate, login
from . import models


def registration_page(request):
    if request.method == 'POST':
        data = request.POST
        username = data.get('username')
        email = data.get("email")
        first_name = data.get("first_name")
        second_name = data.get("second_name")
        password1, password2 = data.get("password"), data.get("password2")
        if username is None:
            return HttpResponse("<h3>Введите имя пользователя</h3>")
        elif email is None:
            return HttpResponse("<h3>Введите почту</h3>")
        elif first_name is None or second_name is None:
            return HttpResponse("<h3>Введите полное имя</h3>")
        elif password1 is None or password2 is None:
            return HttpResponse("<h3>Введите пароль</h3>")
        elif password1 != password2:
            return HttpResponse("<h3>Пароли должны совпадать</h3>")
        else:
            new_user = models.User()
            new_user.create_user(username=username, first_name=first_name, second_name=second_name, email=email, password=password1)
            return HttpResponseRedirect('notes/')
    return render(request, 'registration.html')


def login_page(request):
    return render(request, 'login.html')


def logout_function(request):
    pass


def notes_page(request):
    return render(request, 'notes.html')


def addnotes_page(request):
    return render(request, 'addnote.html')