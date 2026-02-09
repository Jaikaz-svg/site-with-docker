from django.contrib import admin, messages
from django.db.models.functions import Length
from django.utils.safestring import mark_safe

from .models import Car, Category
# Register your models here.

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    fields = ['title', 'content', 'photo', 'post_photo', 'slug', 'cat', 'tags']
    readonly_fields = ['post_photo']
    prepopulated_fields = {"slug": ("title", )}
    list_display = ('title', 'time_create', 'post_photo', 'is_published', 'cat')
    list_display_links = ('title', )
    ordering = ('time_create', 'title')
    list_editable = ('is_published', )
    list_per_page = 5
    actions = ('set_published', 'set_draft')
    search_fields = ('title', 'cat__name')
    list_filter = ('cat__name', 'is_published')
    save_on_top = True

    @admin.display(description='Изображение', ordering=Length('content'))
    def post_photo(self, car: Car):
        if car.photo:
            return mark_safe(f"<img src='{car.photo.url}' width=50>")
        else:
            return "Без фото"

    @admin.action(description='Опубликовать выбранные записи')
    def set_published(self, request, queryset):
        count = queryset.update(is_published=Car.Status.PUBLISHED)
        self.message_user(request, f"Изменено {count} записей")

    @admin.action(description='Снять с публикации выбранные записи')
    def set_draft(self, request, queryset):
        count = queryset.update(is_published=Car.Status.DRAFT)
        self.message_user(request, f"{count} записей снято с публикации", messages.WARNING)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    list_display_links = ('id', 'name')