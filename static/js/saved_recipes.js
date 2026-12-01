// Enable the save functionality to a button

document.addEventListener('DOMContentLoaded', () => {
    const saveButtons = document.querySelectorAll('.save-btn');

    saveButtons.forEach((button) => {
        button.addEventListener('click', async () => {
            const mealId = button.dataset.mealId;
            const url = `/recipes/saved/${mealId}/save/`;

            await fetch(url, {
                method: 'POST',
                headers: {
                    'X-CSRFToken': getCsrfToken()
                }
            });
        });
    });
});

// Enable the remove functionality to a button

document.addEventListener('DOMContentLoaded', () => {
    const removeButtons = document.querySelectorAll('.remove-btn');

    removeButtons.forEach((button) => {
        button.addEventListener('click', async () => {
            const mealId = button.dataset.mealId;
            const url = `/recipes/saved/${mealId}/remove/`;

            await fetch(url, {
                method: 'POST',
                headers: {
                    'X-CSRFToken': getCsrfToken()
                }
            });
        });
    });
});

// Recover the CSRF Token needed to send it to Django.

function getCsrfToken() {
    const cookies = document.cookie.split('; ');

    for (const cookie of cookies) {
        if (cookie.startsWith('csrftoken=')) {
            return decodeURIComponent(cookie.substring('csrftoken='.length));
        };
    };
};