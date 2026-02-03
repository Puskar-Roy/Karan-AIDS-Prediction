const express = require('express');
const { spawn } = require('child_process');
const path = require('path');
const cors = require('cors');
const bodyParser = require('body-parser');

const app = express();
const PORT = 3900;

app.use(cors());
app.use(bodyParser.json());

app.post('/predict', (req, res) => {
    const { symptoms } = req.body;

    if (!symptoms || !Array.isArray(symptoms)) {
        return res.status(400).json({ error: 'Please provide a list of symptoms.' });
    }

    const scriptPath = path.join(__dirname, '..', 'predict_json.py');


    const symptomsArg = JSON.stringify(symptoms);


    const pythonExecutable = process.platform === 'win32'
        ? path.join(__dirname, '..', 'venv', 'Scripts', 'python.exe')
        : path.join(__dirname, '..', 'venv', 'bin', 'python');

    console.log('Platform:', process.platform);
    console.log('Using Python Executable:', pythonExecutable);

    const pythonProcess = spawn(pythonExecutable, [scriptPath, symptomsArg], {
        cwd: path.join(__dirname, '..')
    });

    let dataString = '';
    let errorString = '';

    pythonProcess.stdout.on('data', (data) => {
        dataString += data.toString();
    });

    pythonProcess.stderr.on('data', (data) => {
        errorString += data.toString();
    });

    pythonProcess.on('close', (code) => {
        if (code !== 0) {
            console.error(`Python script exited with code ${code}`);
            console.error(`Error: ${errorString}`);
            return res.status(500).json({ error: 'Internal Server Error', details: errorString });
        }

        try {
            const result = JSON.parse(dataString);
            res.json(result);
        } catch (e) {
            console.error('Failed to parse JSON from Python script');
            console.error('Output:', dataString);
            res.status(500).json({ error: 'Failed to process prediction', raw_output: dataString });
        }
    });
});

app.listen(PORT, () => {
    console.log(`Server is running on http://localhost:${PORT}`);
});
