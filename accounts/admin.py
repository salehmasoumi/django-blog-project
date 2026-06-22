from django.contrib import admin
from .models import Profile


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = (
        'user', 'get_full_name', 'gender', 'location',
        'phone', 'website', 'joined_date', 'last_seen',
        'posts_count', 'comments_count'
    )
    list_filter = ('gender', 'location', 'joined_date')
    search_fields = (
        'user__username', 'user__email', 'bio',
        'phone', 'location', 'twitter', 'instagram', 'linkedin', 'github'
    )
    readonly_fields = ('joined_date', 'last_seen', 'updated_at', 'posts_count', 'comments_count')
    ordering = ('-joined_date',)

    fieldsets = (
        ('اطلاعات کاربر', {
            'fields': ('user', 'gender', 'birth_date', 'bio')
        }),
        ('تصاویر', {
            'fields': ('avatar', 'cover_image')
        }),
        ('تماس و شبکه‌های اجتماعی', {
            'fields': ('phone', 'website', 'location', 'twitter', 'instagram', 'linkedin', 'github')
        }),
        ('آمار و تاریخ‌ها', {
            'fields': ('posts_count', 'comments_count', 'joined_date', 'last_seen', 'updated_at')
        }),
    )
