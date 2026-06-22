# categories/ models.py
from django.db import models
from django.urls import reverse
from django.utils.text import slugify

"""مدل دسته‌بندی"""

class Category(models.Model):
    name = models.CharField(
        max_length=100,
        verbose_name='نام دسته',
        help_text='نام دسته بندی را وارد کنید.'
    )
    slug = models.SlugField(
        max_length=100,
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
    parent = models.ForeignKey(
        'self',
        null=True,
        blank=True,
        on_delete=models.CASCADE,
        related_name='children',
        verbose_name='والد'
    )
    is_active = models.BooleanField(default=True, verbose_name='فعال')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ایجاد')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='تاریخ ویرایش')

    # 🔹 فیلدهای جدید
    icon = models.ImageField(
        upload_to='categories/icons/',
        blank=True,
        null=True,
        verbose_name='آیکون',
        help_text='آیکون یا تصویر کوچک برای دسته'
    )
    thumbnail = models.ImageField(
        upload_to='categories/thumbnails/',
        blank=True,
        null=True,
        verbose_name='تصویر کوچک',
        help_text='تصویر کوچک برای نمایش دسته'
    )
    order = models.PositiveIntegerField(
        default=0,
        verbose_name='ترتیب',
        help_text='ترتیب نمایش دسته‌ها'
    )

    class Meta:
        ordering = ['order', 'name']
        indexes = [
            models.Index(fields=['name']),
            models.Index(fields=['slug']),
            models.Index(fields=['parent'])
        ]
        verbose_name = 'دسته'
        verbose_name_plural = 'دسته‌ها'

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name, allow_unicode=True)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("categories:category_detail", kwargs={"slug": self.slug})

    @property
    def is_root(self):
        return self.parent is None

    def get_children(self):
        """دریافت زیرمجموعه‌های فعال"""
        return self.children.filter(is_active=True)

    def get_level(self):
        """محاسبه عمق دسته در سلسله‌مراتب"""
        level = 0
        parent = self.parent
        while parent:
            level += 1
            parent = parent.parent
        return level
    def get_full_path(self):
        """دریافت مسیر کامل دسته به صورت رشته"""
        path = [self.name]
        parent = self.parent
        while parent:
            path.append(parent.name)
            parent = parent.parent
        return ' > '.join(reversed(path))

# --------------------------------------------------------------------------       
# categories/ admins.py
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
