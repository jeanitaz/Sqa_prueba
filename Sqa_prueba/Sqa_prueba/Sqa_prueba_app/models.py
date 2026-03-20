from django.db import models

class RandomUser(models.Model):
    uuid = models.CharField(max_length=100, unique=True, verbose_name="ID del Sistema (UUID)")
    first_name = models.CharField(max_length=100, verbose_name="Nombre")
    last_name = models.CharField(max_length=100, verbose_name="Apellido")
    email = models.EmailField(verbose_name="Correo Electrónico")
    age = models.IntegerField(verbose_name="Edad")
    picture_large = models.URLField(max_length=500, verbose_name="Foto (Grande)")
    picture_thumbnail = models.URLField(max_length=500, verbose_name="Foto (Miniatura)")
    country = models.CharField(max_length=100, verbose_name="País")
    city = models.CharField(max_length=100, verbose_name="Ciudad")
    latitude = models.CharField(max_length=50, verbose_name="Latitud")
    longitude = models.CharField(max_length=50, verbose_name="Longitud")
    timezone = models.CharField(max_length=100, verbose_name="Zona Horaria")
    registered_age = models.IntegerField(verbose_name="Años de Antigüedad")
    cellphone = models.CharField(max_length=50, verbose_name="Teléfono Móvil")

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.country})"