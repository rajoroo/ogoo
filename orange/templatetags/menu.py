from django import template

register = template.Library()


@register.inclusion_tag("base/menu_navbar.html")
def show_menu_navbar(page, path):
    menu_dict = [
        {
            "name": "dashboard",
            "icon": "bi-house",
            "display_name": "Dashboard",
            "display_type": "single",
            "url": "/dashboard/",
        },
        {
            "name": "potential",
            "icon": "bi-airplane",
            "display_name": "Potential",
            "display_type": "dropdown",
            "submenu": [
                {
                    "name": "supertrend",
                    "display_name": "Supertrend",
                    "url": "/supertrend/",
                },
                {
                    "name": "stochastic",
                    "display_name": "Stochastic",
                    "url": "/stochastic/",
                },
            ],
        },
        {
            "name": "products",
            "icon": "bi-box-seam",
            "display_name": "Products",
            "display_type": "dropdown",
            "submenu": [
                {
                    "name": "all_products",
                    "display_name": "All Products",
                    "url": "/products/",
                },
                {
                    "name": "add_product",
                    "display_name": "Add Product",
                    "url": "/products/add/",
                },
                {
                    "name": "brands",
                    "display_name": "Brands",
                    "url": "/brands/",
                },
            ],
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
