fetch("users.json")
  .then(response => response.json())
  .then(data => {
    localStorage.setItem("users", JSON.stringify(data.users));
  });

  const fs = require("fs");

const data = JSON.parse(fs.readFileSync("users.json"));
console.log(data.users);