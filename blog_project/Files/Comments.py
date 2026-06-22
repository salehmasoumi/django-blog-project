
#----------------------
# comment app
# comment/ models.py
from django.db import models
from django.contrib.auth.models import User
from blog.models import Post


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

# ----------------------------------
# comment/admins.py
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
