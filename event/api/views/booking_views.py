from rest_framework.decorators import api_view
from rest_framework.response import Response
from api.models import Booking
from api.serializers.booking_serializer import BookingSerializer


@api_view(['GET', 'POST'])
def bookings(request):

    if request.method == 'GET':
        bookings = Booking.objects.all()
        return Response(BookingSerializer(bookings, many=True).data)

    elif request.method == 'POST':
        serializer = BookingSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)


@api_view(['GET', 'DELETE'])
def booking_detail(request, id):

    booking = Booking.objects.get(id=id)

    if request.method == 'GET':
        return Response(BookingSerializer(booking).data)

    elif request.method == 'DELETE':
        booking.delete()
        return Response({'message': 'Cancelled'})