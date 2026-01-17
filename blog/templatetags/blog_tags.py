from django import template
from blog.models import Post, Category, Comment

register = template.Library()

# @register.simple_tag(name="totalpost")
# def function():
#     post_count = Post.objects.filter(status=1).count()
#     return post_count

# @register.simple_tag()
# def posts():
#     posts = Post.objects.filter(status=1)
#     return posts
    
@register.filter
def snippets(value, arg=50):
    return value[:arg] + "..."

@register.filter
def upper(value:str):
    return value.upper()

@register.inclusion_tag("blog/blog-popular-posts.html")
def latestposts(arg=2):
    posts = Post.objects.filter(status=1).order_by('-published_date')[:arg]
    return {'posts' : posts}

@register.inclusion_tag("blog/blog-post-categories.html")
def postcategories():
    categories = Category.objects.all()
    posts = Post.objects.filter(status=1)
    cat_dict = {}
    for cat in categories:
        cat_dict[cat] = posts.filter(category=cat).count()
    return {'cats' : cat_dict}

@register.simple_tag(name='comments_count')
def function(pid):
    count = Comment.objects.filter(post=pid, approved=True).count()
    return count


