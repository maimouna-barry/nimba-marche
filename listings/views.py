from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from listings.models import Listing
from listings.serializers import ListingSerializer
from rest_framework.pagination import PageNumberPagination
from drf_spectacular.utils import extend_schema


class ListingListAPIView(APIView):

    def get(self, request):
        listings = Listing.objects.all()

        paginator = PageNumberPagination()
        paginated_listings = paginator.paginate_queryset(
            listings,
            request
        )

        serializer = ListingSerializer(
            paginated_listings,
            many=True
        )

        return paginator.get_paginated_response(serializer.data)

class ListingDetailAPIView(APIView):

    def get(self, request, pk):
        try:
            listing = Listing.objects.get(pk=pk)
        except Listing.DoesNotExist:
            return Response(
                {"error": "Annonce introuvable."},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = ListingSerializer(listing)

        return Response(serializer.data, status=status.HTTP_200_OK)


class ListingCreateAPIView(APIView):

    @extend_schema(
        request=ListingSerializer,
    )

    def post(self, request):
        serializer = ListingSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
