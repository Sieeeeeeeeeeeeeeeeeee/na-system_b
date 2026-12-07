const express = require("express");

const app = express();
const port = process.env.PORT || 3000;

app.get("/", (_request, response) => {
  response.json({ Hello: "World" });
});

if (require.main === module) {
  app.listen(port, "0.0.0.0", () => {
    console.log(`Express listening on port ${port}`);
  });
}

module.exports = app;