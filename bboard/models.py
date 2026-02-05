from django.db import models

class Bb(models.Model):
    title = models.CharField(
        max_length=50,
        verbose_name='Товар'
    )
    content = models.TextField(
        null=True,
        blank=True,
        verbose_name='Описание'
    )

    price = models.DecimalField(
        null=True,
        blank=True,
        max_digits=13,
        decimal_places=2,
        verbose_name='Цена'
    )

    published = models.DateTimeField(
        auto_now_add=True,
        db_index=True,
        verbose_name='Опубликовано'
    )

    class Meta:
        verbose_name = 'Обьявление'
        verbose_name_plural = 'Обьявления'
        ordering = ['-published']
