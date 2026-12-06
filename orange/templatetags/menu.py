from django import template

register = template.Library()


@register.inclusion_tag("base/menu_navbar.html")
def show_menu_navbar(page, path):
    menu = [
        {
            "name": "supertrend-view",
            "icon": "fas fa-toolbox",
            "display_name": "Supertrend",
        },
        {
            "name": "config-view",
            "icon": "fas fa-toolbox",
            "display_name": "Configuration",
        },
    ]

    for item in menu:
        if item["name"] == page:
            item["status"] = "active"

    return {"menu": menu}
