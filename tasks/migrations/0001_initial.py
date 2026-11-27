from django.db import migrations, models
class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [migrations.CreateModel(name="Task", fields=[
        ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
        ("title", models.CharField(max_length=150)),
        ("description", models.TextField(blank=True)),
        ("assigned_to", models.CharField(blank=True, max_length=100)),
        ("due_date", models.DateField(blank=True, null=True)),
        ("status", models.CharField(choices=[("Pending", "Pending"), ("In Progress", "In Progress"), ("Completed", "Completed")], default="Pending", max_length=20)),
        ("priority", models.CharField(choices=[("Low", "Low"), ("Medium", "Medium"), ("High", "High")], default="Medium", max_length=10)),
        ("created_at", models.DateTimeField(auto_now_add=True)),
    ])]
