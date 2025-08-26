from django.contrib import admin
from .models import Passenger

@admin.register(Passenger)
class PassengerAdmin(admin.ModelAdmin):
    list_display = ('name', 'pclass', 'sex', 'age', 'survived')
    list_filter = ('pclass', 'sex', 'survived', 'embarked')
    search_fields = ('name', 'ticket')
    ordering = ('name',)