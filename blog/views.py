from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse, JsonResponse
from blog.models import Post

def blog_view(request, **kwargs):
    posts = Post.objects.filter(status=True)
    if kwargs.get('cat_name') != None:
        posts = posts.filter(category__name=kwargs['cat_name'])
    if kwargs.get('author_username') != None:
        posts = posts.filter(author__username=kwargs['author_username'])
    context = {'posts' : posts}
    return render (request, 'blog/blog-home.html', context)

def blog_single(request, pid):
    posts = Post.objects.filter(status=1)
    post = get_object_or_404(posts, pk=pid)
    context = {"post" : post}
    return render (request, 'blog/blog-single.html', context)

def test(request):
    return render (request, 'test.html')

def blog_search(request):
    posts = Post.objects.filter(status=True)
    if request.method == "GET":
        posts = posts.filter(content__contains=request.GET.get('s'))
    context = {'posts' : posts}
    return render (request, 'blog/blog-home.html', context)





