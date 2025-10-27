from django.contrib import admin
from .models import Contact
from .models import DemoBooking
from .models import UserPayment


#payment code *********************************************************88
@admin.register(UserPayment)
class UserPaymentAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'amount', 'payment_status', 'created_at')


#contct code ****************************************************************************************8
@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'reason', 'message','created_at')
    search_fields = ('name', 'email', 'reason')
    list_filter = ('reason', 'created_at')


#demo booking code *******************************************************************
@admin.register(DemoBooking)
class DemoBookingAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'course', 'preferred_time','message', 'created_at')
    search_fields = ('name', 'email', 'phone', 'course')
    list_filter = ('course', 'preferred_time', 'created_at')
