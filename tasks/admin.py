from django.contrib import admin
from .models import Task

@admin.register(Task)
class Taskadmin(admin.ModelAdmin):
    list_display = ('id' , 'title' , 'priority' , 'completed' , 'created_at')
    list_filter = ('priority' , 'completed' , 'created_at')
    search_fields = ('title',)
