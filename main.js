const API = "https://your-backend-url/api";

fetch(`${API}/profile`)
  .then(res => res.json())
  .then(data => {
    document.getElementById("name").textContent = data.name;
    document.getElementById("role").textContent = data.role;
  });

fetch(`${API}/projects`)
  .then(res => res.json())
  .then(projects => {
    document.getElementById("projects").innerHTML =
      projects.map(p => `<h3>${p.title}</h3>`).join("");
  });

document.getElementById("contactForm").addEventListener("submit", async e => {
  e.preventDefault();
  await fetch(`${API}/contact`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      name: nameInput.value,
      email: emailInput.value,
      message: messageInput.value
    })
  });
  alert("Message sent!");
});
