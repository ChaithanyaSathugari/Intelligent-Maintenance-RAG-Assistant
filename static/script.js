async function askQuestion() {

    const questionInput =
        document.getElementById("question");

    const question = questionInput.value.trim();

    const answerSection =
        document.getElementById("answerSection");

    const loading =
        document.getElementById("loading");

    const button =
        document.getElementById("analyzeBtn");

    const answer =
        document.getElementById("answer");

    const chunksDiv =
        document.getElementById("chunks");

    const error =
        document.getElementById("error");

    const category =
        document.getElementById("category");

    const priority =
        document.getElementById("priority");


    if (!question) {

        error.textContent =
            "Please enter a maintenance question.";

        return;
    }


    loading.classList.remove("hidden");

    answerSection.classList.add("hidden");

    error.textContent = "";

    button.disabled = true;


    try {

        const response = await fetch("/ask", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                question: question
            })

        });


        const data = await response.json();


        if (!response.ok) {

            throw new Error(
                data.detail || "Something went wrong."
            );

        }


        answer.textContent = data.answer;

        category.textContent = data.category;

        priority.textContent = data.priority;


        chunksDiv.innerHTML = "";


        if (data.chunks.length === 0) {

            chunksDiv.textContent =
                "No relevant document chunks found.";

        }


        data.chunks.forEach((chunk, index) => {

            const chunkElement =
                document.createElement("div");

            chunkElement.className = "chunk";


            const heading =
                document.createElement("strong");

            heading.textContent =
                `Chunk ${index + 1} - ${chunk.source}`;

            chunkElement.appendChild(heading);


            if (chunk.page !== null &&
                chunk.page !== undefined) {

                const pageInfo =
                    document.createElement("p");

                pageInfo.textContent =
                    `Page: ${chunk.page}`;

                chunkElement.appendChild(pageInfo);

            }


            const content =
                document.createElement("p");

            content.textContent = chunk.text;

            chunkElement.appendChild(content);


            const score =
                document.createElement("p");

            score.className = "score";

            score.textContent =
                `Similarity Score: ${chunk.score.toFixed(4)}`;

            chunkElement.appendChild(score);


            chunksDiv.appendChild(chunkElement);

        });


        answerSection.classList.remove("hidden");

    }

    catch (err) {

        error.textContent = err.message;

    }

    finally {

        loading.classList.add("hidden");

        button.disabled = false;

    }

}