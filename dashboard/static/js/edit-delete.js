// Toggle action menu visibility
document.querySelectorAll('.action-menu-btn').forEach(btn => {
    btn.addEventListener('click', function(e) {
        e.stopPropagation();
        const menu = this.nextElementSibling;
        
        // Close other menus
        document.querySelectorAll('.action-menu').forEach(m => {
            if (m !== menu && !m.classList.contains('hidden')) {
                m.classList.add('hidden');
            }
        });
        
        // Toggle current menu
        menu.classList.toggle('hidden');
    });
});

// Close menus when clicking outside
document.addEventListener('click', function(e) {
    if (!e.target.closest('.publication-actions') && !e.target.closest('.comment-actions')) {
        document.querySelectorAll('.action-menu').forEach(menu => {
            menu.classList.add('hidden');
        });
    }
});

// Create modal for editing
function createEditModal() {
    const modal = document.createElement('div');
    modal.className = 'edit-modal';
    modal.id = 'editModal';
    modal.innerHTML = `
        <div class="edit-modal-content">
            <div class="edit-modal-header">
                <h2 id="modalTitle">Modifier</h2>
                <button class="edit-modal-close" onclick="closeEditModal()">&times;</button>
            </div>
            <div class="edit-modal-body">
                <textarea id="editContent" placeholder="Entrez votre texte..."></textarea>
            </div>
            <div class="edit-modal-footer">
                <button class="btn-cancel" onclick="closeEditModal()">Annuler</button>
                <button class="btn-save" id="saveBtn" onclick="saveEdit()">Enregistrer</button>
            </div>
        </div>
    `;
    document.body.appendChild(modal);
}

// Close modal
function closeEditModal() {
    const modal = document.getElementById('editModal');
    if (modal) {
        modal.classList.remove('active');
    }
}

// Open edit modal
function openEditModal(type, id, content) {
    let modal = document.getElementById('editModal');
    if (!modal) {
        createEditModal();
        modal = document.getElementById('editModal');
    }
    
    const title = modal.querySelector('#modalTitle');
    const textarea = modal.querySelector('#editContent');
    
    if (type === 'publication') {
        title.textContent = 'Modifier la publication';
    } else {
        title.textContent = 'Modifier le commentaire';
    }
    
    textarea.value = content;
    textarea.focus();
    
    modal.dataset.type = type;
    modal.dataset.id = id;
    modal.classList.add('active');
}

// Save edit
function saveEdit() {
    const modal = document.getElementById('editModal');
    const type = modal.dataset.type;
    const id = modal.dataset.id;
    const content = modal.querySelector('#editContent').value.trim();
    
    if (!content) {
        alert('Le contenu ne peut pas être vide');
        return;
    }
    
    const saveBtn = modal.querySelector('#saveBtn');
    saveBtn.disabled = true;
    saveBtn.textContent = 'Enregistrement...';
    
    const url = type === 'publication' 
        ? `/dashboard/edit_publication/${id}/`
        : `/dashboard/edit_comment/${id}/`;
    
    const formData = new FormData();
    formData.append('contenu', content);
    
    fetch(url, {
        method: 'POST',
        headers: {
            'X-CSRFToken': getCookie('csrftoken')
        },
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        if (data.error) {
            alert('Erreur: ' + data.error);
        } else {
            alert('Modifié avec succès');
            closeEditModal();
            location.reload();
        }
    })
    .catch(error => {
        console.error('Erreur:', error);
        alert('Erreur lors de la modification');
    })
    .finally(() => {
        saveBtn.disabled = false;
        saveBtn.textContent = 'Enregistrer';
    });
}

// Edit publication
document.querySelectorAll('.edit-publication').forEach(btn => {
    btn.addEventListener('click', function() {
        const id = this.dataset.id;
        const content = this.dataset.content;
        openEditModal('publication', id, content);
    });
});

// Delete publication
document.querySelectorAll('.delete-publication').forEach(btn => {
    btn.addEventListener('click', function() {
        const id = this.dataset.id;
        if (confirm('Êtes-vous sûr de vouloir supprimer cette publication ?')) {
            deletePublication(id);
        }
    });
});

function deletePublication(id) {
    fetch(`/dashboard/delete_publication/${id}/`, {
        method: 'DELETE',
        headers: {
            'X-CSRFToken': getCookie('csrftoken')
        }
    })
    .then(response => response.json())
    .then(data => {
        if (data.error) {
            alert('Erreur: ' + data.error);
        } else {
            alert('Publication supprimée');
            // Redirect to dashboard
            setTimeout(() => {
                window.location.href = '/dashboard/';
            }, 500);
        }
    })
    .catch(error => {
        console.error('Erreur:', error);
        alert('Erreur lors de la suppression');
    });
}

// Edit comment
document.querySelectorAll('.edit-comment').forEach(btn => {
    btn.addEventListener('click', function() {
        const id = this.dataset.id;
        const content = this.dataset.content;
        openEditModal('comment', id, content);
    });
});

// Delete comment
document.querySelectorAll('.delete-comment').forEach(btn => {
    btn.addEventListener('click', function() {
        const id = this.dataset.id;
        if (confirm('Êtes-vous sûr de vouloir supprimer ce commentaire ?')) {
            deleteComment(id);
        }
    });
});

function deleteComment(id) {
    fetch(`/dashboard/delete_comment/${id}/`, {
        method: 'DELETE',
        headers: {
            'X-CSRFToken': getCookie('csrftoken')
        }
    })
    .then(response => response.json())
    .then(data => {
        if (data.error) {
            alert('Erreur: ' + data.error);
        } else {
            alert('Commentaire supprimé');
            location.reload();
        }
    })
    .catch(error => {
        console.error('Erreur:', error);
        alert('Erreur lors de la suppression');
    });
}

// Helper function to get CSRF token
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

// Close modal when pressing Escape
document.addEventListener('keydown', function(e) {
    if (e.key === 'Escape') {
        closeEditModal();
    }
});

// Close modal when clicking outside of it
document.addEventListener('click', function(e) {
    const modal = document.getElementById('editModal');
    if (modal && e.target === modal) {
        closeEditModal();
    }
});
