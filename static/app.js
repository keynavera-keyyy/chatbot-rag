// Funciones comunes de las 3 páginas.
async function api(ruta, opciones = {}) {
  const token = sessionStorage.getItem("token");
  const headers = { "Content-Type": "application/json" };
  if (token) headers.Authorization = `Bearer ${token}`;
  const r = await fetch(ruta, { ...opciones, headers });
  if (r.status === 401 && ruta !== "/auth/login") {
    salir();
    throw new Error("Sesión vencida");
  }
  if (!r.ok) {
    const error = await r.json().catch(() => ({}));
    throw new Error(typeof error.detail === "string" ? error.detail : `Error ${r.status}`);
  }
  return r.status === 204 ? null : r.json();
}

// Sin token regresa al login. La página admin además exige rol admin.
// Esta revisión solo es comodidad: el backend es quien protege los datos.
function exigirSesion(rol) {
  if (!sessionStorage.getItem("token")) location.href = "login.html";
  else if (rol && sessionStorage.getItem("rol") !== rol) location.href = "chat.html";
}

function salir() {
  sessionStorage.clear();
  location.href = "login.html";
}
