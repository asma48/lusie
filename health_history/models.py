from django.db import models


class Condition(models.Model):

    CHOICES = [('current', 'Current'),
               ('resolved', 'Resolved'),]


    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    diagnosis_date = models.DateField()
    notes = models.TextField(null=True, blank=True)
    current_or_resolved = models.CharField(max_length=10, choices= CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)



class Medication(models.Model):

    FEQ_CHOICES=[
        ('once daily','Once Daily'),
        ('twice daily','Twice Daily'),
        ('thrice daily','Thrice Daily'),
    ]
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    dosage = models.CharField(max_length=20)
    frequency = models.CharField(max_length=20, choices=FEQ_CHOICES)
    start_date = models.DateField(null = True, blank=True)
    notes =  models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)




class Allergy(models.Model):

    SEVERITY_CHOICES=[
        ('mild','Mild'),
        ('moderate','Moderate'),
        ('severe','Severe'),
    ]
    id = models.AutoField(primary_key=True)
    substance = models.CharField(max_length=100)
    reaction = models.CharField(max_length=100)
    severity = models.CharField(max_length=20, choices=SEVERITY_CHOICES)
    notes =models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
