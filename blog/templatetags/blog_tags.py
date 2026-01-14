from django import template
from blog.models import Post

register = template.Library()

@register.simple_tag(name="totalpost")
def function():
    post_count = Post.objects.filter(status=1).count()
    return post_count

@register.simple_tag()
def posts():
    posts = Post.objects.filter(status=1)
    return posts
    