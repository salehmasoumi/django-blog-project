from django.db import models
from django.contrib.auth.models import User

# Create your models here.

# 🔹 مدل تیکت اصلی
# این مدل شامل اطلاعات اصلی تیکت مانند موضوع، پیام، وضعیت، اولویت و ارتباط با کاربر ثبت‌نام‌شده است.
# همچنین فیلدهای created_at و updated_at برای پیگیری تاریخ ایجاد و آخرین ویرایش تیکت اضافه شده‌اند.
# 🔹 مدل پاسخ تیکت
# این مدل برای ذخیره پاسخ‌های سلسله‌مراتبی به تیکت‌ها استفاده می‌شود. هر پاسخ می‌تواند یک پاسخ والد داشته باشد که امکان ایجاد ساختار درختی پاسخ‌ها را فراهم می‌کند.
# 🔹 ارتباط با کاربر
# هر تیکت می‌تواند به یک کاربر ثبت‌نام‌شده مرتبط باشد (اختیاری) و همچنین می‌تواند یک مسئول رسیدگی (کارمند یا مدیر) داشته باشد که به آن اختصاص داده شده است.
# 🔹 بهینه‌سازی پایگاه داده
# ایندکس‌گذاری روی فیلدهای status و priority برای بهبود عملکرد جستجو و فیلتر کردن تیکت‌ها بر اساس وضعیت و اولویت.
# 🔹 متا کلاس
# تنظیم ترتیب نمایش تیکت‌ها بر اساس تاریخ ایجاد (جدیدترین‌ها اول) و همچنین تعریف نام‌های نمایشی برای مدل‌ها در پنل مدیریت.
# 🔹 متد __str__
# تعریف متد __str__ برای نمایش بهتر تیکت‌ها و پاسخ‌ها در پنل مدیریت و سایر بخش‌های برنامه.
# این مدل‌ها پایه‌ای برای سیستم تیکتینگ شما فراهم می‌کنند و می‌توانید بر اساس نیازهای خاص خود آن‌ها را گسترش دهید. به عنوان مثال، می‌توانید فیلدهای اضافی مانند دسته‌بندی تیکت، فایل‌های پیوست شده، یا تاریخ انقضای تیکت را اضافه کنید.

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
