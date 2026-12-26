
from django.urls import path

from listings.views import (
    ListingListAPIView,
    ListingDetailAPIView,
    ListingCreateAPIView,
)

urlpatterns = [
    path("", ListingListAPIView.as_view(), name="listing-list"),
    path("create/", ListingCreateAPIView.as_view(), name="listing-create"),
    path("<int:pk>/", ListingDetailAPIView.as_view(), name="listing-detail"),
]
