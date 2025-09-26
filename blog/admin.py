from django.contrib import admin
from .models import BlogPost


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'publish_date')
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ('title', 'short_description', 'content', 'tags')
