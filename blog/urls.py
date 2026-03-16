from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('create/', views.create_post, name='create_post'),
    path('delete/<int:pk>/', views.delete_post, name='delete_post'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('edit/<int:pk>/', views.edit_post, name='edit_post'),
    path('post/<int:pk>/', views.post_detail, name='post_detail'),
    path('notes/', views.notes_list, name='notes_list'),
    path('notes/create/', views.create_note, name='create_note'),
    path('notes/delete/<int:pk>/', views.delete_note, name='delete_note'),
    path('notes/edit/<int:pk>/', views.edit_note, name='edit_note'),
]