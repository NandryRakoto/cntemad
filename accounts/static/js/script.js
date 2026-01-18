document.addEventListener('DOMContentLoaded', function() {
  // File input preview
  const fileInput = document.querySelector('input[type="file"][name="photo"]');
  const fileLabel = document.querySelector('.file-label');
  const preview = document.getElementById('photo-preview');

  if (fileInput) {
    // If Django rendered a different id, try common id
    if (!fileInput.id) fileInput.id = 'id_photo';
    fileInput.addEventListener('change', function(e) {
      const file = e.target.files[0];
      if (!file) {
        preview.style.display = 'none';
        return;
      }
      const reader = new FileReader();
      reader.onload = function(evt) {
        preview.src = evt.target.result;
        preview.style.display = 'block';
      }
      reader.readAsDataURL(file);
    });
  }

  if (fileLabel) {
    fileLabel.addEventListener('click', function() {
      const target = document.getElementById('id_photo') || fileInput;
      if (target) target.click();
    });
  }

  // Toggle password visibility
  document.querySelectorAll('.toggle-password').forEach(function(btn) {
    btn.addEventListener('click', function() {
      const wrap = btn.closest('.pw-wrap');
      if (!wrap) return;
      const input = wrap.querySelector('input');
      if (!input) return;
      if (input.type === 'password') {
        input.type = 'text';
        btn.innerHTML = '<i class="fa fa-eye-slash"></i>';
      } else {
        input.type = 'password';
        btn.innerHTML = '<i class="fa fa-eye"></i>';
      }
    });
  });

});

// Toast messages rendering for Django messages
document.addEventListener('DOMContentLoaded', function() {
  const messagesContainer = document.getElementById('django-messages');
  if (!messagesContainer) return;
  const msgs = Array.from(messagesContainer.querySelectorAll('.msg'));
  if (!msgs.length) return;

  // create toast container
  let toastRoot = document.querySelector('.toast-container');
  if (!toastRoot) {
    toastRoot = document.createElement('div');
    toastRoot.className = 'toast-container';
    document.body.appendChild(toastRoot);
  }

  msgs.forEach(function(node) {
    const text = node.textContent.trim();
    const tags = node.dataset.tags || '';
    const toast = document.createElement('div');
    toast.className = 'toast ' + (tags.includes('error') ? 'toast-error' : 'toast-success');

    const body = document.createElement('div');
    body.className = 'toast-body';
    body.textContent = text;

    const close = document.createElement('button');
    close.className = 'toast-close';
    close.innerHTML = '&times;';
    close.addEventListener('click', function() {
      toast.remove();
    });

    toast.appendChild(body);
    toast.appendChild(close);
    toastRoot.appendChild(toast);

    // auto-dismiss
    setTimeout(function() {
      toast.remove();
    }, 5000);
  });

  // hide original messages container
  messagesContainer.style.display = 'none';
});
