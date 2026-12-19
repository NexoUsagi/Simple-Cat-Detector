const form = document.getElementById("predict-form");
const resultBox = document.getElementById("result");

form.addEventListener("submit", async (e) => {
    e.preventDefault();

    const payload = {
    furry: document.getElementById("furry").value,
    n_legs: Number(document.getElementById("n_legs").value),
    can_meowing: document.getElementById("can_meowing").value,
    has_claws: document.getElementById("has_claws").value,
    };

    try {
    const res = await fetch("/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
    });

    const data = await res.json();
    const reqId = res.headers.get("X-Request-ID");
    const procMs = res.headers.get("X-Process-Time-Ms");

    resultBox.textContent = JSON.stringify(
        {
        http_status: res.status,
        request_id: reqId,
        process_time_ms: procMs,
        response: data,
        },
        null,
        2
    );
    } catch (err) {
    resultBox.textContent = "Connection error: " + err.message;
    }
});