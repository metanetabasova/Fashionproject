from django.shortcuts import render, get_object_or_404
from .models import Post, Category
from django.db.models import Q

# Ana səhifə - Yalnız 4 kateqoriya kartı
def home_view(request):
    categories = Category.objects.all()
    return render(request, 'index.html', {'categories': categories})

# Bütün postlar səhifəsi
def all_posts_view(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'all_posts.html', {'posts': posts})

# Kateqoriyaya basanda açılan səhifə (məs: Yaz kolleksiyası)
def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug)
    posts = category.posts.all()
    return render(request, 'category_detail.html', {'category': category, 'posts': posts})

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'post_detail.html', {'post': post})


def search_view(request):
    query = request.GET.get('q') # Yazılan sözü götürürük
    results = []
    if query:
        # Həm başlığında (title), həm də mətnində (description) axtarırıq
        results = Post.objects.filter(
            Q(title__icontains=query) | Q(description__icontains=query)
        )
    return render(request, 'search_results.html', {'results': results, 'query': query})