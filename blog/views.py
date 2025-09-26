from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import BlogPost

from rest_framework import generics
from .serializers import BlogPostListSerializer, BlogPostDetailSerializer


def home(request):
    qs = BlogPost.objects.all()
    query = request.GET.get('q')
    tag = request.GET.get('tag')
    if query:
        qs = qs.filter(title__icontains=query)
    if tag:
        qs = qs.filter(tags__icontains=tag)
    # simple pagination for template view
    page = int(request.GET.get('page', 1))
    page_size = 10
    start = (page - 1) * page_size
    end = start + page_size
    context = {
        'posts': qs[start:end],
        'query': query or '',
        'tag': tag or '',
    }
    return render(request, 'home.html', context)


def detail(request, slug):
    post = get_object_or_404(BlogPost, slug=slug)
    return render(request, 'detail.html', {'post': post})


class BlogPostListAPI(generics.ListAPIView):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostListSerializer
    lookup_field = 'slug'


class BlogPostDetailAPI(generics.RetrieveAPIView):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostDetailSerializer
    lookup_field = 'slug'
