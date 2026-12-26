
from rest_framework import serializers
from listings.models import Listing


class ListingSerializer(serializers.ModelSerializer):

    class Meta:
        model = Listing
        fields = [
            "id",
            "vendor",
            "categories",
            "title",
            "price_gnf",
            "is_published",
        ]
        read_only_fields = ["id"]
