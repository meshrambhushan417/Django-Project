from django.contrib import admin
from django.utils.html import format_html
from .models import Package, Ingredient, IngredientList, PackageRating


@admin.register(Package)
class PackageAdmin(admin.ModelAdmin):
    list_display = ['pkg_name', 'price', 'for_n_persons', 'available', 'restaurant']
    list_filter = ['available', 'restaurant', 'category']
    search_fields = ['pkg_name', 'details']
    readonly_fields = ['preview_image']
    fields = ['pkg_name', 'price', 'for_n_persons', 'available', 'restaurant', 'category', 'details', 'image', 'preview_image']

    def preview_image(self, obj):
        if obj.image:
            return format_html(f'<img src="{obj.image.url}" style="max-height: 200px;" />')
        return "No image uploaded"

    preview_image.short_description = "Preview"


admin.site.register(Ingredient)
admin.site.register(IngredientList)
admin.site.register(PackageRating)
