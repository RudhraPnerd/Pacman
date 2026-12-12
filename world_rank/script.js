const SUPABASE_URL = "https://djkzmqflseclcampraol.supabase.co";
const SUPABASE_KEY = "sb_publishable_ziXYI2ACZX_IFZyPUudffQ_Xouk0Fr5";
async function loadLeaderboard() {
  const tbody = document.getElementById("leaderboard-body");
  try {
    const response = await fetch(
      `${SUPABASE_URL}/rest/v1/leaderboard?select=*&order=high_score.desc&limit=20`,
      {
        headers: {
          "apikey": SUPABASE_KEY,
          "Authorization": `Bearer ${SUPABASE_KEY}`
        }
      }
    );
    if (!response.ok) {
      throw new Error("Failed to load leaderboard");
    }
    const data = await response.json();
    if (data.length === 0) {
      tbody.innerHTML = `<tr><td colspan="4" class="loading">No scores yet. Be the first!</td></tr>`;
      return;
    }
    tbody.innerHTML = data.map((player, index) => `
      <tr>
        <td class="rank">#${index + 1}</td>
        <td class="name">${escapeHtml(player.name)}</td>
        <td>${player.wins ?? 0}</td>
        <td class="score">${player.high_score.toLocaleString()}</td>
      </tr>
    `).join("");

  } catch (err) {
    console.error(err);
    tbody.innerHTML = `<tr><td colspan="4" class="loading">Could not load leaderboard</td></tr>`;
  }
}
function escapeHtml(text) {
  const div = document.createElement("div");
  div.textContent = text;
  return div.innerHTML;
}
loadLeaderboard();
setInterval(loadLeaderboard, 30000);