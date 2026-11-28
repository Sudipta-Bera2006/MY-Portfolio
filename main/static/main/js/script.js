document.addEventListener("DOMContentLoaded", function () {
    // Typing animation; role names are managed in the Profile admin record.
    const typingElement = document.getElementById("typing-text");
    if (typingElement) {
        const roles = (typingElement.dataset.roles || "Student Developer, Web Developer")
            .split(",").map(role => role.trim()).filter(Boolean);
        let roleIndex = 0, charIndex = 0, deleting = false;
        function typeRole() {
            const current = roles[roleIndex];
            typingElement.textContent = current.substring(0, charIndex);
            if (!deleting && charIndex < current.length) {
                charIndex++;
                setTimeout(typeRole, 90);
            } else if (!deleting) {
                deleting = true;
                setTimeout(typeRole, 1100);
            } else if (charIndex > 0) {
                charIndex--;
                setTimeout(typeRole, 45);
            } else {
                deleting = false;
                roleIndex = (roleIndex + 1) % roles.length;
                setTimeout(typeRole, 250);
            }
        }
        typeRole();
    }

    // Close mobile navigation after selecting a section.
    document.querySelectorAll(".navbar-nav .nav-link").forEach(link => {
        link.addEventListener("click", () => {
            const menu = document.getElementById("navbarMenu");
            if (menu && menu.classList.contains("show") && window.bootstrap) {
                bootstrap.Collapse.getOrCreateInstance(menu).hide();
            }
        });
    });

    // Back-to-top visibility.
    const backToTop = document.getElementById("backToTop");
    function updateBackToTop() {
        if (backToTop) backToTop.classList.toggle("show", window.scrollY > 350);
    }
    window.addEventListener("scroll", updateBackToTop);
    updateBackToTop();

    // Highlight the navigation link for the visible section.
    const sections = document.querySelectorAll("section[id]");
    const navLinks = document.querySelectorAll(".navbar-nav .nav-link");
    const observer = new IntersectionObserver(entries => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                navLinks.forEach(link => {
                    link.classList.toggle("active", link.getAttribute("href") === "#" + entry.target.id);
                });
            }
        });
    }, { rootMargin: "-35% 0px -55% 0px" });
    sections.forEach(section => observer.observe(section));
});
