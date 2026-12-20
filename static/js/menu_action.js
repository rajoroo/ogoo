document.addEventListener("DOMContentLoaded", function () {

    const currentPath = window.location.pathname.replace(/\/+$/, "");

    document.querySelectorAll("#sidebar a.sidebar-link").forEach(link => {

        // Ignore dropdown toggle links
        if (link.hasAttribute("data-bs-toggle")) {
            return;
        }

        const menuPath = new URL(link.href).pathname.replace(/\/+$/, "");

        if (currentPath === menuPath) {

            // Activate selected menu
            link.classList.add("active");

            // Find parent submenu
            const submenu = link.closest(".submenu");

            if (submenu) {

                // Expand submenu
                submenu.classList.add("show");

            }
        }
    });

});
