from accounts.models import Notification
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.contrib.auth.models import User
from .models import Profile
from .forms import (
    UserRegistrationForm,
    UserUpdateForm,
    ProfileUpdateForm,
    CustomPasswordChangeForm
)
from blog.models import Post
from django.core.paginator import Paginator
from comments.models import Comment
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import authenticate, login, logout

def register(request):
    """ثبت‌نام کاربر جدید"""
    if request.user.is_authenticated:
        messages.info(request, 'شما قبلاً وارد شده‌اید.')
        return redirect('blog:post_list')

    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(
                request, f'حساب کاربری {user.username} با موفقیت ایجاد شد!')
            return redirect('blog:post_list')
    else:
        form = UserRegistrationForm()

    return render(request, 'accounts/register.html', {'form': form})


def user_login(request):
    """ورود کاربر"""
    if request.user.is_authenticated:
        return redirect('blog:post_list')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'خوش آمدید {user.username}!')
            next_url = request.GET.get('next')
            return redirect(next_url or 'blog:post_list')
        else:
            messages.error(request, 'نام کاربری یا رمز عبور اشتباه است.')
    else:
        form = AuthenticationForm()

    return render(request, 'accounts/login.html', {'form': form})

@login_required
def user_logout(request):
    """خروج کاربر"""
    logout(request)
    messages.success(request, 'شما با موفقیت خارج شدید.')
    return redirect('blog:post_list')


def profile(request, username=None):
    """نمایش پروفایل کاربر"""
    if username:
        user = get_object_or_404(User, username=username)
    else:
        if not request.user.is_authenticated:
            messages.error(request, 'لطفاً ابتدا وارد شوید.')
            return redirect('accounts:login')
        user = request.user

    if hasattr(user, 'profile'):
        user.profile.update_stats()

    posts = Post.objects.filter(author=user, status='published')[:10]
    is_owner = request.user.is_authenticated and request.user == user

    context = {
        'user_profile': user,
        'posts': posts,
        'is_owner': is_owner,
    }
    return render(request, 'accounts/profile.html', context)


@login_required
def edit_profile(request):
    """ویرایش پروفایل"""
    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, instance=request.user)
        profile_form = ProfileUpdateForm(
            request.POST, request.FILES, instance=request.user.profile)
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'پروفایل شما با موفقیت به‌روزرسانی شد.')
            return redirect('accounts:profile', username=request.user.username)
    else:
        user_form = UserUpdateForm(instance=request.user)
        profile_form = ProfileUpdateForm(instance=request.user.profile)

    return render(request, 'accounts/edit_profile.html', {
        'user_form': user_form,
        'profile_form': profile_form,
    })


@login_required
def change_password(request):
    """تغییر رمز عبور"""
    if request.method == 'POST':
        form = CustomPasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'رمز عبور شما با موفقیت تغییر کرد.')
            return redirect('accounts:profile', username=request.user.username)
    else:
        form = CustomPasswordChangeForm(request.user)

    return render(request, 'accounts/change_password.html', {'form': form})


def user_list(request):
    """لیست کاربران با جستجو و پیجینیشن"""
    users = User.objects.all()
    query = request.GET.get('q')
    
    if query:
        users = users.filter(
            username__icontains=query
        ) | users.filter(
            first_name__icontains=query
        ) | users.filter(
            last_name__icontains=query
        )

    paginator = Paginator(users, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'accounts/user_list.html', {
        'users': page_obj,
        'query': query,
    })


def user_detail(request, username):
    user_obj = get_object_or_404(User, username=username)
    posts = Post.objects.filter(author=user_obj, status='published')
    comments = Comment.objects.filter(author=user_obj, active=True)

    context = {
        'user_obj': user_obj,
        'posts': posts,
        'comments': comments,
    }

    return render(request, 'accounts/user_detail.html', context)


@staff_member_required
def approve_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    post.status = 'published'
    post.save()

    # Notification.objects.create(
    #     user=post.author,
    #     message=f"پست «{post.title}» توسط ادمین تأیید و منتشر شد."
    # )

    messages.success(request, "پست با موفقیت منتشر شد.")
    return redirect('dashboard:pending_posts')


@staff_member_required
def reject_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    post.status = 'draft'
    post.save()

    Notification.objects.create(
        user=post.author,
        message=f"پست «{post.title}» توسط ادمین رد شد. لطفاً اصلاح کنید."
    )

    messages.error(request, "پست به حالت پیش‌نویس بازگردانده شد.")
    return redirect('dashboard:pending_posts')


@login_required
def notifications(request):
    notes = request.user.notifications.order_by('-created_at')
    return render(request, 'accounts/notifications.html', {'notes': notes})
