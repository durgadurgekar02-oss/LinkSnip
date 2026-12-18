
const API_BASE =
    "https://ufxkq66v92.execute-api.ap-south-1.amazonaws.com";

// Shorten URL and Custom Alias

async function shortenURL() {
    const longUrl = document.getElementById("longUrl").value.trim();
    const alias = document.getElementById("customAlias").value.trim();
    const result = document.getElementById("result");
    const button = document.querySelector(".shortener-box button");

    result.className = "";

    if (!longUrl) {
        result.className = "error-message";
        result.innerText = "Please enter a URL first!";
        return;
    }

    if (alias && !/^[A-Za-z0-9-]{3,20}$/.test(alias)) {
        result.className = "error-message";
        result.innerText =
            "Custom alias must contain 3-20 letters, numbers or dashes.";
        return;
    }

    try {
        new URL(longUrl);

        button.disabled = true;
        result.innerText = "Generating short link...";

        const payload = { url: longUrl };

        if (alias) {
            payload.alias = alias;
        }

        const response = await fetch(API_BASE + "/shorten", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(payload)
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Something went wrong");
        }

        if (!data.code) {
            throw new Error("Short code was not returned");
        }

        const shortLink =
            API_BASE + "/" + encodeURIComponent(data.code);

        result.className = "success-message";
        result.textContent = "Your short link: ";

        const link = document.createElement("a");
        link.href = shortLink;
        link.textContent = shortLink;
        link.target = "_blank";
        link.rel = "noopener noreferrer";

        result.appendChild(link);
        result.appendChild(document.createElement("br"));

        const statsLink = document.createElement("a");
        statsLink.href = "#stats";
        statsLink.className = "stats-link";
        statsLink.textContent = "View Link Analytics";

        statsLink.addEventListener("click", function () {
            document.getElementById("statsCode").value = data.code;
            getStats();
        });

        result.appendChild(statsLink);

    } catch (error) {
        result.className = "error-message";
        result.innerText = "Error: " + error.message;

    } finally {
        button.disabled = false;
    }
}


// Get Link Analytics

async function getStats() {
    const code = document.getElementById("statsCode").value.trim();
    const result = document.getElementById("statsResult");
    const button = document.querySelector(".stats-box button");

    result.className = "";

    if (!code) {
        result.className = "error-message";
        result.innerText = "Please enter a short code!";
        return;
    }

    if (!/^[A-Za-z0-9-]{3,20}$/.test(code)) {
        result.className = "error-message";
        result.innerText = "Please enter a valid short code.";
        return;
    }

    try {
        button.disabled = true;
        result.innerText = "Loading analytics...";

        const response = await fetch(
            API_BASE + "/stats/" + encodeURIComponent(code),
            { cache: "no-store" }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Unable to retrieve stats");
        }

        const createdDate =
            new Date(data.createdAt).toLocaleString();

        result.textContent = "";

        const card = document.createElement("div");
        card.className = "stats-card";

        const heading = document.createElement("h3");
        heading.textContent = "Link Analytics";
        card.appendChild(heading);

        const clicks = document.createElement("div");
        clicks.className = "click-count";
        clicks.textContent = data.clicks ?? 0;
        card.appendChild(clicks);

        const fields = [
            ["Metric", "Total Clicks"],
            ["Short Code", data.code],
            ["Original URL", data.longUrl],
            ["Created On", createdDate]
        ];

        fields.forEach(function ([label, value]) {
            const row = document.createElement("p");
            const title = document.createElement("strong");

            title.textContent = label + ": ";
            row.appendChild(title);
            row.appendChild(document.createTextNode(String(value)));
            card.appendChild(row);
        });

        result.appendChild(card);

    } catch (error) {
        result.className = "error-message";
        result.innerText = "Error: " + error.message;

    } finally {
        button.disabled = false;
    }
}
