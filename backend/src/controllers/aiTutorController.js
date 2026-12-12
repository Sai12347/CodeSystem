import { GoogleGenAI } from '@google/genai';

let cachedClient = null;
let cachedKey = '';

function getGeminiClient(apiKey) {
  if (cachedClient && cachedKey === apiKey) {
    return cachedClient;
  }
  cachedKey = apiKey;
  cachedClient = new GoogleGenAI({
    apiKey,
    httpOptions: {
      headers: {
        'User-Agent': 'aistudio-build',
      },
    },
  });
  return cachedClient;
}

export async function explain(req, res, next) {
  try {
    const query = String(req.body.query || '').trim();
    if (!query) {
      return res.status(400).json({ error: 'Please enter a DSA question or topic to explain.' });
    }
    if (query.length > 4000) {
      return res.status(400).json({ error: 'Question must be 4,000 characters or fewer.' });
    }

    const apiKey = (process.env.GEMINI_API_KEY || '').trim();
    const model = (process.env.GEMINI_MODEL || 'gemini-4-hydrogen').trim();

    if (!apiKey) {
      return res.status(503).json({
        error: 'GEMINI_API_KEY is not configured yet. Add GEMINI_API_KEY in Settings > Secrets (or .env) to enable the live Gemini AI Tutor.',
      });
    }

    const topic = typeof req.body.topic === 'string' && req.body.topic.trim()
      ? req.body.topic.trim()
      : 'Data Structures and Algorithms';

    const systemInstruction =
      'You are CodeSystem AI Tutor, an elite Data Structures & Algorithms educator. ' +
      'Explain algorithms clearly and concisely: 1) Intuitive explanation, 2) Small example & step-by-step dry run, ' +
      '3) Time & Space complexity, 4) Short hint without spoiling the full solution unless asked.';

    const ai = getGeminiClient(apiKey);
    const response = await ai.models.generateContent({
      model,
      contents: `Topic: ${topic}\n\nStudent Question: ${query}`,
      config: {
        systemInstruction,
      },
    });

    const explanation = (response.text || '').trim();
    if (!explanation) {
      return res.status(502).json({ error: 'Gemini returned an empty response. Please try again.' });
    }

    return res.json({
      source: 'gemini_api',
      model,
      explanation,
    });
  } catch (err) {
    const status = Number(err?.status) || 502;
    const rawMessage = err instanceof Error ? err.message : 'Gemini request failed.';
    const safeMessage = process.env.GEMINI_API_KEY
      ? rawMessage.split(process.env.GEMINI_API_KEY).join('[REDACTED]')
      : rawMessage;
    if (status === 400 || status === 401 || status === 403) {
      return res.status(status).json({
        error: 'Invalid or unauthorized Gemini API key. Check GEMINI_API_KEY in Settings > Secrets.',
      });
    }
    if (status === 429) {
      return res.status(429).json({
        error: 'Gemini API rate limit reached. Please wait a moment or check your quota in Settings > Secrets.',
      });
    }
    if (status >= 400 && status < 600) {
      return res.status(status).json({ error: safeMessage });
    }
    return next(err);
  }
}
