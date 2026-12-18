# sentiment-analysis-app
Cloud-hosted AI sentiment analysis service using DistilBERT and Gradio.

## Model
- **Hugging Face Model:** `distilbert-base-uncased-finetuned-sst-2-english`
- **Task:** Sentiment classification (CPU inference)

## Deployment
- **Public URL:** [https://sentiment-final-1-0.onrender.com](https://sentiment-final-1-0.onrender.com)
- **Docker Hub Image:** `donatgashi/sentiment-final:1.0`

## Run Locally
```bash
docker run -p 7860:7860 donatgashi/sentiment-final:1.0
```
Open `http://localhost:7860`.

## Safety & Privacy
- Enforces a maximum input length to prevent abuse/overload.
- No personal data or user inputs are stored.

## CONTRIBUTIONS
- **Donat Gashi:** Built the Gradio interface, integrated the DistilBERT sentiment pipeline with input-length limits and no data retention, authored the `Dockerfile`, pushed `donatgashi/sentiment-final:1.0` to Docker Hub, and managed the GitHub repository and `README.md`.
- **Ermona Krasniqi:** Selected and benchmarked the CPU-compatible Hugging Face model, verified local `docker run -p 7860:7860` behavior and edge-case inputs, and assisted with documentation and testing.
- **Ylleza Rama:** Configured the Render cloud deployment at `[https://sentiment-final-1-0.onrender.com](https://sentiment-final-1-0.onrender.com)`, verified hostname routing and cold-start stability, and led the pitch deck structure and presentation prep.
