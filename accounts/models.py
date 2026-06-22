from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.urls import reverse
from django.conf import settings

# مدل پروفایل کاربری

# این مدل برای ذخیره اطلاعات اضافی کاربران استفاده می‌شود که در مدل User اصلی وجود ندارد. این اطلاعات شامل بیوگرافی، تصویر پروفایل، تاریخ تولد، شبکه‌های اجتماعی و غیره است. همچنین این مدل دارای سیگنال‌هایی است که به صورت خودکار پروفایل را هنگام ایجاد کاربر جدید ایجاد و ذخیره می‌کنند.

# تغییرات کلیدی:
# - اضافه شدن فیلدهای جدید برای ذخیره اطلاعات بیشتر کاربران.
# - اضافه شدن متدهای کمکی برای دریافت اطلاعات پروفایل.
# - اضافه شدن سیگنال‌ها برای ایجاد و ذخیره پروفایل به صورت خود
# - اضافه شدن ایندکس‌ها برای بهبود عملکرد جستجو و فیلتر کردن پروفایل‌ها.


class Profile(models.Model):
    """
    مدل پروفایل کاربری
    اطلاعات اضافی کاربران را ذخیره می‌کند
    """

    GENDER_CHOICES = (
        ('male', 'مرد'),
        ('female', 'زن'),
        ('other', 'سایر'),
    )

    # ========== فیلدهای رابطه‌ای ==========
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profile',
        verbose_name='کاربر'
    )

    # ========== فیلدهای شخصی ==========
    bio = models.TextField(
        max_length=500,
        blank=True,
        null=True,
        verbose_name='بیوگرافی',
        help_text='توضیحات کوتاه درباره خودتان'
    )
    avatar = models.ImageField(
        upload_to='accounts/avatars/%Y/%m/%d/',
        blank=True,
        null=True,
        verbose_name='تصویر پروفایل',
        help_text='تصویر نمایه شما'
    )
    cover_image = models.ImageField(
        upload_to='accounts/covers/%Y/%m/%d/',
        blank=True,
        null=True,
        verbose_name='تصویر پوشش',
        help_text='تصویر پوشش پروفایل'
    )
    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES,
        blank=True,
        null=True,
        verbose_name='جنسیت'
    )
    birth_date = models.DateField(
        blank=True,
        null=True,
        verbose_name='تاریخ تولد',
        help_text='تاریخ تولد شما'
    )

    # ========== فیلدهای تماس ==========
    phone = models.CharField(max_length=15, blank=True,
                             null=True, verbose_name='شماره تلفن')
    website = models.URLField(blank=True, null=True, verbose_name='وب‌سایت')
    location = models.CharField(
        max_length=100, blank=True, null=True, verbose_name='محل سکونت')

    # ========== شبکه‌های اجتماعی ==========
    twitter = models.CharField(
        max_length=100, blank=True, null=True, verbose_name='توییتر')
    instagram = models.CharField(
        max_length=100, blank=True, null=True, verbose_name='اینستاگرام')
    linkedin = models.CharField(
        max_length=100, blank=True, null=True, verbose_name='لینکدین')
    github = models.CharField(
        max_length=100, blank=True, null=True, verbose_name='گیت‌هاب')

    # ========== تاریخ‌ها ==========
    joined_date = models.DateTimeField(
        auto_now_add=True, verbose_name='تاریخ عضویت')
    last_seen = models.DateTimeField(
        auto_now=True, verbose_name='آخرین بازدید')
    updated_at = models.DateTimeField(
        auto_now=True, verbose_name='تاریخ ویرایش')

    # ========== آمار ==========
    posts_count = models.PositiveIntegerField(
        default=0, verbose_name='تعداد مقالات')
    comments_count = models.PositiveIntegerField(
        default=0, verbose_name='تعداد نظرات')

    class Meta:
        verbose_name = 'پروفایل'
        verbose_name_plural = 'پروفایل‌ها'
        ordering = ['-joined_date']
        indexes = [
            models.Index(fields=['user']),
            models.Index(fields=['gender']),
            models.Index(fields=['location']),
        ]

    def __str__(self):
        return f'پروفایل {self.user.username}'

    def get_absolute_url(self):
        return reverse('accounts:profile', kwargs={'username': self.user.username})

    def get_full_name(self):
        return self.user.get_full_name() or self.user.username

    def get_age(self):
        if self.birth_date:
            from datetime import date
            today = date.today()
            return today.year - self.birth_date.year - (
                (today.month, today.day) < (
                    self.birth_date.month, self.birth_date.day)
            )
        return None

    def is_birthday(self):
        if self.birth_date:
            from datetime import date
            today = date.today()
            return today.month == self.birth_date.month and today.day == self.birth_date.day
        return False

    def get_avatar_url(self):
        if self.avatar:
            return self.avatar.url
        return f'{settings.STATIC_URL}images/default-avatar.png'

    def get_cover_url(self):
        if self.cover_image:
            return self.cover_image.url
        return f'{settings.STATIC_URL}images/default-cover.jpg'

    def update_stats(self):
        from blog.models import Post
        from comments.models import Comment
        self.posts_count = Post.objects.filter(
            author=self.user, status='published').count()
        self.comments_count = Comment.objects.filter(
            author=self.user, active=True).count()
        self.save(update_fields=['posts_count', 'comments_count'])


# 🔹 سیگنال‌ها برای ایجاد و ذخیره پروفایل
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)


@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    if hasattr(instance, 'profile'):
        instance.profile.save()


class Notification(models.Model):
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='notifications')
    message = models.CharField(max_length=255)
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.message}"
