setTimeout(function() {
    document.querySelectorAll('.alert').forEach(alert => {
        alert.style.transition = "opacity 1s";
        alert.style.opacity = "0";
        setTimeout(() => alert.remove(), 1000);
    });
}, 3000); // fades after 3 seconds
