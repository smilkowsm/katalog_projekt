from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Media(models.Model):
    tytul = models.CharField(max_length=50)
    gatunek = models.CharField(max_length=50)
    rok = models.PositiveIntegerField()
    ocena = models.IntegerField(null=True, blank=True, validators=[MinValueValidator(1), MaxValueValidator(10)])

    class Meta:
        abstract = True

    def __str__(self):
        return self.tytul
    
class Gra(Media):
    studio = models.CharField(max_length=50)


class Film(Media):
    rezyser = models.CharField(max_length=50)


class Ksiazka(Media):
    autor = models.CharField(max_length=50)
    wydawnictwo = models.CharField(max_length=50)