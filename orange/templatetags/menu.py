from django import template

register = template.Library()


@register.inclusion_tag("base/menu_navbar.html")
def show_menu_navbar(page, path):
    menu = [
        {
            "name": "supertrend-view",
            "icon": "fas fa-chart-line",
            "display_name": "Supertrend",
        },
        {
            "name": "stochastic-view",
            "icon": "fas fa-chart-line",
            "display_name": "Stochastic",
        },
        {
            "name": "config-view",
            "icon": "fas fa-toolbox",
            "display_name": "Configuration",
        },
        {
            "name": "logout-view",
            "icon": "fas fa-sign-out-alt",
            "display_name": "Signout",
        },
    ]

    for item in menu:
        if item["name"] == page:
            item["status"] = "active"

    return {"menu": menu}
