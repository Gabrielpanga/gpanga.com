const clock = document.getElementById('clock');
if (clock) {
  const localTime = new Intl.DateTimeFormat('en-GB', {
    timeZone: 'America/Argentina/Buenos_Aires',
    hour: '2-digit', minute: '2-digit'
  });
  const update = () => { clock.textContent = localTime.format(new Date()); };
  update();
  setInterval(update, 10000);
}
