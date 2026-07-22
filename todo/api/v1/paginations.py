from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response
import math


# class PostPagination(PageNumberPagination):
#     page_size = 10
#     page_size_query_param = "page_size"
#     max_page_size = 50



class TodoPagination(PageNumberPagination):

    page_size = 12
    page_size_query_param = "limit"
    page_query_param = "page"
    max_page_size = 100

    def get_paginated_response(self, data):

        return Response({
            "pagination": {
                "total": self.page.paginator.count,
                "current_page": self.page.number,
                "per_page": self.page_size,
                "pages": self.page.paginator.num_pages,
                "next": self.get_next_link(),
                "previous": self.get_previous_link(),
            },
            "data": data
        })