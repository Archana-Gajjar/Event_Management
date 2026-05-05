from rest_framework.decorators import api_view
from rest_framework.response import Response
from api.models import Feedback
from api.serializers.feedback_serializer import FeedbackSerializer


@api_view(['GET', 'POST'])
def feedbacks(request):

    if request.method == 'GET':
        feedbacks = Feedback.objects.all()
        return Response(FeedbackSerializer(feedbacks, many=True).data)

    elif request.method == 'POST':
        serializer = FeedbackSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)