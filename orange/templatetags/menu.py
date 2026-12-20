from django import template

register = template.Library()


@register.inclusion_tag("base/menu_navbar.html")
def show_menu_navbar(page, path):
    menu_dict = [
        {
            "name": "potential",
            "icon": "bi-airplane",
            "display_name": "Potential",
            "display_type": "dropdown",
            "submenu": [
                {
                    "name": "m30_supertrend",
                    "display_name": "30 Minute Supertrend",
                    "url": "/supertrend/m30/",
                },
                {
                    "name": "hr_supertrend",
                    "display_name": "Hourly Supertrend",
                    "url": "/supertrend/hourly/",
                },
                {
                    "name": "day_stochasticrsi",
                    "display_name": "Daily StochasticRSI",
                    "url": "/stochasticrsi/daily/",
                },
            ],
        },
        {
            "name": "m30",
            "icon": "bi-clock-history",
            "display_name": "30 Minute",
            "display_type": "single",
            "url": "/standard/m30/",
        },
        {
            "name": "hourly",
            "icon": "bi-clock",
            "display_name": "Hourly",
            "display_type": "single",
            "url": "/standard/hourly/",
        },
        {
            "name": "daily",
            "icon": "bi-calendar-event",
            "display_name": "Daily",
            "display_type": "single",
            "url": "/standard/daily/",
        },
        {
            "name": "settings",
            "icon": "bi-gear",
            "display_name": "Settings",
            "display_type": "single",
            "url": "/confs/",
        },
    ]

    return {"menu_dict": menu_dict}
