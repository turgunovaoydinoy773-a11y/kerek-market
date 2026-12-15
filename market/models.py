
from django.db import models
from django.contrib.auth.models import User


class Product(models.Model):

    CATEGORY_CHOICES = [
        ('Электроника', 'Электроника'),
        ('Кийим', 'Кийим'),
        ('Үй буюмдары', 'Үй буюмдары'),
        ('Аксессуарлар', 'Аксессуарлар'),
        ('Бекер буюмдар', 'Бекер буюмдар'),
        ('Башка', 'Башка'),
    ]

    seller = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    name = models.CharField(max_length=200)

    image = models.ImageField(
        upload_to='products/'
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES
    )

    phone = models.CharField(max_length=20)

    address = models.CharField(
        max_length=255,
        verbose_name="Дареги"
    )

    description = models.TextField(blank=True)

    is_sold = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
