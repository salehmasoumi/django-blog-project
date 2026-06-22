from django import template
from blog.models import Post, Tag
from categories import models
from comments.models import Comment
from django.db.models import Count
from django.utils.safestring import mark_safe

register = template.Library()

@register.simple_tag()
def total_posts():
    return Post.objects.filter(status='published').count()

@register.simple_tag()
def total_comments():
    return Comment.objects.filter(active=True).count()


@register.inclusion_tag('blog/post/latest_posts.html')
def latest_posts():
    posts = Post.objects.filter(status='published').order_by('-published_at')[:5]
    return {'latest_posts': posts}


@register.simple_tag()
def most_popular_tags():
    return Tag.objects.annotate(post_count=Count('posts')).order_by('-post_count')[:5]

@register.filter(name = 'markdown')
def markdown_format(text):
    import markdown
    return mark_safe(markdown.markdown(text))