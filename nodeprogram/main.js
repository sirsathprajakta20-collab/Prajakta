// Display data
let displayData = () => {
  let tbody = document.getElementById("tbody");
  tbody.innerHTML = "";

  let storedUser = JSON.parse(localStorage.getItem("users")) || [];

  storedUser.forEach((user, index) => {
    tbody.innerHTML += `
      <tr>
        <td>${index + 1}</td>
        <td>${user.name}</td>
        <td>${user.username}</td>
        <td>${user.email}</td>
        <td>${user.phone}</td>
        <td>${user.address.city}</td>
      </tr>
    `;
  });
};

// Page load
displayData();

// Add user
let btn = document.getElementById("btn");

btn.addEventListener("click", () => {
  const email = document.getElementById("email").value;
  const username = document.getElementById("username").value;
  const password = document.getElementById("password").value;
  const name = document.getElementById("name").value;
  const city = document.getElementById("city").value;
  const phone = document.getElementById("phone").value;

  if (!email || !username || !name || !city || !phone) {
    alert("Please fill all fields");
    return;
  }

  let newUser = {
    email,
    password,
    name,
    phone,
    username,
    address: {
      city: city,
    },
  };

  let storedUser = JSON.parse(localStorage.getItem("users")) || [];

  storedUser.unshift(newUser);

  localStorage.setItem("users", JSON.stringify(storedUser));

  displayData();

  $('#addNewUser').modal('hide');

  document.querySelector("form").reset();
});
