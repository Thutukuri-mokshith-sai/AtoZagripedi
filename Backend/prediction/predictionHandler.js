const express = require('express');
const { spawn } = require('child_process');

const router = express.Router();

// POST /predict
router.post('/predict', (req, res) => {
  const python = spawn('python', ['prediction/predict.py']);
  console.log(req.body);
  // Send the request body to the Python script
  python.stdin.write(JSON.stringify(req.body));
  python.stdin.end();

  let result = '';

  // Collect stdout
  python.stdout.on('data', (data) => {
    result += data.toString();
  });

  // Log stderr
  python.stderr.on('data', (data) => {
    console.error(`stderr: ${data}`);
  });

  // Handle end of script
  python.on('close', (code) => {
    try {
      const output = JSON.parse(result);
      res.json(output);
    } catch (err) {
      res.status(500).json({ error: 'Failed to parse Python response', raw: result });
    }
  });
});

module.exports = router;
