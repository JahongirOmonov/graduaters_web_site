from django.contrib import admin
from .models import News, Category, Contacts

# 1-usul
# admin.site.register(News)
# admin.site.register(Category)

# 2-usul
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["id","name"]


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ["title", "slug", "created_at", "status", "category"]
    list_filter = ["title", "created_at", "status"]
    prepopulated_fields = {"slug":("title",)}
    search_fields = ["title"]


admin.site.register(Contacts)


    
