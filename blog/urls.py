from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    path('', views.home, name='home'),
    path('blog/<slug:slug>/', views.detail, name='detail'),
    # API
    path('api/blogs/', views.BlogPostListAPI.as_view(), name='api-list'),
    path('api/blogs/<slug:slug>/', views.BlogPostDetailAPI.as_view(), name='api-detail'),
]
