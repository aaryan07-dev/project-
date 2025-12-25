from rest_framework.views import APIView
from rest_framework.response import Response
from coffeestore.models import Coffee
from coffeestore.api.serializers import CoffeeSerializer
from rest_framework import status

class CoffeeList(APIView):
    def get(self, request):
        coffees = Coffee.objects.all()
        serializer = CoffeeSerializer(coffees, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = CoffeeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class CoffeeDetail(APIView):
    def get_object(self, pk):
        return Coffee.objects.get(pk=pk)

    def get(self, request, pk):
        coffee = self.get_object(pk)
        serializer = CoffeeSerializer(coffee)
        return Response(serializer.data)

    def put(self, request, pk):
        coffee = self.get_object(pk)
        serializer = CoffeeSerializer(coffee, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        coffee = self.get_object(pk)
        coffee.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
