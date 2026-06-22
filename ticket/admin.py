from django.contrib import admin
from .models import Ticket, TicketReply


class TicketReplyInline(admin.TabularInline):
    """نمایش پاسخ‌های تیکت داخل صفحه‌ی خودش"""
    model = TicketReply
    extra = 0
    fields = ('user', 'message', 'parent', 'created_at', 'updated_at')
    readonly_fields = ('created_at', 'updated_at')
    show_change_link = True


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = (
        'subject', 'name', 'email', 'mobile',
        'status', 'priority', 'user', 'assigned_to',
        'created_at', 'updated_at'
    )
    list_filter = ('status', 'priority', 'assigned_to', 'created_at')
    search_fields = ('subject', 'message', 'name', 'email', 'mobile')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('-created_at',)
    inlines = [TicketReplyInline]

    fieldsets = (
        ('اطلاعات کاربر', {
            'fields': ('name', 'email', 'mobile', 'user')
        }),
        ('جزئیات تیکت', {
            'fields': ('subject', 'message', 'status', 'priority', 'assigned_to')
        }),
        ('تاریخ‌ها', {
            'fields': ('created_at', 'updated_at')
        }),
    )


@admin.register(TicketReply)
class TicketReplyAdmin(admin.ModelAdmin):
    list_display = ('ticket', 'user', 'parent', 'created_at', 'updated_at')
    search_fields = ('message', 'user__username', 'ticket__subject')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('created_at',)
