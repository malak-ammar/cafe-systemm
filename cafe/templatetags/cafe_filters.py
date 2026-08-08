
from django import template

register = template.Library()


@register.filter
def cafe_name(value):
    return value + " ☕"
