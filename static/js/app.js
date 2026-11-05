const API = "/api/v1/restaurants";

function showMessage(text, ok) {
  const el = document.getElementById("message");
  if (!el) return;
  el.textContent = text;
  el.className = "message " + (ok ? "ok" : "error");
}

async function errorText(response) {
  try {
    const body = await response.json();
    if (Array.isArray(body.detail)) {
      return body.detail.map((e) => `${e.loc.slice(1).join(".")}: ${e.msg}`).join(" | ");
    }
    return body.detail || "Error al guardar";
  } catch {
    return "Error al guardar";
  }
}

// Crear / editar
const form = document.getElementById("restaurant-form");
if (form) {
  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const data = Object.fromEntries(new FormData(form));
    data.price = Number(data.price);
    data.photoUrl = data.photoUrl && data.photoUrl.trim() ? data.photoUrl.trim() : null;

    const id = form.dataset.id;
    try {
      const response = await fetch(id ? `${API}/${id}` : API, {
        method: id ? "PATCH" : "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data),
      });
      if (!response.ok) return showMessage(await errorText(response), false);
      const saved = await response.json();
      if (id) {
        showMessage("Restaurante actualizado correctamente", true);
      } else {
        showMessage("Restaurante creado correctamente (ID: " + saved.id + ")", true);
        form.reset();
      }
    } catch {
      showMessage("No se pudo conectar con el servidor", false);
    }
  });
}

// Eliminar
const deleteBtn = document.getElementById("delete-btn");
if (deleteBtn) {
  deleteBtn.addEventListener("click", async () => {
    if (!confirm(`¿Eliminar "${deleteBtn.dataset.name}"? Esta acción no se puede deshacer.`)) return;
    try {
      const response = await fetch(`${API}/${deleteBtn.dataset.id}`, { method: "DELETE" });
      if (response.status === 204) {
        window.location.href = "/";  // el listado se recarga actualizado
      } else {
        showMessage(await errorText(response), false);
      }
    } catch {
      showMessage("No se pudo conectar con el servidor", false);
    }
  });
}
