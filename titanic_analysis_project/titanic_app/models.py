from django.db import models

class Passenger(models.Model):
    SURVIVED_CHOICES = [(0, 'Non'), (1, 'Oui')]
    SEX_CHOICES = [('male', 'Homme'), ('female', 'Femme')]
    CLASS_CHOICES = [(1, 'Première'), (2, 'Deuxième'), (3, 'Troisième')]
    EMBARKED_CHOICES = [('C', 'Cherbourg'), ('Q', 'Queenstown'), ('S', 'Southampton')]
    
    passenger_id = models.IntegerField(primary_key=True)
    survived = models.IntegerField(choices=SURVIVED_CHOICES)
    pclass = models.IntegerField(choices=CLASS_CHOICES, verbose_name="Classe")
    name = models.CharField(max_length=255)
    sex = models.CharField(max_length=10, choices=SEX_CHOICES)
    age = models.FloatField(null=True, blank=True)
    sibsp = models.IntegerField(verbose_name="Frères/Soeurs à bord")
    parch = models.IntegerField(verbose_name="Parents/Enfants à bord")
    ticket = models.CharField(max_length=50)
    fare = models.FloatField(verbose_name="Prix du billet")
    cabin = models.CharField(max_length=30, null=True, blank=True)
    embarked = models.CharField(max_length=1, choices=EMBARKED_CHOICES, verbose_name="Port d'embarquement")
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = "Passager"
        verbose_name_plural = "Passagers"