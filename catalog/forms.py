from django import forms
from django.utils import timezone

from .models import Robot


class RobotForm(forms.ModelForm):
    class Meta:
        model = Robot
        fields = [
            "name",
            "slug",
            "manufacturer",
            "categories",
            "robot_type",
            "short_description",
            "price",
            "release_date",
            "is_available",
            "preview_image_url",
        ]
        widgets = {
            "release_date": forms.DateInput(attrs={"type": "date"}),
        }

    def clean_name(self):
        name = self.cleaned_data.get("name", "").strip()
        if not name:
            raise forms.ValidationError("Name must not be empty.")
        return name

    def clean_slug(self):
        slug = self.cleaned_data.get("slug")
        if slug and Robot.objects.filter(slug=slug).exists():
            raise forms.ValidationError("A robot with this slug already exists.")
        return slug

    def clean_price(self):
        price = self.cleaned_data.get("price")
        if price is not None and price <= 0:
            raise forms.ValidationError("Price must be greater than 0.")
        return price

    def clean_release_date(self):
        release_date = self.cleaned_data.get("release_date")
        if release_date and release_date > timezone.localdate():
            raise forms.ValidationError("Release date cannot be in the future.")
        return release_date

    def clean_categories(self):
        categories = self.cleaned_data.get("categories")
        if not categories:
            raise forms.ValidationError("Select at least one category.")
        return categories
