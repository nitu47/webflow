from django.contrib import admin
from .models import Room, Reservation, Review, Favorite, GalleryImage

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ('id','name','location','price','created_at')
    search_fields = ('name','location')

@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ('id','user','room','check_in','check_out','guests','created_at')

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('id','user','room','rating','created_at')

@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ('id','user','room','created_at')

@admin.register(GalleryImage)
class GalleryAdmin(admin.ModelAdmin):
    list_display = ('id','title','created_at')
