from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify

class Customer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='customer')
    phone = models.CharField('Телефон', max_length=20, blank=True)
    address = models.TextField('Адрес доставки', blank=True)
    class Meta:
        verbose_name = 'Покупатель'
        verbose_name_plural = 'Покупатели'
    def __str__(self):
        return self.user.username

class Category(models.Model):
    """Жанр книги"""
    name = models.CharField('Название', max_length=100, unique=True)
    description = models.TextField('Описание', blank=True)
    slug = models.SlugField('URL', max_length=100, unique=True)
    class Meta:
        verbose_name = 'Жанр'
        verbose_name_plural = 'Жанры'
    def __str__(self):
        return self.name

class Publisher(models.Model):
    """Писатель (автор)"""
    name = models.CharField('Имя', max_length=200)
    country = models.CharField('Страна', max_length=100, blank=True)
    founded_year = models.IntegerField('Год рождения', null=True, blank=True)
    class Meta:
        verbose_name = 'Писатель'
        verbose_name_plural = 'Писатели'
    def __str__(self):
        return self.name

class Game(models.Model):
    """Книга"""
    name = models.CharField('Название', max_length=200)
    slug = models.SlugField('URL', max_length=200, unique=True)
    description = models.TextField('Описание')
    price = models.DecimalField('Цена', max_digits=8, decimal_places=2)
    stock = models.IntegerField('Количество на складе', default=0)
    pages = models.IntegerField('Страниц', default=0)
    publication_year = models.IntegerField('Год издания', null=True, blank=True)
    image = models.ImageField('Изображение', upload_to='books/', blank=True, null=True)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, verbose_name='Жанр', related_name='books')
    publisher = models.ForeignKey(Publisher, on_delete=models.PROTECT, verbose_name='Писатель', related_name='books')
    created_at = models.DateTimeField('Дата добавления', auto_now_add=True)

    class Meta:
        verbose_name = 'Книга'
        verbose_name_plural = 'Книги'

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
