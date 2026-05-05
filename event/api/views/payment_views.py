from rest_framework.decorators import api_view
from rest_framework.response import Response
from api.models import Payment
from api.serializers.payment_serializer import PaymentSerializer


@api_view(['GET', 'POST'])
def payments(request):

    if request.method == 'GET':
        payments = Payment.objects.all()
        return Response(PaymentSerializer(payments, many=True).data)

    elif request.method == 'POST':
        serializer = PaymentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)