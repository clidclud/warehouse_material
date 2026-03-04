from django.contrib import admin

from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from .models import App


class AppAdmin(ImportExportModelAdmin):
    list_display = ("id", "nomenclature", "quantity")
    search_fields = ("nomenclature",)


admin.site.register(App, AppAdmin)
