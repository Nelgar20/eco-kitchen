/* jshint esversion: 6 */
/* globals bootstrap */

document.addEventListener("DOMContentLoaded", () => {
    document.querySelectorAll(".toast").forEach((toastElement) => {
        const toast = new bootstrap.Toast(toastElement, {
            autohide: true,
            delay: 5000
        });

        toast.show();
    });
});