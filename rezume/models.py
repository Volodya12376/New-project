from django.db import models


class Rezume(models.Model):
    name = models.CharField("ПІБ", max_length=200)
    age = models.PositiveSmallIntegerField("Вік")
    email = models.EmailField("Email", max_length=250)
    profesion = models.CharField("Професія", max_length=50)
    geo = models.CharField("Країна і місто", max_length=100)
    experience = models.TextField("Досвід роботи", max_length=500)
    description = models.TextField("Опис", max_length=1000)
    education = models.CharField("Освіта", max_length=50)

    class Meta:
        verbose_name = "Резюме"
        verbose_name_plural = "Список резюме"

    def __str__(self):
        return self.name
