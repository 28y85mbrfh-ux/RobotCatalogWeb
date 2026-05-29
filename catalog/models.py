from django.db import models


class Manufacturer(models.Model):
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=80)
    founded_year = models.PositiveIntegerField()
    website = models.URLField(blank=True)
    description = models.TextField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Category(models.Model):
    name = models.CharField(max_length=80)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Robot(models.Model):
    class RobotType(models.TextChoices):
        INDUSTRIAL = "industrial", "Industrial"
        SERVICE = "service", "Service"
        EDUCATIONAL = "educational", "Educational"
        MEDICAL = "medical", "Medical"
        RESEARCH = "research", "Research"

    name = models.CharField(max_length=120)
    slug = models.SlugField(unique=True)
    manufacturer = models.ForeignKey(
        Manufacturer,
        on_delete=models.CASCADE,
        related_name="robots",
    )
    categories = models.ManyToManyField(Category, related_name="robots")
    robot_type = models.CharField(max_length=20, choices=RobotType.choices)
    short_description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    release_date = models.DateField()
    is_available = models.BooleanField(default=True)
    preview_image_url = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class RobotProfile(models.Model):
    class AutonomyLevel(models.TextChoices):
        MANUAL = "manual", "Manual"
        SEMI_AUTONOMOUS = "semi_autonomous", "Semi-autonomous"
        AUTONOMOUS = "autonomous", "Autonomous"

    robot = models.OneToOneField(
        Robot,
        on_delete=models.CASCADE,
        related_name="profile",
    )
    weight_kg = models.DecimalField(max_digits=6, decimal_places=2)
    height_cm = models.DecimalField(max_digits=6, decimal_places=2)
    battery_life_hours = models.DecimalField(max_digits=5, decimal_places=2)
    ai_enabled = models.BooleanField(default=True)
    autonomy_level = models.CharField(
        max_length=20,
        choices=AutonomyLevel.choices,
    )
    technical_notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.robot.name} profile"
