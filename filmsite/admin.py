from django.contrib import admin
from filmsite.models import *

# Register your models here.

admin.site.register(Movie)
admin.site.register(User)
admin.site.register(Collection)
admin.site.register(Review)

