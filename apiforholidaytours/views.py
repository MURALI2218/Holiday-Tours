from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
from Holiday_Purchase.models import Bookings
from .serializers import BookingsSerializers
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view


# Create your views here.
@api_view(['GET', 'POST'])
def users(request):
    if request.method =='GET':

        usersbooking = Bookings.objects.all()
        # usersbooking_list = list(usersbooking.values())
        # return JsonResponse(usersbooking_list, safe=False)

        serializers = BookingsSerializers(usersbooking, many = True)
        return Response(serializers.data, status = status.HTTP_200_OK)

    if request.method == 'POST':
        serializers = BookingsSerializers(data = request.data)
        if serializers.is_valid():
            serializers.save()
            return Response(serializers.data ,status=status.HTTP_201_CREATED)


@api_view(['GET'])
def bookingdetail(request, id):
    try:
        userbooking = Bookings.objects.get(id = id)
    except Bookings .DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method =='GET':
        serializers = BookingsSerializers(userbooking)
        return Response(serializers.data, status=status.HTTP_200_OK) 