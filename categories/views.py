from django.shortcuts import get_object_or_404, render
from .models import Category
from blog.models import Post


def category_list(request):
    categories = Category.objects.filter(is_active=True)
    context = {'categories': categories}
    return render(request, 'categories/category_list.html', context)


def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug, is_active=True)
    subcategories = category.children.filter(is_active=True)
    posts = Post.objects.filter(category=category, status='published').order_by('-published_at')
    context = {
        'category': category,
        'subcategories': subcategories,
        'posts': posts
    }
    return render(request, 'categories/category_detail.html', context)


def root_categories(request):
    categories = Category.objects.filter(is_active=True, parent__isnull=True)
    context = {'categories': categories}
    return render(request, 'categories/root_categories.html', context)
