# ticket app
from django.db import models
from django.contrib.auth.models import User

class Ticket(models.Model):
    STATUS_CHOICES = (
        ('new', 'جدید'),
        ('in_progress', 'در حال بررسی'),
        ('answered', 'پاسخ داده شده'),
        ('closed', 'بسته شده'),
    )

    PRIORITY_CHOICES = (
        ('low', 'کم'),
        ('medium', 'متوسط'),
        ('high', 'بالا'),
    )

    subject = models.CharField(max_length=250, verbose_name="موضوع")
    message = models.TextField(verbose_name="متن پیام")

    name = models.CharField(max_length=50, verbose_name="نام")
    email = models.EmailField(verbose_name='ایمیل')
    mobile = models.CharField(max_length=11, verbose_name="موبایل")

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='new',
        verbose_name='وضعیت'
    )
    priority = models.CharField(
        max_length=10,
        choices=PRIORITY_CHOICES,
        default='medium',
        verbose_name='اولویت'
    )

    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ایجاد")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="تاریخ ویرایش")

    # 🔹 ارتباط با کاربر ثبت‌نام‌شده (اختیاری)
    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='tickets',
        verbose_name='کاربر'
    )

    # 🔹 مسئول رسیدگی (کارمند یا مدیر)
    assigned_to = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='assigned_tickets',
        verbose_name='مسئول رسیدگی'
    )

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['status']),
            models.Index(fields=['priority']),
        ]
        verbose_name = 'تیکت'
        verbose_name_plural = 'تیکت‌ها'

    def __str__(self):
        return f"تیکت: {self.subject} ({self.get_status_display()})"


class TicketReply(models.Model):
    """پاسخ‌های سلسله‌مراتبی به تیکت‌ها"""
    ticket = models.ForeignKey(
        Ticket,
        on_delete=models.CASCADE,
        related_name='replies',
        verbose_name='تیکت'
    )
    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='ticket_replies',
        verbose_name='کاربر پاسخ‌دهنده'
    )
    message = models.TextField(verbose_name="متن پاسخ")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ایجاد")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="تاریخ ویرایش")

    parent = models.ForeignKey(
        'self',
        null=True,
        blank=True,
        on_delete=models.CASCADE,
        related_name='children',
        verbose_name='پاسخ والد'
    )

    class Meta:
        ordering = ['created_at']
        verbose_name = 'پاسخ تیکت'
        verbose_name_plural = 'پاسخ‌های تیکت'

    def __str__(self):
        return f"پاسخ به تیکت {self.ticket.subject} توسط {self.user or self.ticket.name}"
        
# admins.py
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

