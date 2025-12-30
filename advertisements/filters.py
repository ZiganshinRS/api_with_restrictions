from django.contrib.auth.models import User
from django_filters import rest_framework as filters

from advertisements.models import Advertisement


class AdvertisementFilter(filters.FilterSet):
    """Фильтры для объявлений."""
    # TODO: задайте требуемые фильтры
    created_at_from = filters.DateTimeFilter(
        field_name='created_at', lookup_expr='gte'
    )
    created_at_before = filters.DateTimeFilter(
        field_name='created_at', lookup_expr='lte'
    )
    status = filters.CharFilter(field_name="status")

    creator = filters.NumberFilter(field_name="creator__id")

    class Meta:
        model = Advertisement
        fields = ("status", "created_at_from", "created_at_before", "creator",)

