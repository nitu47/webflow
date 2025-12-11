from rest_framework import viewsets, status, generics, filters
from rest_framework.decorators import api_view, action, permission_classes
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from django_filters.rest_framework import DjangoFilterBackend

from .models import Room, Reservation, Review, Favorite, GalleryImage
from .serializers import (
    RoomSerializer, ReservationSerializer,
    ReviewSerializer, FavoriteSerializer, SimpleFavoriteSerializer,
    RegisterSerializer, UserSerializer, GalleryImageSerializer
)
from .permissions import IsAdminOrReadOnly
from django.contrib.auth.models import User

# Rooms
class RoomViewSet(viewsets.ModelViewSet):
    queryset = Room.objects.all().order_by('-created_at')
    serializer_class = RoomSerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['location']  # allows ?location=Kathmandu
    search_fields = ['name', 'location', 'description']
    ordering_fields = ['price', 'created_at']

    # optional: /api/rooms/popular/ or extra actions
    @action(detail=False, methods=['get'])
    def popular(self, request):
        # simple popularity = most favorited or most reviews - example uses most reviews
        rooms = Room.objects.all()
        # naive popularity by number of reviews
        rooms = sorted(rooms, key=lambda r: r.reviews.count(), reverse=True)
        serializer = self.get_serializer(rooms, many=True)
        return Response(serializer.data)


# Registration view
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = []
    serializer_class = RegisterSerializer


# Reservations
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_reservation(request):
    data = request.data.copy()
    # expect data: room, check_in, check_out, guests
    data['user'] = request.user.id
    serializer = ReservationSerializer(data=data)
    if serializer.is_valid():
        serializer.save(user=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def my_reservations(request):
    qs = Reservation.objects.filter(user=request.user).order_by('-created_at')
    serializer = ReservationSerializer(qs, many=True)
    return Response(serializer.data)


# Reviews
@api_view(['GET', 'POST'])
def room_reviews(request, room_id):
    room = get_object_or_404(Room, id=room_id)
    if request.method == 'GET':
        qs = Review.objects.filter(room=room).order_by('-created_at')
        serializer = ReviewSerializer(qs, many=True)
        return Response(serializer.data)
    # POST
    if not request.user or not request.user.is_authenticated:
        return Response({'detail': 'Authentication required'}, status=status.HTTP_401_UNAUTHORIZED)
    data = request.data.copy()
    data['room'] = room.id
    serializer = ReviewSerializer(data=data)
    if serializer.is_valid():
        serializer.save(user=request.user, room=room)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Favorites toggle
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def toggle_favorite(request, room_id):
    room = get_object_or_404(Room, id=room_id)
    fav, created = Favorite.objects.get_or_create(user=request.user, room=room)
    if not created:
        fav.delete()
        return Response({'message': 'Removed from favorites'})
    serializer = SimpleFavoriteSerializer(fav)
    return Response(serializer.data, status=status.HTTP_201_CREATED)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def my_favorites(request):
    qs = Favorite.objects.filter(user=request.user).select_related('room').order_by('-created_at')
    serializer = FavoriteSerializer(qs, many=True)
    return Response(serializer.data)


# Gallery
class GalleryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = GalleryImage.objects.all().order_by('-created_at')
    serializer_class = GalleryImageSerializer
    permission_classes = [IsAdminOrReadOnly]
