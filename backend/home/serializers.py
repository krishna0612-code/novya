from rest_framework import serializers
from .models import Contact
from .models import UserPayment

class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = '__all__'


#payment ***************************************************
from .models import UserPayment

class UserPaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserPayment
        fields = '__all__'
