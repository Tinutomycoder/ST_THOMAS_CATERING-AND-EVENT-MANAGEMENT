from django.db import models

# Create your models here.
# bookings/models.py
from django.db import models
from django.contrib.auth.models import User

class EventType(models.Model):
    name = models.CharField(max_length=80)

    def __str__(self):
        return self.name

class MenuItem(models.Model):
    name = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    price_per_person = models.DecimalField(max_digits=8, decimal_places=2)
    available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} — ₹{self.price_per_person}"

class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    event_type = models.ForeignKey(EventType, on_delete=models.SET_NULL, null=True)
    menu_items = models.ManyToManyField(MenuItem)
    num_guests = models.PositiveIntegerField()
    event_date = models.DateField()
    notes = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def total_cost(self):
        per_person = sum(item.price_per_person for item in self.menu_items.all())
        return per_person * self.num_guests

    def __str__(self):
        return f"Booking #{self.pk} by {self.user.username}"
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Booking Request'
        verbose_name_plural = 'Booking Requests'
