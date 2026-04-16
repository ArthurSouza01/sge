from django.contrib import admin
from . import models


class CategoryAdmin(admin.ModelAdmin):
    search_fields = ('name',)
    list_display = ('name', 'description',)


admin.site.register(models.Category, CategoryAdmin)
