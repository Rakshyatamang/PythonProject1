import django.views.generic.detail
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.views.generic import ListView, CreateView

from notes.models import Notes

def index(request):
    return render(request, 'notes/index.html')

class NotesListView(ListView):
    model = Notes
    template_name = 'notes/notes_list.html'
    context_object_name = 'notes'
    login_url = '/view'

    def get_queryset(self):
        return Notes.objects.all()

class NotesCreateView(LoginRequiredMixin, CreateView):
    model = Notes
    fields =['title','content']
    template_name = 'notes/notes_view.html'
    login_url = '/view'

