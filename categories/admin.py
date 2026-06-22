from django.contrib import admin
from .models import Category


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = (
        'name', 'slug', 'parent', 'is_active',
        'order', 'created_at', 'updated_at'
    )
    list_filter = ('is_active', 'parent')
    search_fields = ('name', 'slug', 'description')
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('order', 'name')

    # نمایش سلسله‌مراتب دسته‌ها
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.select_related('parent')

    def parent_name(self, obj):
        return obj.parent.name if obj.parent else '-'
    parent_name.short_description = 'والد'
