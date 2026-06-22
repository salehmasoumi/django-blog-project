from django.contrib import messages
from accounts import models
from comments.models import Comment
from django.http import HttpResponseForbidden
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.models import User
from ticket.models import Ticket
from .models import Post, Tag
from categories.models import Category
from django.utils import timezone
from comments.forms import CommentForm
from .forms import PostForm, TagForm, CommentForm, PostSearchForm
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.core.paginator import Paginator
from django.db.models import Q
from django.contrib.postgres.search import SearchVector, SearchQuery, SearchRank
from django.contrib.postgres.search import TrigramSimilarity
from django.http import JsonResponse
from django.contrib.admin.views.decorators import staff_member_required

@login_required
def like_post(request, slug):
    if request.method == 'POST':
        post = get_object_or_404(Post, slug=slug)
        Post.objects.filter(pk=post.pk).update(likes=models.F('likes') + 1)
        return JsonResponse({'likes': post.likes + 1})

@staff_member_required
def pending_posts(request):
    posts = Post.objects.filter(status='pending').order_by('-created_at')
    return render(request, 'dashboard/pending_posts.html', {'posts': posts})


@staff_member_required
def approve_post(request, slug):
    post = get_object_or_404(Post, slug=slug)
    post.status = 'published'
    post.save()
    # messages.success(request, "پست با موفقیت منتشر شد.")
    return redirect('blog:pending_posts')


@staff_member_required
def reject_post(request, slug):
    post = get_object_or_404(Post, slug=slug)
    post.status = 'draft'
    post.save()
    # messages.error(request, "پست به حالت پیش‌نویس بازگردانده شد.")
    return redirect('blog:pending_posts')


def index(request):
    lastest_posts =Post.objects.filter(status='published').order_by('-published_at')[:6]
    featured_post=lastest_posts[0] if lastest_posts else None
    pupolar_categories=Category.objects.filter(is_active=True)[:6]
    pupolar_tags=Tag.objects.filter(is_active=True)[:10]
    show_posts=lastest_posts[1:]
    context={
        'lastest_posts':show_posts,
        'featured_post':featured_post,
        'pupolar_categories':pupolar_categories,
        'pupolar_tags':pupolar_tags,
    }
    return render(request, 'blog/index.html',context)


def post_list(request):
    posts = Post.objects.filter(status='published').order_by('-published_at')
    paginator = Paginator(posts, 2)  # تعداد پست در هر صفحه
    page = request.GET.get('page')
    posts = paginator.get_page(page)
    popular_categories = Category.objects.filter(is_active=True)[:5]
    popular_tags = Tag.objects.filter(is_active=True)[:5]

    context = {
        'posts': posts,
        'popular_categories': popular_categories,
        'popular_tags': popular_tags,
    }
    return render(request, 'blog/post_list.html', context)

def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug, status='published')
    form = CommentForm()  # ← اینجا بذار، بیرون از هر شرطی
    context = {'post': post, 'form': form}
    return render(request, 'blog/post_detail.html', context)


def category_posts(request, slug):
    category = get_object_or_404(Category, slug=slug, is_active=True)
    posts = Post.objects.filter(
        category=category, status='published').order_by('-published_at')

    paginator = Paginator(posts, 5)
    page = request.GET.get('page')
    posts = paginator.get_page(page)

    context = {'category': category, 'posts': posts}
    return render(request, 'blog/category_posts.html', context)


def tag_posts(request, slug):
    tag = get_object_or_404(Tag, slug=slug, is_active=True)
    posts = Post.objects.filter(
        tags=tag, status='published').order_by('-published_at')

    paginator = Paginator(posts, 5)
    page = request.GET.get('page')
    posts = paginator.get_page(page)

    context = {'tag': tag, 'posts': posts}
    return render(request, 'blog/tag_posts.html', context)


# def post_search(request):
#     # query = request.GET.get('q', '').strip()
#     # posts = Post.objects.filter(content__icontains=query, status='published').order_by('-published_at')

#     # paginator = Paginator(posts, 5)
#     # page = request.GET.get('page')
#     # posts = paginator.get_page(page)

#     # context = {'posts': posts, 'query': query}
#     print(request.GET)
#     query= None
#     results = []
#     if 'q' in request.GET:
#         form = PostSearchForm(data=request.GET)
#         print(form)
#         query = form.cleaned_data['q']
#         results = Post.objects.filter(content__icontains=query, status='published').order_by('-published_at')
#     context = {
#         'form': form,
#         'query': query,
#         'results': results,
#     }
#     print(context)
#     return render(request, 'blog/post_search.html', context)
# def post_search(request):
#     form = PostSearchForm(request.GET or None)
#     # print(form)
#     # print(request.GET)
#     query = None
#     results = []

