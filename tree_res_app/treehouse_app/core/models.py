from django.db import models

# Create your models here.
class Restaurant(models.Model):
    name = models.CharField(max_length=150)
    description = models.TextField()
    rating = models.DecimalField(max_digits=2, decimal_places=1, default=0.0)
    review_count = models.PositiveIntegerField(default=0)
    price_range = models.CharField(max_length=10, default="$$")

    address = models.CharField(max_length=255)
    plus_code = models.CharField(max_length=50, blank=True)
    phone = models.CharField(max_length=20)

    open_time = models.TimeField()
    close_time = models.TimeField()

    dine_in = models.BooleanField(default=True)
    takeaway = models.BooleanField(default=True)
    no_contact_delivery = models.BooleanField(default=True)

    instagram_url = models.URLField(blank=True)
    order_url = models.URLField(blank=True)  # Bolt Food link
    google_maps_url = models.URLField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name