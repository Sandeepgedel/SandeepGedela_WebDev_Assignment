import os
import django


def main():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blog_project.settings')
    django.setup()
    from blog.models import BlogPost

    samples = [
        {
            'title': 'Getting started with Django',
            'short_description': 'Introductory guide to Django basics',
            'content': 'This post explains how to get started with Django...',
            'tags': 'django,web,python',
        },
        {
            'title': 'Building APIs with DRF',
            'short_description': 'How to create APIs using Django REST Framework',
            'content': 'DRF makes building APIs easy and fast...',
            'tags': 'django,api,rest',
        },
        {
            'title': 'Deploying Django apps',
            'short_description': 'Tips for deploying Django applications to production',
            'content': 'Deploying involves setting up WSGI, database, static files...',
            'tags': 'deployment,heroku,render',
        },
    ]

    created = []
    for s in samples:
        obj, created_flag = BlogPost.objects.get_or_create(title=s['title'], defaults={
            'short_description': s['short_description'],
            'content': s['content'],
            'tags': s['tags'],
        })
        created.append((obj.slug, created_flag))

    print('Sample posts status:')
    for slug, was_created in created:
        print(f" - {slug}: {'created' if was_created else 'exists'}")


if __name__ == '__main__':
    main()
