# Private Shorts preview

This is a one-shot Python job. No background schedule or publication is enabled.

## First test

Run with Python 3.11+, Pillow and FFmpeg with flite, libass and DejaVu fonts. Use python short.py for a local, offline coffee demo. Results land in output. Each MP4 has a companion JSON to review.

Alternatively build the container with docker build -t shorts . then run docker run --name first-short shorts and docker cp first-short:/tmp/shorts ./download. Remove the stopped test container after saving your output.

## Other modes

- MODE=coffee requests a single narration from Gemini using GEMINI_API_KEY. The sample is fictional and the prices are illustrative.
- MODE=news reads BBC Business RSS summaries and attempts one Gemini script request and at most one TTS request. Thin evidence or validation failure stops the run. The source, scene notes and narration are included in the private JSON. Confirm source rights, accuracy, freshness, duplication and captions manually. The number check is only a basic filter. No durable history yet.
- Optional PEXELS_API_KEY enables one stock video search per scene in these two modes. Unavailable clips revert to cards. Review stock rights before use. Timings use word counts rather than speech recognition.
- Keep keys in secret storage. Never add them to GitHub. In Cloud Run Jobs mount secrets as environment variables. OUTPUT_BUCKET is a private Cloud Storage bucket name without gs://. Use the job identity with object creator permission on that bucket only. Each job creates unique files. Without a bucket cloud outputs are ephemeral.
- For a first cloud test use one task, zero retries, a 10 minute timeout, 2 vCPU, 2 GiB, MODE=offline and a private output bucket. Check billing first. No account, deployment, scheduler, storage, or publishing is created by this package. Never run news on a schedule until review and deduplication are configured.

## Verification

Run `python -m unittest -v` before the demo. The tests use local data and mocked requests. For a smoke test run `python short.py --mode offline` with OUTPUT_BUCKET unset. Play the resulting MP4 and check that it has six illustrated scenes, captions and audible narration. The video is a preview for review. Nothing here posts to YouTube.

## Phone setup

Use a private Google Cloud project for any later deployment. Build this directory as a Docker container for a Cloud Run **Job**, with the repository branch set to the version you reviewed. The Dockerfile includes FFmpeg, fonts and Pillow. Use a private bucket for the MP4 and JSON. Start with one manual offline execution. Adding billing, storage, network traffic or additional jobs can incur charges. Review your account limits before enabling services.
