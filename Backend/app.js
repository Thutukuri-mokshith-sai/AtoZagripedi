const express = require('express');
const cors = require('cors');
const bodyParser = require('body-parser');
const predictionRoutes = require('./prediction/predictionHandler');
const db = require("./models");
require("dotenv").config();
const app = express();
app.use(cors());
app.use(bodyParser.json());

// Mount the prediction routes
app.use('/', predictionRoutes);
app.use(bodyParser.urlencoded({ extended: true }));

// Routes
const authRoutes = require("./routes/auth.routes");
app.use("/api/auth", authRoutes);
// Sync DB and start server
const pricedetection=require('./prediction/pricedetection');
app.use('/',pricedetection);
const PORT = process.env.PORT || 5000;

db.sequelize.sync({ force: true }).then(() => {
  console.log("✅ Database synced");
  app.listen(PORT, () => {
    console.log(`🚀 Server is running on http://localhost:${PORT}`);
  });
}).catch(err => {
  console.error("❌ Failed to sync database:", err.message);
});
