from django.shortcuts import render,get_object_or_404, redirect
from .forms import NotesForm
from .models import Notes



def home_page(request):
    query = request.GET.get('q')  
    if query:
        notes = Notes.objects.filter(notes_title__icontains=query)
    else:
        notes = Notes.objects.all()
    
    return render(request, 'notes_app/home_page.html', {'notes': notes, 'query': query})




def edit_notes(request,pk):
    notes = get_object_or_404(Notes, pk=pk)
    if request.method == 'POST':
        form = NotesForm(request.POST, instance=notes)
        if form.is_valid ():
            form.save()
            return redirect('notes_app:homepage')
    else: 
        form = NotesForm(instance=notes)
    return render(request, 'notes_app/notes_form.html' , {'form': form})

def notes_delete(request, pk):
    notes = get_object_or_404(Notes, pk=pk)
    if request.method == 'POST':
        notes.delete()
        return redirect('notes_app:homepage')
    return render(request, 'notes_app/delete_note.html', {'notes': notes})

def add_note(request):
    form = NotesForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("notes_app:homepage")
    return render(request, "add_note.html", {"form": form})