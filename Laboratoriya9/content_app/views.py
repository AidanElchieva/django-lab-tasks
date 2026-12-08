import json
from pathlib import Path
from django.conf import settings
from django.shortcuts import render
from .models import News


def home(request):
    news_list = News.objects.filter(is_active=True).order_by('-created_at')

    json_file = Path(settings.BASE_DIR) / 'data' / 'site_data.json'

    with open(json_file, 'r', encoding='utf-8') as file:
        site_data = json.load(file)

    context = {
        'news_list': news_list,
        'site_data': site_data,
    }

    return render(request, 'content_app/home.html', context)