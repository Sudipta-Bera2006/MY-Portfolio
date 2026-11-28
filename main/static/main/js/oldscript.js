
// ================= TYPING ANIMATION =================

const typingText = document.getElementById("typing-text");

const roles = [
    "Student Developer",
    "Web Developer",
    "Python Developer",
    "Full Stack Developer"
];

let roleIndex = 0;
let charIndex = 0;
let deleting = false;

function typeEffect() {

    if (!typingText) return;

    const currentRole = roles[roleIndex];

    if (deleting) {

        typingText.textContent =
            currentRole.substring(0, charIndex - 1);

        charIndex--;

    } else {

        typingText.textContent =
            currentRole.substring(0, charIndex + 1);

        charIndex++;

    }

    let speed = deleting ? 60 : 110;

    if (!deleting && charIndex === currentRole.length) {

        deleting = true;
        speed = 1200;

    } else if (deleting && charIndex === 0) {

        deleting = false;

        roleIndex = (roleIndex + 1) % roles.length;

        speed = 400;

    }

    setTimeout(typeEffect, speed);

}

typeEffect();

// ================= BACK TO TOP =================

const backToTop = document.getElementById("backToTop");

window.addEventListener("scroll", function () {

    if (window.scrollY > 300) {

        backToTop.classList.add("show");

    } else {

        backToTop.classList.remove("show");

    }

});

// ================= ACTIVE NAVBAR =================

const sections = document.querySelectorAll("section[id]");

const navLinks = document.querySelectorAll(".nav-link");

window.addEventListener("scroll", function () {

    let currentSection = "";

    sections.forEach(section => {

        const sectionTop = section.offsetTop - 120;

        if (window.scrollY >= sectionTop) {

            currentSection = section.getAttribute("id");

        }

    });

    navLinks.forEach(link => {

        link.classList.remove("active");

        if (link.getAttribute("href") === "#" + currentSection) {

            link.classList.add("active");

        }

    });

});

// ================= MOBILE NAVBAR CLOSE =================

const navbarLinks = document.querySelectorAll(".navbar-nav .nav-link");

const navbarMenu = document.getElementById("navbarMenu");

navbarLinks.forEach(link => {

    link.addEventListener("click", function () {

        if (window.innerWidth < 992 && navbarMenu.classList.contains("show")) {

            bootstrap.Collapse.getOrCreateInstance(navbarMenu).hide();

        }

    });

});

// ================= SCROLL REVEAL =================

const revealElements = document.querySelectorAll(
    ".skill-card, .service-card, .project-card, " +
    ".certificate-card, .timeline-item, .about-content"
);

const observer = new IntersectionObserver((entries, observer) => {

    entries.forEach(entry => {

        if (entry.isIntersecting) {

            entry.target.classList.add("reveal-active");

            observer.unobserve(entry.target);

        }

    });

}, {
    threshold: 0.12
});

revealElements.forEach(element => {

    element.classList.add("reveal");

    observer.observe(element);

});