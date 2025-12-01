from django.urls import path
from . import views

urlpatterns = [
    # Page d'accueil
    path('', views.home, name='home'),

    # Authentification
    path('register/', views.register_user, name='register'),

    # Gestion des événements
    path('events/', views.event_list, name='event_list'),
    path('events/create/', views.event_create, name='event_create'),
    path('events/<int:event_id>/edit/', views.event_edit, name='event_edit'),
    path('events/<int:event_id>/delete/', views.event_delete, name='event_delete'),

    # Inscriptions aux événements
    path('events/<int:event_id>/register/', views.register_to_event, name='register_to_event'),
    path('my-registrations/', views.my_registrations, name='my_registrations'),
]
