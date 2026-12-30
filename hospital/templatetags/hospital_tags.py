from django import template
register = template.Library()
@register.filter
def get_attr(obj, name):
    value = obj
    for part in name.split("."):
        value = getattr(value, part, "")
    if callable(value):
        try: value = value()
        except TypeError: return ""
    return value
