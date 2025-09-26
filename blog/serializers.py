from rest_framework import serializers
from .models import BlogPost


class BlogPostListSerializer(serializers.ModelSerializer):
    class Meta:
        model = BlogPost
        fields = ('title', 'slug', 'short_description', 'publish_date')


class BlogPostDetailSerializer(serializers.ModelSerializer):
    tags = serializers.SerializerMethodField()

    class Meta:
        model = BlogPost
        fields = ('title', 'slug', 'short_description', 'content', 'publish_date', 'tags', 'image')

    def get_tags(self, obj):
        return obj.tag_list()
