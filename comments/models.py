from django.db import models
from django.contrib.auth.models import User
from blog.models import Post

# 🔹 مدل دیدگاه برای پست‌ها
# این مدل شامل اطلاعاتی مانند نام نویسنده، ایمیل (اختیاری)، متن دیدگاه، تاریخ ایجاد و ویرایش، وضعیت نمایش، ارتباط با پست و کاربر (اختیاری) است.
# همچنین، برای بهبود عملکرد، ایندکس‌هایی روی فیلدهای مرتبط با پست و وضعیت نمایش ایجاد شده است.
# این مدل به گونه‌ای طراحی شده است که بتواند دیدگاه‌های مرتبط با هر پست را مدیریت کند و همچنین امکان ارتباط با کاربران ثبت‌نام‌شده را فراهم کند.
# 🔹 فیلدهای مدل
# - name: نام نویسنده دیدگاه (الزامی)
# - email: ایمیل نویسنده دیدگاه (اختیاری)
# - body: متن دیدگاه (الزامی)
# - created_at: تاریخ و زمان ایجاد دیدگاه (خودکار)      
# - updated_at: تاریخ و زمان آخرین ویرایش دیدگاه (خودکار)
# - active: وضعیت نمایش دیدگاه (پیش‌فرض: False)  
# - post: ارتباط با مدل Post (الزامی)
# - author: ارتباط اختیاری با مدل User (اختیاری)

class Comment(models.Model):
    name = models.CharField(max_length=100, verbose_name='نام')
    email = models.EmailField(blank=True, null=True, verbose_name='ایمیل')
    body = models.TextField(verbose_name='متن دیدگاه')

    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ایجاد')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='تاریخ ویرایش')

    active = models.BooleanField(default=False, verbose_name='آیا نمایش داده شود؟')

    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name='comments',
        verbose_name='پست'
    )

    # 🔹 ارتباط اختیاری با کاربر ثبت‌نام‌شده
    author = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='comments',
        verbose_name='کاربر'
    )

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['post']),
            models.Index(fields=['active']),
        ]
        verbose_name = 'دیدگاه'
        verbose_name_plural = 'دیدگاه‌ها'

    def __str__(self):
        return f'دیدگاه {self.name} روی "{self.post.title}"'

    def short_body(self):
        """نمایش خلاصه‌ای از متن دیدگاه"""
        return self.body[:50] + ('...' if len(self.body) > 50 else '')
    
    short_body.short_description = 'خلاصه دیدگاه'
    