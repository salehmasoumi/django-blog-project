from django.shortcuts import get_object_or_404, render, redirect
from django.views.decorators.http import require_POST
from blog.models import Post
from .forms import CommentForm


@require_POST
def post_comment(request, slug):
    post = get_object_or_404(Post, status='published', slug=slug)
    form = CommentForm(request.POST)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.post = post
        comment.save()
        # بعد از ذخیره موفق، کاربر به صفحه‌ی پست برگردد
        return redirect('blog:post_detail', slug=post.slug)
    else:
        # اگر فرم نامعتبر بود، دوباره صفحه‌ی پست با خطاها نمایش داده شود
        context = {
            'post': post,
            'form': form,
        }
        return render(request, 'comments/comment_form.html', context)
