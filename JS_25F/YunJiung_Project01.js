console.log("hello project01");

//Global variables
let scheduleGames = [];
let currentGameIndex = 0;

let highlights = [];
let currentHighlightIndex = 0;


// calling API with error handling
async function fetchAPI(url) {
  try {
    const response = await fetch(url);
    if (!response.ok) {
      return { status: response.status, result: null, error: `HTTP error: ${response.status}` };
    }
    const data = await response.json();
    return { status: 200, result: data, error: null };
  } catch (err) {
    return { status: 0, result: null, error: err.message || "Network error" };
  }
}

// dropdown options on page load
window.onload = function () {
  // console.log("DOM loaded");
  yearOptions();
  monthOptions();
  dayOptions();
};

// year optuions
function yearOptions() {
  let yearSelect = document.getElementById('syear');
  for (let i = 2015; i <= 2025; i++) {
    let option = document.createElement('option');
    option.value = i;
    option.text = i;
    yearSelect.appendChild(option);

    if (i === 2023) {
      option.selected = true;
    }
  }
}

//month options
function monthOptions() {
  let monthSelect = document.getElementById('smonth');
  for (let i = 1; i <= 12; i++) {
    let option = document.createElement('option');
    option.value = i < 10 ? "0" + i : i;
    option.text = i < 10 ? "0" + i : i;
    monthSelect.appendChild(option);

    if (i === 5) {
      option.selected = true;
    }
  }
}

// date options
function dayOptions() {
  let daySelect = document.getElementById('sday');
  for (let i = 1; i <= 31; i++) {
    let option = document.createElement('option');
    option.value = i < 10 ? "0" + i : i;
    option.text = i < 10 ? "0" + i : i;
    daySelect.appendChild(option);

    if (i === 19) {
      option.selected = true;
    }
  }
}

// get input date
function getSelectedDate() {
  let year = document.getElementById('syear').value;
  let month = document.getElementById('smonth').value;
  let day = document.getElementById('sday').value;
  return `${year}-${month}-${day}`;
}

// get elements to update
function getInputElements() {
  let gamePkInput = document.getElementById('gamepk');
  let homeTeamName = document.getElementById('htmn');
  let awayTeamName = document.getElementById('atmn');
  let highlight = document.getElementById('highlight');
  let game_result = document.getElementById('game_result');
  let headline_id = document.getElementById('headline_id');
  return { gamePkInput, homeTeamName, awayTeamName, highlight, game_result, headline_id };
}

//Display game data
async function displayGame(game) {
  const { gamePkInput, homeTeamName, awayTeamName, highlight, game_result, headline_id } = getInputElements();

  game_result.hidden = false;
  gamePkInput.value = game.gamePk;
  homeTeamName.value = game.teams.home.team.name;
  awayTeamName.value = game.teams.away.team.name;

  // fetch highlight data
  const highlightURL = `https://statsapi.mlb.com/api/v1/game/${game.gamePk}/content`;
  const highlightResponse = await fetchAPI(highlightURL);

  if (highlightResponse.status !== 200) {
    alert("Failed to fetch highlight: " + highlightResponse.error);
    return;
  }

  // store all highlights for navigation
  highlights = highlightResponse.result.highlights?.highlights?.items || [];
  currentHighlightIndex = 0;

  if (highlights.length === 0) {
    headline_id.value = "No highlights available.";
    highlight.value = "";
  } else {
    const first = highlights[currentHighlightIndex];
    headline_id.value = first.id;
    highlight.value = first.headline;
  }
}

// update highlight display
function updateHighlightDisplay() {
  const { highlight, headline_id } = getInputElements();
  const item = highlights[currentHighlightIndex];
  headline_id.value = item.id;
  highlight.value = item.headline;
}


// search MLB games
async function searchMLB() {
  console.log("search MLB data");
  let date = getSelectedDate();
  if (isNaN(new Date(date).getTime())) {
    alert("Invalid date. Please try again.");
    return;
  }

  let apiURL = `https://statsapi.mlb.com/api/v1/schedule/games/?sportId=1&startDate=${date}&endDate=${date}`;
  // calling first API (schedule)
  const scheduleResponse = await fetchAPI(apiURL);
  if (scheduleResponse.status !== 200) {
    alert("Failed to fetch schedule: " + scheduleResponse.error);
    return;
  }

  const games = scheduleResponse.result.dates[0]?.games || [];
  if (games.length === 0) {
    alert("No games found for this date.");
    return;
  }

  scheduleGames = games;
  currentGameIndex = 0;
  await displayGame(scheduleGames[currentGameIndex]);

}

async function nextGame() {
  console.log("next game");

  if (scheduleGames.length === 0) {
    alert("Please search first.");
    return;
  }
  if (currentGameIndex < scheduleGames.length - 1) {
    currentGameIndex++;
    await displayGame(scheduleGames[currentGameIndex]);
  } else {
    alert("This is the last game of the day.");
  }
}

async function preGame() {
  console.log("previous game");

  if (scheduleGames.length === 0) {
    alert("Please search first.");
    return;
  }
  if (currentGameIndex > 0) {
    currentGameIndex--;
    await displayGame(scheduleGames[currentGameIndex]);
  } else {
    alert("This is the first game of the day.");
  }
}

async function nextHighlight() {
  console.log("next highlight");

  if (highlights.length === 0) {
    alert("No highlights available.");
    return;
  }
  if (currentHighlightIndex < highlights.length - 1) {
    currentHighlightIndex++;
    updateHighlightDisplay();
  } else {
    alert("This is the last highlight.");
  }
}

async function preHighlight() {
  console.log("previous highlight");
  if (highlights.length === 0) {
    alert("No highlights available.");
    return;
  }
  if (currentHighlightIndex > 0) {
    currentHighlightIndex--;
    updateHighlightDisplay();
  } else {
    alert("This is the first highlight.");
  }

}

// Show the playback video at another tab
async function runPlayback() {
  console.log("run playback");
  const { gamePkInput } = getInputElements();
  console.log("Game PK:", gamePkInput.value);

  const playbackResponse = await fetchAPI(`https://statsapi.mlb.com/api/v1/game/${gamePkInput.value}/content`);

  if (playbackResponse.status !== 200) {
    alert("Failed to fetch Playback: " + playbackResponse.error);
    return;
  }

  const playbackURL = playbackResponse.result.highlights?.highlights?.items[0]?.playbacks[0]?.url || null;
  console.log("Playback URL:", playbackURL);
  if (!playbackURL) {
    alert("No Playback URL available.");
    return;
  }
  window.open(playbackURL, "_blank").focus();
}
