// Netlify Serverless Function for Flappy Nate Leaderboard
let inMemoryScores = [
  { id: 1, name: "Nate", score: 50, mode: "trippy", hat: "no_hat", date: new Date().toISOString(), ts: Date.now() },
  { id: 2, name: "Dave", score: 25, mode: "trippy", hat: "no_hat", date: new Date().toISOString(), ts: Date.now() }
];

exports.handler = async (event, context) => {
  const headers = {
    'Access-Control-Allow-Origin': '*',
    'Access-Control-Allow-Headers': 'Content-Type',
    'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
    'Content-Type': 'application/json'
  };

  if (event.httpMethod === 'OPTIONS') {
    return { statusCode: 200, headers, body: '' };
  }

  if (event.httpMethod === 'GET') {
    return {
      statusCode: 200,
      headers,
      body: JSON.stringify({ status: 'success', scores: inMemoryScores, players: inMemoryScores })
    };
  }

  if (event.httpMethod === 'POST') {
    try {
      const data = JSON.parse(event.body || '{}');
      const name = String(data.name || 'Nate').trim().slice(0, 14) || 'Nate';
      const score = Number(data.score) || 0;
      const mode = data.mode || 'trippy';
      const hat = data.hat || 'no_hat';
      const nowTs = Date.now();
      const nowIso = new Date().toISOString();

      let matched = inMemoryScores.find(p => p.name.toLowerCase() === name.toLowerCase());
      if (matched) {
        if (score > matched.score) {
          matched.score = score;
          matched.date = nowIso;
          matched.ts = nowTs;
          matched.mode = mode;
          matched.hat = hat;
        }
        matched.name = name;
      } else {
        inMemoryScores.push({
          id: inMemoryScores.length + 1,
          name: name,
          score: score,
          mode: mode,
          hat: hat,
          date: nowIso,
          ts: nowTs
        });
      }

      inMemoryScores.sort((a, b) => (b.score - a.score) || (a.ts - b.ts));
      inMemoryScores.forEach((p, idx) => { p.id = idx + 1; });

      const rankIndex = inMemoryScores.findIndex(p => p.name.toLowerCase() === name.toLowerCase());
      const rank1 = rankIndex + 1;

      return {
        statusCode: 200,
        headers,
        body: JSON.stringify({
          status: 'success',
          message: `Score saved! #${rank1} on the board`,
          rank: rankIndex,
          rank1: rank1,
          scores: inMemoryScores,
          players: inMemoryScores,
          lb: { ok: true, detail: `live lounge synced (#${rank1})` }
        })
      };
    } catch (e) {
      return {
        statusCode: 400,
        headers,
        body: JSON.stringify({ status: 'error', message: e.message })
      };
    }
  }

  return { statusCode: 404, headers, body: 'Not Found' };
};
