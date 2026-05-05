from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from api.models import Event
from api.serializers.event_serializer import EventSerializer
from django.contrib.auth.models import User


@api_view(['GET', 'POST'])
def events(request):

    # ✅ GET all events
    if request.method == 'GET':
        events = Event.objects.all()
        serializer = EventSerializer(events, many=True)
        return Response(serializer.data)

    # ✅ POST create event
    elif request.method == 'POST':
        serializer = EventSerializer(data=request.data)

        if serializer.is_valid():

            # 🔥 get any existing user (temporary fix)
            user = User.objects.first()

            if not user:
                return Response(
                    {'error': 'No users found. Please create a user first.'},
                    status=status.HTTP_400_BAD_REQUEST
                )

            serializer.save(created_by=User.objects.first())

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ✅ GET single + PUT update + DELETE
@api_view(['GET', 'PUT', 'DELETE'])
def event_detail(request, id):

    try:
        event = Event.objects.get(id=id)
    except Event.DoesNotExist:
        return Response(
            {'error': 'Event not found'},
            status=status.HTTP_404_NOT_FOUND
        )

    # ✅ GET single event
    if request.method == 'GET':
        serializer = EventSerializer(event)
        return Response(serializer.data)

    # ✅ UPDATE event
    elif request.method == 'PUT':
        serializer = EventSerializer(event, data=request.data)

        if serializer.is_valid():

            # 🔥 keep original created_by (important)
            serializer.save(created_by=event.created_by)

            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # ✅ DELETE event
    elif request.method == 'DELETE':
        event.delete()
        return Response(
            {'message': 'Event deleted successfully'},
            status=status.HTTP_204_NO_CONTENT
        )