const form = document.getElementById("noteForm");
const notesList = document.getElementById("notesList");

async function fetchNotes() {
    const res = await fetch("http://localhost:5000/notes");
    const notes = await res.json();
    notesList.innerHTML = "";
    notes.forEach(n => {
        const li = document.createElement("li");
        li.textContent = `${n.title}: ${n.content}`;
        notesList.appendChild(li);
    });
}

form.addEventListener("submit", async e => {
    e.preventDefault();
    const title = document.getElementById("title").value;
    const content = document.getElementById("content").value;
    await fetch("http://localhost:5000/notes", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ title, content })
    });
    form.reset();
    fetchNotes();
});

fetchNotes();
