const API_URL = "http://127.0.0.1:5000/retos";

async function crearReto() {
    const data = {
        titulo: document.getElementById("titulo").value,
        descripcion: document.getElementById("descripcion").value,
        categoria: document.getElementById("categoria").value,
        dificultad: document.getElementById("dificultad").value
    };
    const res = await fetch(API_URL, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(data)
    });
    if (res.ok) {
        document.getElementById("titulo").value = "";
        document.getElementById("descripcion").value = "";
        document.getElementById("categoria").value = "";
        listarRetos();
    } else {
        const err = await res.json();
        alert(err.error || 'Error al crear reto');
    }
}

async function listarRetos(categoria = "", dificultad = "") {
    let url = API_URL;
    const params = new URLSearchParams();
    if (categoria) params.append("categoria", categoria);
    if (dificultad) params.append("dificultad", dificultad);
    const query = params.toString();
    if (query) url += "?" + query;

    const res = await fetch(url);
    const retos = await res.json();
    const lista = document.getElementById("lista-retos");
    lista.innerHTML = retos.map(r => `
        <div class="reto">
            <h3>${r.titulo}</h3>
            <p>${r.descripcion}</p>
            <div class="meta">Categoría: ${r.categoria} · Dificultad: ${r.dificultad} · Estado: ${r.estado}</div>
            <div class="actions">
                <button onclick="cambiarEstado(${r.id}, 'pendiente')">Pendiente</button>
                <button onclick="cambiarEstado(${r.id}, 'en proceso')">En proceso</button>
                <button onclick="cambiarEstado(${r.id}, 'completado')">Completado</button>
                <button onclick="eliminarReto(${r.id})">Eliminar</button>
            </div>
        </div>
    `).join("");
}

async function cambiarEstado(id, estado) {
    await fetch(`${API_URL}/${id}`, {
        method: "PATCH",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({estado})
    });
    listarRetos();
}

async function eliminarReto(id) {
    if (!confirm('Eliminar reto #' + id + '?')) return;
    await fetch(`${API_URL}/${id}`, { method: "DELETE" });
    listarRetos();
}

document.getElementById("btn-crear").addEventListener("click", crearReto);
document.getElementById("btn-filtrar").addEventListener("click", () => {
    const c = document.getElementById("filter-categoria").value;
    const d = document.getElementById("filter-dificultad").value;
    listarRetos(c, d);
});
document.getElementById("btn-limpiar").addEventListener("click", () => {
    document.getElementById("filter-categoria").value = "";
    document.getElementById("filter-dificultad").value = "";
    listarRetos();
});

// carga inicial
listarRetos();