#     if form.is_valid():
#         query = form.cleaned_data['query']  # نام صحیح فیلد
#         # print(f"جستجو برای: {query}")
#         if query:
#             # results = Post.objects.filter(
#             #     Q(content__search=query) | Q(title__search=query),
#             #     status='published'
#             # ).order_by('-published_at')
#             # query = SearchQuery(query)
#             # A = 1 B = 0.4 C = 0.2 D = 0.1
#             # search_vector = SearchVector(
#             # 'title', weight='D') + SearchVector('content', weight='A')
#             # search_vector = SearchVector('title', 'content', 'slug')
#             # results = Post.objects.annotate(search=search_vector, rank=SearchRank(search_vector, query
#             #                                                                       )).filter(search=query).order_by('-rank')
#             results = Post.objects.annotate(
#                 similarity=TrigramSimilarity('title', query)).filter(similarity__gte=0.1).order_by('similarity')
#             results2 = Post.objects.annotate(
#                 similarity=TrigramSimilarity('content', query)).filter(similarity__gte=0.6).order_by('similarity')
#             print(results2)
#             results= results.union(results2)
#             print(results)
#     context = {
#         'form': form,
#         'query': query,
#         'results': results,
#     }
#     return render(request, 'blog/post_search.html', context)
def post_search(request):
    form = PostSearchForm(request.GET or None)
    query = None
    results = []

    if form.is_valid():
        query = form.cleaned_data['query']
        if query:
            results = Post.objects.filter(
                Q(title__icontains=query) | Q(content__icontains=query),
                status='published'
            ).order_by('-published_at')

    context = {
        'form': form,
        'query': query,
        'results': results,
    }
    return render(request, 'blog/post_search.html', context)

def posts_archives_by_year(request, year):
    posts = Post.objects.filter(
        status='published',
        published_at__year=year
    ).order_by('-published_at')
    context = {'posts': posts, 'year': year}
    return render(request, 'blog/posts_archive.html', context)


def popular_posts(request):
    posts = Post.objects.filter(
        status='published').order_by('-views_count')[:10]
    context = {'posts': posts}
    return render(request, 'blog/popular_posts.html', context)


def recent_posts(request):
    seven_days_ago = timezone.now() - timezone.timedelta(days=7)
    posts = Post.objects.filter(
        status='published',
        published_at__gte=seven_days_ago
    ).order_by('-published_at')
    context = {'posts': posts}
    return render(request, 'blog/recent_posts.html', context)


@login_required
def post_create(request):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            form.save_m2m()
            return redirect('blog:post_detail', slug=post.slug)
    else:
        form = PostForm()

    return render(request, 'blog/post_form.html', {'form': form})


@login_required
def post_edit(request, slug):
    post = get_object_or_404(Post, slug=slug)
    # فقط نویسنده اجازه ویرایش دارد
    if post.author != request.user:
        return HttpResponseForbidden("شما اجازه ویرایش این پست را ندارید.")
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            edited_post = form.save(commit=False)
            edited_post.status = 'draft'   # تغییر وضعیت به پیش‌نویس
            edited_post.save()
            form.save_m2m()
            return redirect('blog:post_detail', slug=edited_post.slug)
    else:
        form = PostForm(instance=post)

    return render(request, 'blog/post_form.html', {'form': form})


@user_passes_test(lambda u: u.is_staff)
def dashboard(request):
    stats = {
        'total_posts': Post.objects.count(),
        'published_posts': Post.objects.filter(status='published').count(),
        'draft_posts': Post.objects.filter(status='draft').count(),
        'pending_posts': Post.objects.filter(status='pending').count(),

        'total_users': User.objects.count(),

        'total_tickets': Ticket.objects.count(),
        'open_tickets': Ticket.objects.filter(status='open').count(),
        'closed_tickets': Ticket.objects.filter(status='closed').count(),
    }

    latest_posts = Post.objects.order_by('-created_at')[:5]
    latest_tickets = Ticket.objects.order_by('-created_at')[:5]

    return render(request, 'dashboard/dashboard.html', {
        'stats': stats,
        'latest_posts': latest_posts,
        'latest_tickets': latest_tickets,
    })
