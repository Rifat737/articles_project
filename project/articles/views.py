from django.shortcuts import render, redirect, get_object_or_404
from .models import Article
from .forms import ArticleForm
from django.http import JsonResponse
from django.contrib.auth.models import User

# 1. Отображение статей (/articles)
def article_list(request):
    articles = Article.objects.all().order_by('-created_at')
    return render(request, 'articles/list.html', {'articles': articles})

# 2. Создание статьи (/articles/create)
def article_create(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST)
        if form.is_valid():
            article = form.save(commit=False)
            # Если юзер не залогинен, привяжем к первому в базе (для теста)
            article.author = request.user if request.user.is_authenticated else User.objects.first()
            article.save()
            return redirect('article_list')
    else:
        form = ArticleForm()
    return render(request, 'articles/form.html', {'form': form, 'title': 'Создать статью'})

# 3. Редактирование статьи (/articles/<id>/edit)
def article_edit(request, pk):
    article = get_object_or_404(Article, pk=pk)
    if request.method == 'POST':
        form = ArticleForm(request.POST, instance=article)
        if form.is_valid():
            form.save()
            return redirect('article_list')
    else:
        form = ArticleForm(instance=article)
    return render(request, 'articles/form.html', {'form': form, 'title': 'Редактировать статью'})

def api_articles(request):
    # Получаем все статьи из базы и превращаем их в словари
    articles = list(Article.objects.values('id', 'title', 'content', 'author__username', 'created_at'))
    # Возвращаем JSON-ответ
    return JsonResponse({'articles': articles}, json_dumps_params={'ensure_ascii': False})
