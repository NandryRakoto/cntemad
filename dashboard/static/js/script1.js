function getCookie(name) {
  return document.cookie
    .split("; ")
    .find((row) => row.startsWith(name + "="))
    ?.split("=")[1];
}

const csrftoken = getCookie("csrftoken");

document.addEventListener("click", function (e) {
  if (!e.target.closest(".like-btn")) return;

  let btn = e.target.closest(".like-btn");
  let pubId = btn.dataset.id;

  if (!pubId) {
    console.error("Publication ID not found");
    return;
  }

  fetch("/dashboard/like_publication/", {
    method: "POST",
    headers: {
      "X-CSRFToken": csrftoken,
      "Content-type": "application/x-www-form-urlencoded",
    },
    body: `publication=${pubId}`,
  })
    .then((res) => res.json())
    .then((data) => {
      const countSpan = btn.querySelector(`.count-${pubId}`) || btn.querySelector('span');
      const icon = btn.querySelector('i');
      
      if (icon) {
        if (data.isLiked) {
          icon.style.color = "#ef4444";
        } else {
          icon.style.color = "";
        }
      }
      
      if (countSpan) {
        countSpan.textContent = data.count;
      }
    })
    .catch(err => console.error("Like error:", err));
});

document.addEventListener("click", function (e) {
  if (!e.target.closest(".comment-btn")) return;

  let btn = e.target.closest(".comment-btn");
  let pubId = btn.dataset.id;
  if (!pubId) return;
  
  let text = document.querySelector(`.comment-input[data-id="${pubId}"]`);
  let contenu = text.value.trim();

  if (!contenu) return;

  fetch("/dashboard/add_comment/", {
    method: "POST",
    headers: {
      "X-CSRFToken": csrftoken,
      "Content-type": "application/x-www-form-urlencoded",
    },
    body: `publication_id=${pubId}&contenu=${encodeURIComponent(contenu)}`,
  })
    .then((res) => res.json())
    .then((data) => {
      if (data.error) return;

      const CommentDiv = document.getElementById("comment-" + pubId);

      const p = document.createElement("p");
      p.innerHTML = `
        <strong>${ data.auteur }</strong>
        <h5>${ data.contenu }</h5>
        `;
      
        CommentDiv.prepend(p)
         document.getElementById('comment-count-' + pubId).innerText = data.count;

        text.value = '';
    });
});
