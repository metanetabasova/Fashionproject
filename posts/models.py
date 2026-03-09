from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Kateqoriya Adı")
    slug = models.SlugField(unique=True) # URL üçün (məs: yaz-kolleksiyasi)

    class Meta:
        verbose_name = "Kateqoriya"
        verbose_name_plural = "Kateqoriyalar"

    def __str__(self):
        return self.name

class Post(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='posts', verbose_name="Kateqoriya")
    title = models.CharField(max_length=200, verbose_name="Başlıq")
    image = models.ImageField(upload_to='post_images/', verbose_name="Şəkil")
    description = models.TextField(verbose_name="Təsvir")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title