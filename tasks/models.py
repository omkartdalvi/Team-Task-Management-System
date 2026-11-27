from django.db import models
class Task(models.Model):
    STATUS_CHOICES = [
        ("Pending", "Pending"), ("In Progress", "In Progress"), ("Completed", "Completed")
    ]
    PRIORITY_CHOICES = [("Low", "Low"), ("Medium", "Medium"), ("High", "High")]
    title = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    assigned_to = models.CharField(max_length=100, blank=True)
    due_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Pending")
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default="Medium")
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.title
