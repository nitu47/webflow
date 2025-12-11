from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Room, Reservation, Review, Favorite, GalleryImage

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, min_length=6)
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password']

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password']
        )
        return user


class RoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = '__all__'
        read_only_fields = ['id', 'created_at']


class ReviewSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    class Meta:
        model = Review
        fields = ['id', 'user', 'room', 'rating', 'comment', 'created_at']
        read_only_fields = ['id', 'user', 'created_at', 'room']


class ReservationSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    class Meta:
        model = Reservation
        fields = ['id', 'user', 'room', 'check_in', 'check_out', 'guests', 'created_at']
        read_only_fields = ['id', 'user', 'created_at']


class FavoriteSerializer(serializers.ModelSerializer):
    room = RoomSerializer(read_only=True)
    class Meta:
        model = Favorite
        fields = ['id', 'user', 'room', 'created_at']
        read_only_fields = ['id', 'user', 'created_at']


class SimpleFavoriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = ['id', 'user', 'room', 'created_at']
        read_only_fields = ['id', 'created_at']


class GalleryImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = GalleryImage
        fields = ['id', 'title', 'image', 'created_at']
