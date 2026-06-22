from django.contrib import admin
from .models import Post, Tag
from comments.models import Comment

# Register your models here.

# نمایش کامنت‌ها به صورت تو در تو در صفحه‌ی پست
# با استفاده از TabularInline می‌توانیم کامنت‌ها را به صورت جدولی نمایش دهیم و امکان ویرایش آن‌ها را نیز فراهم کنیم.
# با تنظیم show_change_link = True، لینک ویرایش هر کامنت در جدول نمایش داده می‌شود که به مدیر اجازه می‌دهد به راحتی وارد صفحه‌ی ویرایش کامنت شود.
# با تنظیم readonly_fields، فیلدهای created_at و updated_at را فقط خواندنی می‌کنیم تا مدیر نتواند آن‌ها را تغییر دهد.
# با تنظیم extra = 0، تعداد فرم‌های اضافی برای اضافه کردن کامنت جدید را به صفر می‌رسانیم تا فقط کامنت‌های موجود نمایش داده شوند و فرم خالی برای اضافه کردن کامنت جدید نمایش داده نشود.
# با این تنظیمات، مدیر سایت می‌تواند به راحتی کامنت‌های مرتبط با هر پست را مشاهده و مدیریت کند، بدون اینکه نیاز باشد وارد صفحه‌ی جداگانه‌ای برای مدیریت کامنت‌ها شود.
# با این کار، مدیریت کامنت‌ها برای هر پست بسیار ساده‌تر و سریع‌تر خواهد بود و مدیر سایت می‌تواند به راحتی نظرات کاربران را بررسی و پاسخ دهد یا در صورت لزوم آن‌ها را حذف کند.
 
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
        'views_count', 'likes', 'is_deleted','id','reading_time'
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
