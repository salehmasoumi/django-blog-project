#  blog/models.py


from django.db import models
from django.utils.text import slugify
from django.utils import timezone
from datetime import datetime
from django.urls import reverse
from django.contrib.auth.models import User


# Tag model
from django.db import models
from django.utils.text import slugify
from django.urls import reverse


class Tag(models.Model):
    name = models.CharField(
        max_length=50,
        unique=True,
        verbose_name='نام تگ',
        help_text='نام تگ را وارد کنید'
    )
    slug = models.SlugField(
        max_length=50,
        unique=True,
        blank=True,
        verbose_name='اسلاگ',
        help_text='این گزینه به صورت اتومات پر می‌شود'
    )
    description = models.TextField(
        blank=True,
        null=True,
        verbose_name='توضیحات',
        help_text='توضیحات اختیاری'
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name='فعال',
        help_text='آیا این تگ فعال باشد؟'
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ایجاد')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='تاریخ ویرایش')

    # 🔹 فیلدهای جدید
    color = models.CharField(
        max_length=20,
        blank=True,
        null=True,
        verbose_name='رنگ',
        help_text='رنگ نمایش تگ در رابط کاربری'
    )
    icon = models.ImageField(
        upload_to='tags/icons/',
        blank=True,
        null=True,
        verbose_name='آیکون',
        help_text='آیکون یا تصویر کوچک برای تگ'
    )

    class Meta:
        ordering = ['name']
        indexes = [
            models.Index(fields=['name']),
            models.Index(fields=['slug'])
        ]
        verbose_name = 'تگ'
        verbose_name_plural = 'تگ‌ها'

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name, allow_unicode=True)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("blog:tag_detail", kwargs={"slug": self.slug})

    def post_count(self):
        # شمارش پست‌های مرتبط با این تگ (فقط منتشر شده و حذف‌نشده)
        return self.posts.filter(status='published', is_deleted=False).count()



# Post model
from django.db import models
from django.utils.text import slugify
from django.utils import timezone
from django.urls import reverse
from django.contrib.auth.models import User


class Post(models.Model):
    STATUS_CHOICES = (
        ('draft', 'پیش نویس'),
        ('published', 'منتشر شده'),
        ('rejected', 'رد شده')
    )

    title = models.CharField(max_length=200, verbose_name='عنوان')
    slug = models.SlugField(max_length=200, unique=True, blank=True, verbose_name='اسلاگ')
    content = models.TextField(verbose_name='محتوا')
    published_at = models.DateTimeField(default=timezone.now, verbose_name='تاریخ انتشار')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ایجاد')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='تاریخ ویرایش')

    tags = models.ManyToManyField('Tag', related_name='posts', blank=True)
    category = models.ForeignKey(
        'categories.Category', on_delete=models.SET_NULL,
        null=True, blank=True, related_name='posts', verbose_name='دسته بندی'
    )
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts', verbose_name='نویسنده')

    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='draft', verbose_name='وضعیت')
    excerpt = models.TextField(blank=True, null=True, verbose_name='خلاصه')
    featured_image = models.ImageField(upload_to='blog/images/%Y/%m/%d/', blank=True, null=True)

    # 🔹 فیلدهای جدید
    views_count = models.PositiveIntegerField(default=0, verbose_name='تعداد بازدید')
    likes = models.PositiveIntegerField(default=0, verbose_name='تعداد لایک')
    is_deleted = models.BooleanField(default=False, verbose_name='حذف نرم')
    updated_by = models.ForeignKey(
        User, null=True, blank=True, on_delete=models.SET_NULL,
        related_name='updated_posts', verbose_name='آخرین ویرایشگر'
    )
    reading_time = models.PositiveIntegerField(blank=True, null=True, verbose_name='زمان مطالعه (دقیقه)')

    class Meta:
        ordering = ['-published_at']
        indexes = [
            models.Index(fields=['title']),
            models.Index(fields=['slug'])
        ]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title, allow_unicode=True)
            slug = base_slug
            counter = 1
            while Post.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug

        self.reading_time = self.get_reading_time()
        super().save(*args, **kwargs)


    def get_absolute_url(self):
        return reverse("blog:post_detail", kwargs={"slug": self.slug})

    def get_reading_time(self):
        words = len(self.content.split())
        return max(1, words // 250)

    def comment_count(self):
        # شمارش بهینه‌تر با استفاده از QuerySet
        return self.comments.filter(active=True).count()

    def get_related_posts(self):
        related_by_category = Post.objects.filter(
            category=self.category,
            status='published',
            is_deleted=False
        ).exclude(id=self.id)

        related_by_tags = Post.objects.filter(
            tags__in=self.tags.all(),
            status='published',
            is_deleted=False
        ).exclude(id=self.id)

        return (related_by_category | related_by_tags).distinct()[:5]

    def is_draft(self):
        return self.status == 'draft'

    def is_published(self):
        return self.status == 'published'

    def is_rejected(self):
        return self.status == 'rejected'



#---------------------------------------------------------------

# blog/admins.py
from django.contrib import admin
from .models import Post, Tag
from comments.models import Comment

class CommentInline(admin.TabularInline):
    """نمایش کامنت‌ها داخل صفحه‌ی پست"""
    model = Comment
    extra = 0
    fields = ('name', 'email', 'body', 'active', 'created_at')
    readonly_fields = ('created_at', 'updated_at')
    show_change_link = True


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = (
        'title', 'author', 'status', 'published_at',
        'views_count', 'likes', 'is_deleted'
    )
    list_filter = ('status', 'author', 'category', 'is_deleted', 'published_at')
    search_fields = ('title', 'content', 'author__username')
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ('created_at', 'updated_at', 'reading_time')
    inlines = [CommentInline]
    ordering = ('-published_at',)
    date_hierarchy = 'published_at'


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'is_active', 'created_at')
    list_filter = ('is_active',)
    search_fields = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('name',)

# urls.py
from django.urls import path
from . import views

app_name = "blog"

urlpatterns = [
    path("", views.index, name="index"),
    path("posts/", views.post_list, name="post_list"),
    path("post/<slug:slug>/", views.post_detail, name="post_detail"),
    
    # دسته‌بندی‌ها و تگ‌ها
    path("category/<slug:slug>/", views.category_posts, name="category_posts"),
    path("tag/<slug:slug>/", views.tag_posts, name="tag_posts"),
    
    # جستجو و آرشیو
    path("search/", views.post_search, name="post_search"),
    path("archive/<int:year>/", views.posts_archives_by_year, name="posts_archive"),
    
    # پست‌های محبوب و اخیر
    path("popular/", views.popular_posts, name="popular_posts"),
    path("recent/", views.recent_posts, name="recent_posts"),
]
