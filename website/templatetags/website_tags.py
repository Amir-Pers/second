from django import template
from blog.models import Post, Category

register = template.Library()

@register.inclusion_tag('website/recent_post.html')
def recent_post(arg=3):
    posts = Post.objects.filter(status=1).order_by('-published_date')
    context = {'posts' : posts[:arg]}
    return context



@register.simple_tag()
def snippets(value:str):
    return value[:50] + "..."