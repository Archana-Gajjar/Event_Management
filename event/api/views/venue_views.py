from rest_framework.decorators import api_view
from rest_framework.response import Response
from api.models import Venue


#  GET + POST (Create Venue)
@api_view(['GET', 'POST'])
def venues(request):
    
    # GET all venues
    if request.method == 'GET':
        venues = Venue.objects.all().values()
        return Response(venues)

    # POST create new venue
    if request.method == 'POST':
        data = request.data
        venue = Venue.objects.create(
            name=data.get('name'),
            location=data.get('location'),
            capacity=data.get('capacity')
        )
        return Response({
            'message': 'Venue created successfully',
            'id': venue.id
        })


#  UPDATE Venue
@api_view(['PUT'])
def update_venue(request, id):
    try:
        venue = Venue.objects.get(id=id)
    except Venue.DoesNotExist:
        return Response({'error': 'Venue not found'})

    venue.name = request.data.get('name', venue.name)
    venue.location = request.data.get('location', venue.location)
    venue.capacity = request.data.get('capacity', venue.capacity)
    venue.save()

    return Response({'message': 'Venue updated'})


#  DELETE Venue
@api_view(['DELETE'])
def delete_venue(request, id):
    try:
        venue = Venue.objects.get(id=id)
    except Venue.DoesNotExist:
        return Response({'error': 'Venue not found'})

    venue.delete()
    return Response({'message': 'Venue deleted'})