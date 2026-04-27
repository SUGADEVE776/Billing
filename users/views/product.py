from rest_framework import viewsets
from users.models import Product    
from users.serializers import (
    ProductAddSerializer, 
    ProductReadSerializer
)


class ProductAddViewSet(viewsets.ModelViewSet):

    queryset = Product.objects.all()
    serializer_class = ProductAddSerializer

class ProductReadViewSet(viewsets.ReadOnlyModelViewSet):

    queryset = Product.objects.all()
    serializer_class = ProductReadSerializer