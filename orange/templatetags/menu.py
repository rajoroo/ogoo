from django import template
from django.urls import reverse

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
                    "url": reverse("supertrend-view", args=["m30"]),
                },
                {
                    "name": "hr_supertrend",
                    "display_name": "Hourly Supertrend",
                    "url": reverse("supertrend-view", args=["hourly"]),
                },
                {
                    "name": "day_stochasticrsi",
                    "display_name": "Daily StochasticRSI",
                    "url": reverse("stochasticrsi-view", args=["daily"]),
                },
                {
                    "name": "day_stochastic",
                    "display_name": "Daily Stochastic",
                    "url": reverse("stochastic-view", args=["daily"]),
                },
            ],
        },
        {
            "name": "track",
            "icon": "bi-calculator",
            "display_name": "Track",
            "display_type": "dropdown",
            "submenu": [
                {
                    "name": "track_hr_supertrend",
                    "display_name": "Track Hourly Supertrend",
                    "url": reverse("track-supertrend-view", args=["track_hr"]),
                },
            ],
        },
        {
            "name": "m30",
            "icon": "bi-clock-history",
            "display_name": "30 Minute",
            "display_type": "single",
            "url": reverse("standard-view", args=["m30"]),
        },
        {
            "name": "hourly",
            "icon": "bi-clock",
            "display_name": "Hourly",
            "display_type": "single",
            "url": reverse("standard-view", args=["hourly"]),
        },
        {
            "name": "track_hourly",
            "icon": "bi-alarm",
            "display_name": "Track Hourly",
            "display_type": "single",
            "url": reverse("standard-view", args=["track_hr"]),
        },
        {
            "name": "daily",
            "icon": "bi-calendar-event",
            "display_name": "Daily",
            "display_type": "single",
            "url": reverse("standard-view", args=["daily"]),
        },
        {
            "name": "settings",
            "icon": "bi-gear",
            "display_name": "Settings",
            "display_type": "single",
            "url": reverse("config-view"),
        },
    ]

    return {"menu_dict": menu_dict}
