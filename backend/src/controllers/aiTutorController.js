export async function explain(req, res, next) {
  try {
    const query = String(req.body.query || '').trim();
    if (!query) {
      return res.status(400).json({ error: 'Please enter a DSA question or topic to explain.' });
    }

    const apiKey = process.env.GEMINI_API_KEY || '';
    const model = process.env.GEMINI_MODEL || 'gemini-3.5-flash-lite';

    if (!apiKey) {
      return res.json({
        source: 'local_fallback',
        explanation:
          `### CodeSystem AI Tutor\n\n` +
          `**Question:** ${query}\n\n` +
          `Add \`GEMINI_API_KEY\` to your \`.env\` file and restart the Express backend to enable live Gemini tutoring.`,
      });
    }

    const systemInstruction =
      'You are CodeSystem AI Tutor, an elite DSA educator. Explain algorithms clearly: 1) Intuitive explanation, 2) Small example & dry run, 3) Time & Space complexity, 4) Short Java/Python hint.';

    const geminiRes = await fetch(
      `https://generativelanguage.googleapis.com/v1beta/models/${encodeURIComponent(model)}:generateContent?key=${encodeURIComponent(apiKey)}`,
      {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          contents: [
            {
              role: 'user',
              parts: [{ text: `${systemInstruction}\n\nStudent Query: ${query}` }],
            },
          ],
        }),
      }
    );

    const data = await geminiRes.json();
    if (!geminiRes.ok) {
      return res.status(geminiRes.status).json({
        error: data?.error?.message || `Gemini API error (${geminiRes.status})`,
      });
    }

    return res.json({ source: 'gemini_api', data });
  } catch (err) {
    return next(err);
  }
}
