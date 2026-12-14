from django.db import models

class Category(models.Model):
    name = models.CharField("Назва категоріі", max_length=120)
    slug = models.SlugField("URL-слаг", max_length=140, unique=True)
    description = models.TextField("Описание", blank=True)
    time_hint = models.CharField(
        "Время подачи / подпись",
        max_length=50,
        blank=True,
        help_text="Например: 11:00 - 14:00 или Только за 1 час",
    )
    order = models.PositiveIntegerField("Порядок сортировки", default=0)
    is_active = models.BooleanField("Активна", default=True)

    class Meta:
        verbose_name = "Категорія"
        verbose_name_plural = "Категорія"
        ordering = ["order", "name"]

    def __str__(self):
        return self.name

class Dish(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="dishes",
        verbose_name="Категория",
    )
    name = models.CharField("Название блюда", max_length=160)
    description = models.TextField("Состав / описание", blank=True)
    price = models.DecimalField("Цена (грн)", max_digits=8, decimal_places=2)
    weight = models.CharField("Вес / объём", max_length=40, blank=True)
    image = models.ImageField(
        "Фотография",
        upload_to="dishes/",
        blank=True,
        null=True,
    )
    is_available = models.BooleanField("В наличии", default=True)
    is_featured = models.BooleanField("Рекомендуемое", default=False)
    created_at = models.DateTimeField("Добавлено", auto_now_add=True)

    class Meta:
        verbose_name = "Блюдо"
        verbose_name_plural = "Блюда"
        ordering = ["category__order", "name"]

    def __str__(self):
        return f"{self.name} ({self.price} грн)"