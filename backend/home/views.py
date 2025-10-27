from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Contact
from .serializers import ContactSerializer
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import DemoBooking
from .models import UserPayment
from .serializers import UserPaymentSerializer

#payment code *****************************************************************
@api_view(['POST'])
def save_payment(request):
    serializer = UserPaymentSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "Payment data saved successfully!"}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def get_payments(request):
    payments = UserPayment.objects.all().order_by('-created_at')
    serializer = UserPaymentSerializer(payments, many=True)
    return Response(serializer.data)


#contact code **************************************************************************************

@api_view(['POST'])
def contact_us(request):
    serializer = ContactSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "Thank you! We received your message."}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


#book demo code *******************************************************************************
@csrf_exempt
def book_demo(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)

            DemoBooking.objects.create(
                name=data.get('name'),
                email=data.get('email'),
                phone=data.get('phone'),
                course=data.get('course'),
                preferred_time=data.get('preferredTime'),
                message=data.get('message', '')
            )

            return JsonResponse({'success': True, 'message': 'Demo booked successfully!'})
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)}, status=400)

    return JsonResponse({'error': 'Invalid request method'}, status=405)

