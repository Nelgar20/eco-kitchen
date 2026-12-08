/* jshint esversion: 8 */
/* globals bootstrap */

// Enable the remove functionality to a button

document.addEventListener('DOMContentLoaded', () => {
    const removeButtons = document.querySelectorAll('.remove-btn');

    removeButtons.forEach((button) => {
        button.addEventListener('click', async () => {
            const mealId = button.dataset.mealId;
            const url = `/recipes/saved/${mealId}/remove/`;

            const response = await fetch(url, {
                method: 'POST',
                headers: {
                    'X-CSRFToken': getCsrfToken()
                }
            });

            const data = await response.json();
            showToast(data.message, data.success ? 'success' : 'danger');

            if (data.success) {
                button.closest('.col-12').remove();
            }
        });
    });
});

// Enable the toggle functionality to the save-remove button

document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('.save-btn').forEach((button) => {
        button.addEventListener('click', async () => {
            const mealId = button.dataset.mealId;
            const action = button.dataset.saved === 'true' ? 'remove' : 'save';
            const url = `/recipes/saved/${mealId}/${action}/`;

            const response = await fetch(url, {
                method: 'POST',
                headers: {
                    'X-CSRFToken': getCsrfToken()
                }
            });

            const data = await response.json();
            showToast(data.message, data.success ? 'success' : 'danger');

            if (data.success) {
                button.dataset.saved = data.saved;
                button.textContent = data.saved ? 'Remove from saved' : 'Save recipe';
                button.classList.toggle('btn-dark', !data.saved);
                button.classList.toggle('btn-outline-dark', data.saved);
            }
        });
    });
});

// Recover the CSRF Token needed to send it to Django.

function getCsrfToken() {
    const cookies = document.cookie.split('; ');

    for (const cookie of cookies) {
        if (cookie.startsWith('csrftoken=')) {
            return decodeURIComponent(cookie.substring('csrftoken='.length));
        }
    }
}

/** Function to show the toasts when a recipe is saved or removed
 * first create the container
 * then replicate the elements inside it
 * and finally it remove the elements when disappear.
 */

function showToast(message, type = 'success') {
    let container = document.querySelector('.message-container');
    if (!container) {
        container = document.createElement('div');
        container.className = 'message-container';
        document.body.appendChild(container);
    }

    const toastBox = document.createElement('div');
    toastBox.className = 'toast';
    toastBox.innerHTML = `
    <div class="toast-header text-bg-${type}">
        <strong class="me-auto">
            ${type === 'success' ? 'Success' : 'Error'}
        </strong>
        <button type="button" class="btn-close" data-bs-dismiss="toast" aria-label="Close">
        </button>
    </div>
    <div class="toast-body"></div>
    `;
    toastBox.querySelector('.toast-body').textContent = message;

    container.appendChild(toastBox);

    new bootstrap.Toast(toastBox, {
        autohide: true,
        delay: 5000
    }).show();

    toastBox.addEventListener('hidden.bs.toast', () => toastBox.remove());
}