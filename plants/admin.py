
from django.contrib import admin
from .models import Plant


@admin.register(Plant)
class PlantAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'name_en',
        'name_mr',
        'scientific_name',
        'family',
    )

    search_fields = (
        'name_en',
        'name_mr',
        'scientific_name',
    )
