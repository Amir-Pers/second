from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse, JsonResponse
from blog.models import Post

def blog_view(request, cat_name=None):
    posts = Post.objects.filter(status=True)
    if cat_name:
        posts = posts.filter(category__name=cat_name)
    context = {'posts' : posts}
    return render (request, 'blog/blog-home.html', context)

def blog_single(request, pid):
    posts = Post.objects.filter(status=1)
    post = get_object_or_404(posts, pk=pid)
    context = {"post" : post}
    return render (request, 'blog/blog-single.html', context)

def test(request):
    return render (request, 'test.html')





