from django.db import models



class Patient(models.Model):
    name = models.CharField("Pacient", max_length=100)
    illnes = models.CharField("illnes", max_length=100)
    gender_choices = [
        ("male", "male"),
        ("female", "female"),
        ("dog", "dog"),
    ]
    gender = models.CharField(max_length=50, choices=gender_choices)
    password = models.IntegerField("password")

    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return f'/backend/{self.id}/update'
    
    
    class Meta:
        verbose_name = "Patient"
        verbose_name_plural = "Patients"
    


