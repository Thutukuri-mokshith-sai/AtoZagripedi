// prediction/pricedetection.js
const express = require("express");
const multer = require("multer");
const { spawn } = require("child_process");
const path = require("path");
const fs = require("fs");

const router = express.Router();
const upload = multer({ dest: "uploads/" });

router.post("/pricedetection", upload.single("image"), (req, res) => {
  const originalExtension = path.extname(req.file.originalname);
  const rawPath = req.file.path;
  const renamedPath = rawPath + originalExtension;

  // Rename with original extension
  fs.renameSync(rawPath, renamedPath);

  const imagePath = path.resolve(renamedPath).replace(/\\/g, "/");

  const python = spawn("python", ["prediction/pricedetection.py", imagePath]);

  let resultData = "";

  python.stdout.on("data", (data) => {
    resultData += data.toString();
  });

  python.stderr.on("data", (data) => {
    console.error("Python error:", data.toString());
  });

  python.on("close", () => {
    fs.unlinkSync(renamedPath); // Clean up

    try {
      const jsonLine = resultData
        .trim()
        .split("\n")
        .find((line) => line.trim().startsWith("{") && line.trim().endsWith("}"));
      const result = JSON.parse(jsonLine);
      res.json(result);
    } catch (e) {
      console.error("Failed to parse result:", resultData);
      res.status(500).json({ error: "Failed to parse Python result" });
    }
  });
});

module.exports = router;
