// Sidebar Toggle
const hamburgerBtn = document.querySelector('.hamburger-btn');
const sidebar = document.querySelector('.sidebar');
const overlay = document.querySelector('.overlay');
const sidebarClose = document.querySelector('.sidebar-close');

function toggleSidebar() {
    sidebar.classList.toggle('active');
    overlay.classList.toggle('active');
}

function closeSidebar() {
    sidebar.classList.remove('active');
    overlay.classList.remove('active');
}

if (hamburgerBtn) {
    hamburgerBtn.addEventListener('click', toggleSidebar);
}

if (sidebarClose) {
    sidebarClose.addEventListener('click', closeSidebar);
}

if (overlay) {
    overlay.addEventListener('click', closeSidebar);
}

// Close sidebar when clicking on nav items
const sidebarNavItems = document.querySelectorAll('.sidebar-nav-item');
sidebarNavItems.forEach(item => {
    item.addEventListener('click', () => {
        closeSidebar();
    });
});

// Modal functions
function showLogoutModal(event) {
    if (event) {
        event.preventDefault();
    }
    const modal = document.getElementById('logoutModal');
    if (modal) {
        modal.classList.add('show');
    }
}

function hideLogoutModal() {
    const modal = document.getElementById('logoutModal');
    if (modal) {
        modal.classList.remove('show');
    }
}

// Close modal when clicking outside
window.addEventListener('click', function (event) {
    const modal = document.getElementById('logoutModal');
    if (modal && event.target === modal) {
        hideLogoutModal();
    }
});

// Auto-hide alerts
const alerts = document.querySelectorAll('.alert-success');
alerts.forEach(alert => {
    setTimeout(() => {
        alert.style.animation = 'slideOut 0.3s ease forwards';
        setTimeout(() => {
            alert.remove();
        }, 300);
    }, 5000);
});

// Like functionality
document.querySelectorAll('.like-btn').forEach(btn => {
    btn.addEventListener('click', function() {
        const publicationId = this.dataset.id;
        
        fetch('/dashboard/like_publication/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/x-www-form-urlencoded',
                'X-CSRFToken': getCookie('csrftoken')
            },
            body: `publication=${publicationId}`
        })
        .then(response => response.json())
        .then(data => {
            const countSpan = document.querySelector(`.count-${publicationId}`);
            if (countSpan) {
                countSpan.textContent = data.count;
            }
            
            const icon = this.querySelector('i');
            if (data.isLiked) {
                icon.style.color = '';
            } else {
                icon.style.color = '#ef4444';
            }
        })
        .catch(err => console.error("Like error:", err));
    });
});

// Get CSRF token
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}
