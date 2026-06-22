from django.contrib import admin
from .models import Comment


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = (
        'name', 'email', 'post', 'active',
        'created_at', 'updated_at', 'short_body'
    )
    list_filter = ('active', 'created_at', 'post')
    search_fields = ('name', 'email', 'body', 'post__title')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('-created_at',)

    fieldsets = (
        ('اطلاعات دیدگاه', {
            'fields': ('post', 'name', 'email', 'body')
        }),
        ('وضعیت و تاریخ‌ها', {
            'fields': ('active', 'created_at', 'updated_at')
        }),
    )
