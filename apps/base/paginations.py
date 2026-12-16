from rest_framework.pagination import CursorPagination

"""
Самым безопасным вариантом для сокрытия внутренних параметров (общего количества записей, 
смещения offset или порядкового номера страницы) является CursorPagination.
"""

class SafeCursorPagination(CursorPagination):
    # page_size = 6
    ordering = '-id'  # Сортировка по убыванию ID для всех моделей, независимо от наличия поля даты создания