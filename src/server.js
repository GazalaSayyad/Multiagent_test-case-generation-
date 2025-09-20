const express = require('express');
const multer = require('multer');
const cors = require('cors');
const path = require('path');
const fs = require('fs');

const app = express();
const port = 8080;

// Middleware
app.use(cors());
app.use(express.json()); // For JSON payloads
app.use(express.urlencoded({ extended: true })); // For form data

// Multer setup for file uploads
const upload = multer({ dest: 'uploads/' });

// Route to handle pipeline request
app.post('/run-pipeline', upload.single('document'), async (req, res) => {
  const file = req.file;
  const prompt = req.body.prompt;
  const quickPrompt = req.body.quick_prompt;
  const context = req.body.context;

  // Log inputs
  if (file) console.log('📄 Received file:', file.originalname);
  if (prompt) console.log('📝 Received prompt:', prompt);
  if (quickPrompt) console.log('💬 Received quick prompt:', quickPrompt);
  if (context) console.log('🧠 Received context:', context);

  // Simulate ADK agent pipeline
  const agentTrace = [
    { agent: 'Agent1', output: 'Parsed input and extracted key requirements.' },
    { agent: 'Agent2', output: 'Refined logic and structured test steps.' },
    { agent: 'Agent3', output: 'Validated test case and scored confidence.' }
  ];

  const testCase = {
    title: context ? "Refined Test Case" : "Generated Test Case",
    description: context
      ? "This test case was regenerated using additional user context."
      : "Initial test case generated from input.",
    confidence_score: context ? "98%" : "85%",
    steps: [
      "Step 1: Analyze input",
      "Step 2: Generate test logic",
      "Step 3: Validate expected outcome"
    ],
    expected_result: "System should behave according to defined requirements.",
    agent_trace: agentTrace
  };

  // Respond with structured JSON
  res.status(200).json({ test_case: testCase });
});

// Start server
app.listen(port, () => {
  console.log(`✅ Server is running at http://localhost:${port}/run-pipeline`);
});


// const express = require('express');
// const multer = require('multer');
// const cors = require('cors');

// const app = express();
// const port = 8080;

// // Set up Multer for handling file uploads
// const upload = multer({ dest: 'uploads/' });

// app.use(cors());

// // Route to handle pipeline request
// app.post('/run-pipeline', upload.single('document'), (req, res) => {
//   const file = req.file;
//   const prompt = req.body.prompt;
//   const quickPrompt = req.body.quick_prompt;

//   if (!file && !prompt && !quickPrompt) {
//     return res.status(400).json({ message: 'No file, prompt, or quick input received.' });
//   }

//   // Log received inputs
//   if (file) {
//     console.log('📄 Received file:', file.originalname);
//   }
//   if (prompt) {
//     console.log('📝 Received prompt:', prompt);
//     if (prompt.toLowerCase().includes('generate test case')) {
//       console.log('🚀 Initiating test case generation from detailed prompt...');
//       // Add your logic here
//     }
//   }
//   if (quickPrompt) {
//     console.log('💬 Received quick prompt:', quickPrompt);
//     if (quickPrompt.toLowerCase().includes('generate test case')) {
//       console.log('⚡ Initiating test case generation from quick input...');
//       // Add your logic here
//     }
//   }

//   res.status(200).json({ message: 'Data received and pipeline initiated.' });
// });

// app.listen(port, () => {
//   console.log(`✅ Server is running on http://localhost:${port}`);
// });