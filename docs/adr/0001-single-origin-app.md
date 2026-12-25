# One origin: Next.js static export served by FastAPI

Status: proposed, for the Architecture Owner's review.

We serve the exported web client and the API from one FastAPI process backed by PostgreSQL. It is one thing to deploy and needs no cross-origin setup. The cost is that Next.js server rendering and server actions are unavailable, so every data operation goes through the API, which enforces the same rules for the interface and for direct calls.
