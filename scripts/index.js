//
// Original https://docs.metamask.io/services/reference/ethereum/quickstart/
// I create a .env with my API_KEY
// To run it: node index.js


const path = require('path');
const os = require('os');
require('dotenv').config({
    // 1. Get the directory and 2. Join with filename
    path: path.resolve(__dirname, '.env'),
    debug: true // Equivalent to verbose=True in Python
});

// 3. Verify loading
const dotenvPath = path.resolve(__dirname, '.env');
const fs = require('fs');

console.log(`Looking for .env at: ${dotenvPath}`);
console.log(`Found it? ${fs.existsSync(dotenvPath)}`);

// Access the variable
const apiKey = process.env.API_KEY;
console.log(`Using API Key: ${apiKey}`);

// Infura Request Logic
const url = `https://mainnet.infura.io/v3/${apiKey}`;

const payload = {
    jsonrpc: "2.0",
    method: "eth_blockNumber",
    params: [],
    id: 1
};

async function getBlockNumber() {
    try {
        const response = await fetch(url, {
            method: 'POST',
            body: JSON.stringify(payload),
            headers: { 'Content-Type': 'application/json' }
        });

        const data = await response.json();
        console.log(data);
    } catch (error) {
        console.error("Error fetching data:", error);
    }
}

getBlockNumber();