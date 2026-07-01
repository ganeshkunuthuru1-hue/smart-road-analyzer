function analyzeRoad() {
    let img = document.getElementById("img").value;

    fetch("/analyze", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ image: img })
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("result").innerHTML =
            `<h2>Score: ${data.score}</h2><h3>Condition: ${data.condition}</h3>`;
    });
}
