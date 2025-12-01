from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import User, Event, Registration
from .forms import UserRegisterForm, EventForm, RegistrationForm

# ===============================
# Page d’accueil
# ===============================
def home(request):
    events = Event.objects.filter(status='validé').order_by('date')
    return render(request, 'home.html', {'events': events})


# ===============================
# Authentification
# ===============================
def register_user(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, "Compte créé avec succès ! Connectez-vous.")
            return redirect('login')
    else:
        form = UserRegisterForm()
    return render(request, 'register.html', {'form': form})


# ===============================
# Événements
# ===============================
@login_required
def event_list(request):
    events = Event.objects.all()
    return render(request, 'events/list.html', {'events': events})


@login_required
def event_create(request):
    if request.method == 'POST':
        form = EventForm(request.POST)
        if form.is_valid():
            event = form.save(commit=False)
            event.organizer = request.user
            event.save()
            messages.success(request, "Événement créé avec succès !")
            return redirect('event_list')
    else:
        form = EventForm()
    return render(request, 'events/create.html', {'form': form})


@login_required
def event_edit(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    form = EventForm(request.POST or None, instance=event)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, "Événement mis à jour avec succès !")
        return redirect('event_list')
    return render(request, 'events/edit.html', {'form': form, 'event': event})


@login_required
def event_delete(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    event.delete()
    messages.success(request, "Événement supprimé avec succès.")
    return redirect('event_list')


# ===============================
# Inscriptions
# ===============================
@login_required
def register_to_event(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    registration, created = Registration.objects.get_or_create(user=request.user, event=event)
    if created:
        messages.success(request, "Inscription réussie !")
    else:
        messages.info(request, "Vous êtes déjà inscrit à cet événement.")
    return redirect('event_list')


@login_required
def my_registrations(request):
    registrations = Registration.objects.filter(user=request.user)
    return render(request, 'registrations/my_list.html', {'registrations': registrations})
