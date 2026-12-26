from django.urls import path
from listings.views import (
    ListingListAPIView,
    ListingDetailAPIView,
    ListingCreateAPIView,
)

urlpatterns = [
    path("listings/", ListingListAPIView.as_view(), name="listing-list"),
    path("listings/create/", ListingCreateAPIView.as_view(), name="listing-create"),
    path("listings/<int:pk>/", ListingDetailAPIView.as_view(), name="listing-detail"),
]
