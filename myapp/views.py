from django.shortcuts import render
from .serializers import FoodSerializer,CategorySerializer
from .models import Food,Category
from rest_framework.response import Response
from rest_framework.decorators import api_view
# Create your views here.

@api_view(["GET"])
def all_category(request):
    category_data=Category.objects.all()
    category_serializer_obj = CategorySerializer(category_data, many=True)
    category_json_data = category_serializer_obj.data
    return Response(category_json_data)

@api_view(["POST"])
def add_category(request):
    CategorySerializer_obj = CategorySerializer(data=request.data)
    if CategorySerializer_obj.is_valid():
        CategorySerializer_obj.save()
        return Response("category saved")
    return Response(CategorySerializer_obj.errors)

@api_view(["DELETE"])
def delete_category(request, id):
    category_obj = Category.objects.get(id=id)
    category_obj.delete()
    return Response("category deleted")

@api_view(["PUT"])
def update_category(request, id):
    category_obj = Category.objects.get(id=id)
    CategorySerializer_obj = CategorySerializer(
        data=request.data, instance=category_obj, partial=True
    )
    if CategorySerializer_obj.is_valid():
        CategorySerializer_obj.save()
        return Response("food updated")
    return Response(CategorySerializer_obj.errors)

@api_view(["GET"])
def all_food(request):
    food_data = Food.objects.all()
    food_serializer_obj = FoodSerializer(food_data, many=True)
    food_json_data = food_serializer_obj.data
    return Response(food_json_data)

@api_view(["POST"])
def add_food(request):
    FoodSerializer_obj = FoodSerializer(data=request.data)
    if FoodSerializer_obj.is_valid():
        FoodSerializer_obj.save()
        return Response("food saved")
    return Response(FoodSerializer_obj.errors)

@api_view(["DELETE"])
def delete_food(request, id):
    food_obj = Food.objects.get(id=id)
    food_obj.delete()
    return Response("food deleted")

@api_view(["PUT"])
def update_food(request, id):
    food_obj = Food.objects.get(id=id)
    FoodSerializer_obj = FoodSerializer(
        data=request.data, instance=food_obj, partial=True
    )
    if FoodSerializer_obj.is_valid():
        FoodSerializer_obj.save()
        return Response("food updated")
    return Response(FoodSerializer_obj.errors)

@api_view(["GET"])
def single_food(request, id):
    food_data = Food.objects.get(id=id)
    food_serializer_obj = FoodSerializer(food_data, many=False)
    food_json_data = food_serializer_obj.data
    return Response(food_json_data)

