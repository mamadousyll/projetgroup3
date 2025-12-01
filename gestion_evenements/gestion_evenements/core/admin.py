from django.contrib import admin
from .models import User, EtudiantProfile, Evenement, Participation

admin.site.register(User)
admin.site.register(EtudiantProfile)
admin.site.register(Evenement)
admin.site.register(Participation)
