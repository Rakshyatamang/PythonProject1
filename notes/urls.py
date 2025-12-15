from django.urls import path
from notes import views
from notes.views import login_view

urlpatterns = [
    # Home page showing all notes (can also use NotesListView instead of index)
    path('', views.index, name='index'),

    # List of all notes
    path('notes/', views.NotesListView.as_view(), name='notes_list'),

    # Create a new note
    path('notes/add/', views.NotesCreateView.as_view(), name='notes_create'),

    # Update an existing note
    path('notes/edit/<int:pk>/', views.NotesUpdateView.as_view(), name='notes_update'),

    # Delete a note
    path('notes/delete/<int:pk>/', views.NotesDeleteView.as_view(), name='notes_delete'),

    path('login/', login_view, name='login'),

    path('notes/<int:pk>/', views.NotesDetailView.as_view(), name='notes_detail'),
]
