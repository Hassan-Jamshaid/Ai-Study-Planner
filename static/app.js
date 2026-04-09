// Fade-in effect on page load
document.addEventListener("DOMContentLoaded", () => {
    document.body.style.opacity = 0;
    document.body.style.transition = "opacity 0.8s ease";
    setTimeout(() => {
        document.body.style.opacity = 1;
    }, 100);
});

// Confirmation for delete action
const deleteLinks = document.querySelectorAll('a[href^="/delete"]');

deleteLinks.forEach(link => {
    link.addEventListener("click", e => {
        if (!confirm("Are you sure you want to delete this task?")) {
            e.preventDefault();
        }
    });
});

// Button ripple effect
document.querySelectorAll("button").forEach(btn => {
    btn.addEventListener("click", function (e) {
        const ripple = document.createElement("span");
        ripple.className = "ripple";
        this.appendChild(ripple);

        const x = e.clientX - this.offsetLeft;
        const y = e.clientY - this.offsetTop;

        ripple.style.left = x + "px";
        ripple.style.top = y + "px";

        setTimeout(() => ripple.remove(), 600);
    });
});
