from django.contrib.auth import authenticate, login
from django.shortcuts import render
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from .models import Notes
from django.shortcuts import get_object_or_404, redirect

def notes_delete(request, pk):
    note = get_object_or_404(Notes, pk=pk)
    note.delete()
    return redirect('index')


# Home / Dashboard view
def index(request):
    latest_notes = Notes.objects.order_by('-date_added')[:5]  # latest 5 notes
    return render(request, 'index.html', {'notes': latest_notes})

# List all notes
class NotesListView(ListView):
    model = Notes
    template_name = 'notes_list.html'
    context_object_name = 'notes'

# Create new note
class NotesCreateView(CreateView):
    model = Notes
    fields = ['title', 'content', 'description']
    template_name = 'create_notes.html'
    success_url = reverse_lazy('notes_list')

# Update note
class NotesUpdateView(UpdateView):
    model = Notes
    fields = ['title', 'content', 'description']
    template_name = 'create_notes.html'
    success_url = reverse_lazy('notes_list')

# Delete note
class NotesDeleteView(DeleteView):
    model = Notes
    template_name = 'notes_delete.html'
    success_url = reverse_lazy('notes_delete')

# View single note
class NotesDetailView(DetailView):
    model = Notes
    template_name = 'notes_detail.html'

#


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        role = request.POST.get('role')

        try:
            user = authenticate(request, username=username, password=password)

            if user is None:
                raise ValueError("Invalid username or password")

            # Example role check (basic)
            if role == 'admin' and not user.is_superuser:
                raise PermissionError("You are not authorized as Admin")

            login(request, user)
            return redirect('notes-list')

        except ValueError as e:
            return render(request, 'login.html', {'error': str(e)})

        except PermissionError as e:
            return render(request, 'login.html', {'error': str(e)})

        except Exception:
            return render(request, 'login.html', {'error': 'Something went wrong. Try again.'})

    return render(request, 'login.html')
