from django.contrib import admin
from .models import Pessoas

# Register your models here.
class PessoaAdmin(admin.ModelAdmin):
    list_display = ("nome","idade")
    ordering = ("nome","idade")
    search_fields = ("nome")

admin.site.register(Pessoas)

