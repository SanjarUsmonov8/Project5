from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response

# Create your views here.
@api_view(['GET'])
def product_list(request):
    products = [
        {
            "vegetable": "zucchini",
            "fruit": "dragon fruit"
        },
        {
            "tool": "hammer",
            "also": "screwdriver"
        }
    ]
    return Response(products)

@api_view(['GET'])
def others(request):
    products = [
        {
            "vegetable": "zucchini",
            "fruit": "dragon fruit"
        },
        {
            "tool": "hammer",
            "also": "screwdriver"
        }
    ]
    return Response(products)