# Ankush Singh

I build full-stack applications and tools for reviewing AI responses. I study computer science at BITS Pilani and Scaler School of Technology in Bengaluru.

[Email](mailto:ankushsingh21123@gmail.com) - [Founder profile](https://casano.in/founder) | [GitHub projects](https://github.com/ankushsingh21123-blip?tab=repositories)

## Engineering samples

- [RouteWise](https://github.com/ankushsingh21123-blip/routewise) - Send a support message to one of 77 banking intents, and route anything under 0.70 confidence to a human instead of guessing. Flask API on PostgreSQL with a trained classifier, scored on a held-out split (0.91 macro-F1). [Live demo](https://routewise-coral-eight.vercel.app).
- [EvalTrack](https://github.com/ankushsingh21123-blip/evaltrack) - Score responses against a weighted rubric and compare two reviewers with Cohen's kappa.
- [RoleProof Desk](https://github.com/ankushsingh21123-blip/roleproof-desk) - Create a ticket, change its status and reload the queue to check persistence. Includes Python API and Playwright tests.
- [Semantic Support Atlas](https://github.com/ankushsingh21123-blip/rag-demo) - Trace a retrieved answer to a quoted passage using FastAPI and pgvector.

- [SCOR AI](https://scorai.casano.in/) - Estimate annual loss from a scenario. For example, a 5% annual probability and $10,000 impact yield $500 in expected annual loss.

## Local commerce

Piyush Yadav and I co-founded **[Casano](https://casano.in/)**. We’re starting in Bengaluru’s 560100 area. We’re building a way to choose clothes from local shops, try them at your door for 10 minutes and pay for what you keep plus delivery. [Check availability](https://casano.in/availability) · [Why our mobile storefront made shoppers wait twice](https://casano.in/journal)

## Try a project

[Browse eleven working demos](https://ankushsingh21123-blip.github.io/ankushsingh21123-blip/). Each has a short exercise and a link to the code.

- [Try the merchant order desk](https://ankushsingh21123-blip.github.io/dunkandar/). Complete a fictional order, then replay it to check that the total stays the same.
- [Plan a deadline](https://ankushsingh21123-blip.github.io/fomo/). Export open items to your calendar with a 30-minute reminder.
- [Explore the QA results](https://ankushsingh21123-blip.github.io/qa-autopilot/). Compare a passing baseline with a flaky one and see when a score would be misleading.

| Project | What you can do |
| --- | --- |
| [Reel Notebook](https://github.com/ankushsingh21123-blip/reel-notebook) | Turn saved Instagram links into a searchable PDF on your own computer. [Open the sample](https://ankushsingh21123-blip.github.io/reel-notebook/sample.pdf). |
| [FitRoute](https://github.com/ankushsingh21123-blip/fitroute) | [Run a model in your browser](https://ankushsingh21123-blip.github.io/fitroute/) and see whether it recognises two ways of asking about a late order. |
| [Piplet](https://github.com/ankushsingh21123-blip/personal-ai) | Keep a browser session open across assistant requests and [see how queued jobs retry after a dropped connection](https://github.com/ankushsingh21123-blip/personal-ai/blob/main/app/queue.js). |
| [Dukaan Diary](https://github.com/ankushsingh21123-blip/dukaan-diary) | Make a bill, record *udhaar* (store credit) and check the day’s sales offline. |
| [ShopInbox](https://github.com/ankushsingh21123-blip/shopinbox-agent) | [Try the inbox demo](https://ankushsingh21123-blip.github.io/shopinbox-agent/) to sort incoming orders and review a draft reply before approving it. |
| [Messs](https://github.com/ankushsingh21123-blip/messs) | [Explore sample meal counts](https://ankushsingh21123-blip.github.io/messs/) and move the cutoff to see how the peak hour changes. |

## What I learned building FitRoute

A simple TF-IDF classifier got all 576 synthetic requests right when only the product names changed. When both the product names and wording were new, it got 344 right. My fine-tuned MiniLM model got 434 right on that same test.

[Read the experiment](https://github.com/ankushsingh21123-blip/fitroute/blob/84a37ba76af1c4b4081951d12e89b66032a4b692/PAPER.md) · [Check the predictions](https://github.com/ankushsingh21123-blip/fitroute/blob/84a37ba76af1c4b4081951d12e89b66032a4b692/results/predictions.csv)

[Biography](https://ankushsingh21123-blip.github.io/PeronalPortfolio/ankush-singh-rajput.html) · [LinkedIn](https://www.linkedin.com/in/ankush-singh-8b43b3388/) · [Casano email](mailto:ankush@casano.in)
