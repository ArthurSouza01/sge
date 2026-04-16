from django.contrib import admin
from . import models


class OutflowAdmin(admin.ModelAdmin):
    search_fields = ('product__title',)
    list_display = ('product', 'quantity', 'created_at',)


admin.site.register(models.Outflows, OutflowAdmin)
