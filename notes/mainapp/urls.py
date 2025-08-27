from . import views
from django.urls import path


urlpatterns = [
    path('reg', views.registration_page, name='register'),
    path('reg/', views.registration_page, name='register'),
    path('login', views.login_page, name='login'),
    path('login/', views.login_page, name='login'),
    path('logout', views.logout_function, name='logout'),
    path('logout/', views.logout_function, name='logout'),
    path('notes', views.notes_page, name='notes'),
    path('notes/', views.notes_page, name='notes'),
    path('add_note', views.addnotes_page, name='add_note'),
    path('add_note', views.addnotes_page, name='add_note'),
]