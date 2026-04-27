from rest_framework import viewsets
from users.models import Customer, Product
from users.serializers import (
    CustomerReadSerializer, 
    CustomerWriteSerializer,
)



class CustomerlistViewSet(viewsets.ReadOnlyModelViewSet):

    queryset = Customer.objects.all()
    serializer_class = CustomerReadSerializer


class CustomerWriteViewSet(viewsets.ModelViewSet):

    queryset = Customer.objects.all()
    serializer_class = CustomerWriteSerializer