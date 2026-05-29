from django.contrib import admin

from .models import Category, Manufacturer, Robot, RobotProfile


admin.site.register(Manufacturer)
admin.site.register(Category)
admin.site.register(Robot)
admin.site.register(RobotProfile)
