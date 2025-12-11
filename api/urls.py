from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    RoomViewSet, RegisterView,
    create_reservation, my_reservations,
    room_reviews, toggle_favorite, my_favorites,
    GalleryViewSet
)
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

router = DefaultRouter()
router.register(r'rooms', RoomViewSet, basename='rooms')
router.register(r'gallery', GalleryViewSet, basename='gallery')

urlpatterns = [
    path('', include(router.urls)),

    # auth
    path('auth/register/', RegisterView.as_view(), name='register'),
    path('auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # reservations
    path('reservations/', create_reservation, name='create_reservation'),  # POST
    path('reservations/my/', my_reservations, name='my_reservations'),    # GET

    # reviews
    path('rooms/<int:room_id>/reviews/', room_reviews, name='room_reviews'),

    # favorites
    path('rooms/<int:room_id>/favorite/', toggle_favorite, name='toggle_favorite'),
    path('favorites/', my_favorites, name='my_favorites'),
]
