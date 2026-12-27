from django.db import transaction

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.pagination import PageNumberPagination

from orders.models import Order
from orders.serializers import OrderSerializer
from drf_spectacular.utils import extend_schema


class OrderListAPIView(APIView):

    def get(self, request):
        orders = Order.objects.all()

        paginator = PageNumberPagination()
        paginated_orders = paginator.paginate_queryset(
            orders,
            request
        )

        serializer = OrderSerializer(
            paginated_orders,
            many=True
        )

        return paginator.get_paginated_response(serializer.data)


class OrderCreateAPIView(APIView):

    @extend_schema(
        request=OrderSerializer,
    )

    def post(self, request):
        serializer = OrderSerializer(data=request.data)

        if serializer.is_valid():
            with transaction.atomic():
                order = serializer.save()

            return Response(
                OrderSerializer(order).data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class OrderDetailAPIView(APIView):

    def get(self, request, pk):
        try:
            order = Order.objects.get(pk=pk)

        except Order.DoesNotExist:
            return Response(
                {"error": "Commande introuvable."},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = OrderSerializer(order)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )
