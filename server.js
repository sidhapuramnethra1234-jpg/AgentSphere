// Assessment 02: AgentSphere Core Platform Backend
const express = require('express');
const app = express();
app.use(express.json());

app.get('/api/health', (req, res) => {
  res.json({ status: 'AgentSphere Core API Running', version: '1.0.0' });
});

app.post('/api/agents', (req, res) => {
  const { tenantId, name, systemPrompt } = req.body;
  if (!tenantId || !name) {
    return res.status(400).json({ error: 'tenantId and name are required' });
  }
  res.status(201).json({ message: 'Agent created', data: { tenantId, name, systemPrompt } });
});

const PORT = process.env.PORT || 4000;
app.listen(PORT, () => console.log(`Backend running on port ${PORT}`));