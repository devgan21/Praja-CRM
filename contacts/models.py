from django.db import models

class Contact(models.Model):
    name = models.CharField(max_length=100)
    gender = models.CharField(max_length=20, blank=True)
    designation = models.CharField(max_length=150, blank=True)

    state = models.CharField(max_length=100, blank=True)
    city = models.CharField(max_length=100, blank=True)

    ward_name = models.CharField(max_length=100, blank=True)
    ward_number = models.CharField(max_length=20, blank=True)

    special_position = models.CharField(max_length=150, blank=True)
    political_party = models.CharField(max_length=100, blank=True)

    contact_number = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)

    praja_member = models.CharField(max_length=50, blank=True)
    fellow = models.CharField(max_length=100, blank=True)

    meeting_mode = models.CharField(max_length=50, blank=True)

    meeting_date = models.DateField(null=True, blank=True)

    minutes = models.TextField(blank=True)

    def __str__(self):
        return self.name