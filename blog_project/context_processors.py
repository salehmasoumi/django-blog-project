from blog.models import Post, Tag
from categories.models import Category
from comments.models import Comment
from ticket.models import Ticket
from django.contrib.auth.models import User
# from django.contrib,auth import get_user_model

# User=get_user_model()
def site_stats(request):
    """آمار کلی سایت"""
    return {
        'total_posts': Post.objects.filter(status='published').count(),
        'total_comments': Comment.objects.filter(active=True).count(),
        'total_users': User.objects.filter(is_active=True).count(),
    }


def root_categories(request):
    """دسته‌بندی‌های سطح اول برای منوی سایت"""
    return {
        'root_categories': Category.objects.filter(is_active=True, parent__isnull=True)
    }


def active_tags(request):
    """تگ‌های فعال برای نمایش در فوتر یا سایدبار"""
    return {
        'active_tags': Tag.objects.filter(is_active=True)[:20]
    }


def recent_posts(request):
    """آخرین پست‌های منتشر شده"""
    return {
        'recent_posts': Post.objects.filter(status='published').order_by('-published_at')[:5]
    }


def popular_posts(request):
    """پست‌های محبوب بر اساس تعداد بازدید"""
    return {
        'popular_posts': Post.objects.filter(status='published').order_by('-views_count')[:5]
    }


def user_open_tickets(request):
    """تیکت‌های باز کاربر (اگر لاگین باشد)"""
    if request.user.is_authenticated:
        tickets = Ticket.objects.filter(user=request.user, status__in=['new', 'in_progress'])
        return {'user_open_tickets': tickets}
    return {'user_open_tickets': []}


def user_profile(request):
    """پروفایل کاربر برای نمایش سریع در هدر"""
    if request.user.is_authenticated and hasattr(request.user, 'profile'):
        return {'current_profile': request.user.profile}
    return {'current_profile': None}
