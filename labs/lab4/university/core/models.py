from django.db import models


class University(models.Model):
    """Модель для хранения информации об университетах"""
    full_name = models.CharField("Полное название", max_length=255)
    short_name = models.CharField("Сокращённое название", max_length=50)
    founded_date = models.DateField("Дата основания")

    class Meta:
        verbose_name = "Университет"
        verbose_name_plural = "Университеты"
        ordering = ['full_name']

    def __str__(self):
        return self.short_name


class Student(models.Model):
    """Модель для хранения информации о студентах"""
    full_name = models.CharField("ФИО", max_length=255)
    birth_date = models.DateField("Дата рождения")
    university = models.ForeignKey(
        University, 
        on_delete=models.CASCADE, 
        verbose_name="Университет",
        related_name='students'
    )
    enrollment_year = models.PositiveIntegerField("Год поступления")

    class Meta:
        verbose_name = "Студент"
        verbose_name_plural = "Студенты"
        ordering = ['full_name']

    def __str__(self):
        return self.full_name
