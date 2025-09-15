from django.urls import path
from . import views

# app_name = 'notes_app'

urlpatterns = [
    path('',views.home_page, name='homepage'),
    path('add/', views.add_note, name='add_note'),
    path('edit/<int:pk>/', views.edit_notes, name='edit_note'),
    path('delete/<int:pk>/', views.notes_delete,name='notes_delete'),
]