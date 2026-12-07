
from django.db import models


class Plant(models.Model):

    name_en = models.CharField(max_length=100)
    name_mr = models.CharField(max_length=100)

    scientific_name = models.CharField(max_length=150)
    family = models.CharField(max_length=100, blank=True)

    description_en = models.TextField(blank=True)
    description_mr = models.TextField(blank=True)

    traditional_uses_en = models.TextField(blank=True)
    traditional_uses_mr = models.TextField(blank=True)

    parts_used_en = models.TextField(blank=True)
    parts_used_mr = models.TextField(blank=True)

    preparation_en = models.TextField(blank=True)
    preparation_mr = models.TextField(blank=True)

    maharashtra_distribution_en = models.TextField(blank=True)
    maharashtra_distribution_mr = models.TextField(blank=True)

    habitat_en = models.TextField(blank=True)
    habitat_mr = models.TextField(blank=True)

    precautions_en = models.TextField(blank=True)
    precautions_mr = models.TextField(blank=True)

    image = models.ImageField(
        upload_to='plants/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name_en
