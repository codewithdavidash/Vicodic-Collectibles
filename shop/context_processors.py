# store/context_processors.py
from django.conf import settings

def business_info(request):
    return {
        'WHATSAPP_NUMBER': settings.WHATSAPP_NUMBER,
        'BUSINESS_EMAIL': settings.BUSINESS_EMAIL,
        'BUSINESS_LOCATION': settings.BUSINESS_LOCATION,
    }