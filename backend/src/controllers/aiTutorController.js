import { GoogleGenAI } from '@google/genai';

const SAFE_DEFAULT_GEMINI_MODEL = 'gemini-4-hydrogen';

let cachedClient = null;
let cachedKey = '';

export function resolveGeminiModel(env = process.env) {
  const configured = typeof env.GEMINI_MODEL === 'string' ? env.GEMINI_MODEL.trim() : '';
  return configured || SAFE_DEFAULT_GEMINI_MODEL;
}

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

export async function explain(req, res) {
  const query = String(req.body.query || '').trim();
  if (!query) {
    return res.status(400).json({
      error: 'Please enter a DSA question or topic to explain.',
      details: [{ field: 'query', message: 'Please enter a DSA question or topic to explain.' }],
    });
  }

  const apiKey = (process.env.GEMINI_API_KEY || '').trim();
  const model = resolveGeminiModel(process.env);

  if (!apiKey) {
    return res.status(503).json({
      error:
        'AI Tutor is temporarily unavailable because GEMINI_API_KEY is not configured on the server. Set GEMINI_API_KEY in your environment variables to enable live explanations.',
    });
  }

  const topic =
    typeof req.body.topic === 'string' && req.body.topic.trim()
      ? req.body.topic.trim()
      : 'Data Structures and Algorithms';

  const systemInstruction =
    'You are CodeSystem AI Tutor, an elite Data Structures & Algorithms educator. ' +
    'Explain algorithms clearly and concisely: 1) Intuitive explanation, 2) Small example & step-by-step dry run, ' +
    '3) Time & Space complexity, 4) Short hint without spoiling the full solution unless asked.';

  try {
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
      return res.status(502).json({
        error: 'The AI Tutor model returned an empty response. Please try again shortly.',
      });
    }

    return res.json({
      source: 'gemini_api',
      model,
      explanation,
    });
  } catch (err) {
    const upstreamStatus = Number(err?.status) || 0;
    const rawMessage = err instanceof Error ? err.message : 'Upstream AI Tutor model request failed.';
    const safeMessage = apiKey ? rawMessage.split(apiKey).join('[REDACTED]') : rawMessage;

    if (upstreamStatus === 400 || upstreamStatus === 401 || upstreamStatus === 403) {
      return res.status(503).json({
        error:
          'AI Tutor could not authenticate with Gemini. Verify GEMINI_API_KEY and GEMINI_MODEL in your server environment.',
      });
    }
    if (upstreamStatus === 429 || upstreamStatus === 503) {
      return res.status(503).json({
        error:
          'AI Tutor is currently rate-limited or temporarily unavailable upstream. Please wait a moment and try again.',
      });
    }
    return res.status(502).json({
      error: `AI Tutor upstream model request failed (${model}): ${safeMessage}`,
    });
  }
}
