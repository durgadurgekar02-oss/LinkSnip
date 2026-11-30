
function shortenURL() {
    const longUrl = document.getElementById("longUrl").value;
    const result = document.getElementById("result");

    if (longUrl.trim() === "") {
        result.innerText = "Please enter a URL first!";
        return;
    }

    try {
        const url = new URL(longUrl);

        if (url.protocol !== "http:" && url.protocol !== "https:") {
            throw new Error("Invalid URL");
        }

        const shortCode = Math.random().toString(36).substring(2, 8);

        result.innerHTML =
            "Your demo short code: " + shortCode;

    } catch (error) {
        result.innerText = "Please enter a valid URL!";
    }
}
