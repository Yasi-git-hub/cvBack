from django.contrib import admin
from post.models import Post,Category
# from django_summernote.admin import SummernoteModelAdmin

# Register your models here.
#admin.ModelAdmin
#SummernoteModelAdmin
class PostAdmin(admin.ModelAdmin):
    list_display=('title','status','created_date')
    summernote_fields=('content',)
admin.site.register(Post,PostAdmin)
admin.site.register(Category)