function checkSpelling() {
    const text = document.getElementById("inputText").value;

    fetch("/check", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text })
    })
    .then(response => response.json())
    .then(data => {
        document.getElementById("result").innerText = data.corrected;
    });
}
