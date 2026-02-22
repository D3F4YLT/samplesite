from django.core import validators
from django.core.exceptions import ValidationError
from django.db import models


def validate_even(val):
    if val % 2 != 0:
        raise ValidationError('Even number must be an even number.')


class MinMaxValueValidator:
    def __init__(self, min_value, max_value):
        self.min_value = min_value
        self.max_value = max_value

    def __call__(self, val):
        if val < self.min_value or val > self.max_value:
            raise ValidationError('Value must be between {min} and {max}.',
                                  code='invalid',
                                  params={'min': self.min_value, 'max': self.max_value})



class Rubric(models.Model):
    name = models.CharField(
        max_length=20,
        db_index=True,
        verbose_name="Название",
        )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Рубрика',
        verbose_name_plural = 'Рубрики'
        ordering = ['name']


class Bb(models.Model):
    # KINDS = (
    #     ('b', 'куплю'),
    #     ('s', 'продам'),
    #     ('c', 'обменяю'),
    # )

    KINDS = (
        ('купля-продажа', (
            ('b', 'куплю'),
            ('s', 'продам'),
        )),
        ('обен', (
            ('c', 'обменяю'),
        ))
    )

    kind = models.CharField(
        max_length=1,
        choices=KINDS,
        default='s',
        verbose_name='Тип объявления'
    )

    title = models.CharField(
        max_length=50,
        verbose_name='Товар',
        validators=[
            validators.RegexValidator(regex='^.{4,}$'),
        ],
        error_messages={'invalid': 'error content'}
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
        verbose_name='Цена',
        validators=[validate_even],
    )

    published = models.DateTimeField(
        auto_now_add=True,
        db_index=True,
        verbose_name='Опубликовано'
    )

    rubric = models.ForeignKey(
        'Rubric',
        null=True,
        on_delete=models.PROTECT,
        verbose_name='Рубрика',
        # related_name='entries',
    )

    def title_and_price(self):
        if self.price:
            return f'{self.title} ({self.price:.2f})'

    title_and_price.short_description = 'Название и цена'


    def clean(self):
        errors = {}
        if not self.content:
            errors['content'] = ValidationError('укажите описание')

        if self.price and self.price < 0:
            errors['price'] = ValidationError('Укажите неотрицательное значение цены')

        if errors:
            raise ValidationError(errors)


    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Обьявление'
        verbose_name_plural = 'Обьявления'
        ordering = ['-published', 'title']
        # get_latest_by = ['edited', 'published']
