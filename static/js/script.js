document.addEventListener("DOMContentLoaded", () => {
    const navToggle = document.querySelector("[data-nav-toggle]");
    const navMenu = document.querySelector("[data-nav-menu]");
    if (navToggle && navMenu) {
        navToggle.addEventListener("click", () => navMenu.classList.toggle("open"));
    }

    document.querySelectorAll(".alert").forEach((alert) => {
        setTimeout(() => {
            alert.style.opacity = "0";
            alert.style.transform = "translateY(-8px)";
            setTimeout(() => alert.remove(), 300);
        }, 3500);
    });

    document.querySelectorAll("[data-qty-minus]").forEach((button) => {
        button.addEventListener("click", () => {
            const input = button.parentElement.querySelector("input[name='quantity']");
            const min = Number(input.min || 1);
            input.value = Math.max(min, Number(input.value || min) - 1);
        });
    });

    document.querySelectorAll("[data-qty-plus]").forEach((button) => {
        button.addEventListener("click", () => {
            const input = button.parentElement.querySelector("input[name='quantity']");
            const max = Number(input.max || 99);
            input.value = Math.min(max, Number(input.value || 1) + 1);
        });
    });

    document.querySelectorAll('a[href^="#"]').forEach((link) => {
        link.addEventListener("click", (event) => {
            const target = document.querySelector(link.getAttribute("href"));
            if (target) {
                event.preventDefault();
                target.scrollIntoView({ behavior: "smooth", block: "start" });
            }
        });
    });

    const previewMain = document.querySelector("[data-preview-main]");
    document.querySelectorAll("[data-preview-src]").forEach((thumb) => {
        thumb.addEventListener("click", () => {
            if (previewMain) {
                previewMain.src = thumb.dataset.previewSrc;
                document.querySelectorAll("[data-preview-src]").forEach((item) => item.classList.remove("active"));
                thumb.classList.add("active");
            }
        });
    });
});
