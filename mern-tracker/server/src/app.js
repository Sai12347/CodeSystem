require('dotenv').config();
const express = require('express');
const cors = require('cors');
const problemRoutes = require('./routes/problemRoutes');
const { notFound, errorHandler } = require('./middleware/errorMiddleware');

const app = express();

app.use(cors());
app.use(express.json());

app.get('/api/health', (req, res) => {
  res.json({ status: 'ok' });
});

app.use('/api/problems', problemRoutes);
app.use(notFound);
app.use(errorHandler);

module.exports = app;
