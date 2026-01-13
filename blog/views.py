from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse, JsonResponse
from blog.models import Post

def blog_view(request):
    posts = Post.objects.filter(status=True)
    context = {'posts' : posts}
    return render (request, 'blog/blog-home.html', context)

def blog_single(request):
    return render (request, 'blog/blog-single.html')

def test(request, pid):
    # post = Post.objects.get(id=pid)
    post = get_object_or_404(Post, pk=pid)
    context = {"post" : post}
    return render (request, 'test.html', context)



