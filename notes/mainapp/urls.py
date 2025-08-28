from . import views
from django.urls import path


urlpatterns = [
    path('reg', views.registration_page),
    path('reg/', views.registration_page),
    path('login', views.login_page),
    path('login/', views.login_page),
    path('logout', views.logout_function),
    path('logout/', views.logout_function),
    path('notes', views.notes_page),
    path('notes/', views.notes_page),
    path('add_note', views.addnotes_page),
    path('add_note', views.addnotes_page),
]