from django.shortcuts import render, HttpResponse, HttpResponseRedirect
from django.contrib.auth import authenticate, login, logout
from . import models


def registration_page(request):
    if request.method == 'POST':
        data = request.POST
        username = data.get('username')
        email = data.get("email")
        first_name = data.get("first_name")
        second_name = data.get("last_name")
        password1, password2 = data.get("password1"), data.get("password2")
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
            return HttpResponseRedirect('login')
    return render(request, 'registration.html')


def login_page(request):
    if request.method == 'POST':
        data = request.POST
        try:
            user = authenticate(request, username=data['username'], password=data['password'])
            if user is None:
                return HttpResponse("<h3>Пользователь с таким логином и паролем не найден</h3>")
            login(request, user)
            return HttpResponseRedirect('notes')
        except KeyError:
            return HttpResponse("<h3>Заполните все поля</h3>")
    return render(request, 'login.html')


def logout_function(request):
    logout(request)
    return HttpResponseRedirect("notes")


def notes_page(request):
    if request.user.is_authenticated:
        sp_notes = models.Note.objects.filter(User_id=request.user).values()
        sp_notes = [x['Text'] for x in sp_notes]
        return render(request, 'notes.html', {'sp_notes': sp_notes})
    else:
        return HttpResponseRedirect('reg')


def addnotes_page(request):
    if request.method == 'GET':
        if request.user.is_authenticated:
            return render(request, 'addnote.html')
        else:
            return HttpResponseRedirect('reg')
    elif request.method == 'POST':
        data = request.POST
        text = data.get('note-text')
        request.user.create_note(text)
        return HttpResponseRedirect('notes')