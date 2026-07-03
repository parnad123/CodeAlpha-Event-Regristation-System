from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Event, Registration

class EventSerializer(serializers.ModelSerializer):
    available_slots = serializers.SerializerMethodField()

    class Meta:
        model = Event
        fields = ['id', 'title', 'description', 'date', 'location', 'capacity', 'available_slots']

    def get_available_slots(self, obj):
        current_registrations = obj.registrations.count()
        return max(0, obj.capacity - current_registrations)

class RegistrationSerializer(serializers.ModelSerializer):
    event_details = EventSerializer(source='event', read_only=True)
    user = serializers.ReadOnlyField(source='user.username')

    class Meta:
        model = Registration
        fields = ['id', 'user', 'event', 'registered_at', 'event_details']

    def validate(self, data):
        event = data['event']
        # Check if event is already full
        if event.registrations.count() >= event.capacity:
            raise serializers.ValidationError("This event is already full.")
        return data