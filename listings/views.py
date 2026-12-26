from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from listings.models import Listing
from listings.serializers import ListingSerializer


class ListingListAPIView(APIView):

    def get(self, request):
        listings = Listing.objects.all()

        serializer = ListingSerializer(listings, many=True)

        return Response(serializer.data, status=status.HTTP_200_OK)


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
