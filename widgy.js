// Widgy • Text → JavaScript → Async (No Main)
// Moscow stays at UTC+3. Use the date at redraw, including on a cached response.
function moscowDay() {
  return new Date(Date.now() + 3 * 3600000).toISOString().slice(0, 10);
}

const url = "https://raw.githubusercontent.com/Che-Gevar/moon-widget/main/today.json";
fetch(url + "?day=" + moscowDay())
  .then(response => {
    if (!response.ok) throw new Error("HTTP " + response.status);
    return response.json();
  })
  .then(feed => {
    const day = moscowDay();
    const text = (feed.by_date && feed.by_date[day]) ||
                 (feed.date_iso === day && feed.widget_text);
    const label = day.slice(8) + "." + day.slice(5, 7);
    sendToWidgy(text || label + " · На этот день пока нет прогноза.");
  })
  .catch(() => sendToWidgy("Не удалось загрузить прогноз. Обнови виджет."));
