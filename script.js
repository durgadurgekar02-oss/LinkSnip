
async function shortenURL() {
    const longUrl = document.getElementById("longUrl").value.trim();
    const result = document.getElementById("result");

    if (!longUrl) {
        result.innerText = "Please enter a URL first!";
        return;
    }

    try {
        const url = new URL(longUrl);

        if (url.protocol !== "http:" && url.protocol !== "https:") {
            throw new Error("Invalid URL");
        }

        result.innerText = "Generating short link...";

        const response = await fetch(
            "https://ufxkq66v92.execute-api.ap-south-1.amazonaws.com/shorten",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ url: longUrl })
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Something went wrong");
        }

        const shortLink =
            "https://ufxkq66v92.execute-api.ap-south-1.amazonaws.com/" + data.code;

        result.innerHTML = `Your short link: <a href="${shortLink}" target="_blank">${shortLink}</a>`;

    } catch (error) {
        result.innerText = "Error: " + error.message;
    }
}
