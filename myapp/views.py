from django.shortcuts import render
from .serializers import FoodSerializer,CategorySerializer
from .models import Food,Category
from rest_framework.response import Response
from rest_framework.decorators import api_view
# Create your views here.

@api_view(["GET"])
def all_food(request):
    food_data = Food.objects.all()
    food_serializer_obj = FoodSerializer(food_data, many=True)
    food_json_data = food_serializer_obj.data
    return Response(food_json_data)
