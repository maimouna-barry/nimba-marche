from django.urls import path

from listings.views import (
    ListingListAPIView,
    ListingDetailAPIView,
    ListingCreateAPIView,
)

from orders.views import (
    OrderListAPIView,
    OrderCreateAPIView,
    OrderDetailAPIView,
)

urlpatterns = [
    path("listings/", ListingListAPIView.as_view(), name="listing-list"),
    path("listings/create/", ListingCreateAPIView.as_view(), name="listing-create"),
    path("listings/<int:pk>/", ListingDetailAPIView.as_view(), name="listing-detail"),

    path("orders/", OrderListAPIView.as_view(), name="order-list"),
    path("orders/create/", OrderCreateAPIView.as_view(), name="order-create"),
    path("orders/<int:pk>/", OrderDetailAPIView.as_view(), name="order-detail"),
]