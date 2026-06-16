from django.db import models

class Cliente(models.Model):
    codigo = models.CharField(verbose_name= 'Código', max_length=50, unique=True)
    nombres = models.CharField(verbose_name= 'Nombres', max_length=100)
    apellidos = models.CharField(verbose_name= 'Apellidos', max_length=100)
    genero = models.CharField(verbose_name= 'Genero', max_length=50)
    nacionalidad = models.CharField(verbose_name= 'Nacionalidad', max_length=100)
    telefono = models.IntegerField(verbose_name= 'Telefono')

    class Meta:
        verbose_name_plural = 'Cliente'

    def __str__(self):
        return f"{self.codigo} - {self.nombres} - {self.apellidos} - {self.nacionalidad} - {self.telefono}"

# Create your models here.
