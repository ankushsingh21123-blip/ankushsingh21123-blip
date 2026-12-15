<div align="center">

# Ankush Singh

### Applied AI engineer · Founder of SCOR AI · Co-founder of Casano

I’m Ankush, also known as Lucky. I work between Bengaluru and Hyderabad. I build tools to measure what happens when AI agents make mistakes.

[Interactive portfolio](https://ankushsingh21123-blip.github.io/fieldwork/) · [Writing and projects](https://ankushsingh21123-blip.github.io/fieldwork/) · [casano.in/founder](https://casano.in/founder) · [SCOR AI](https://scorai.casano.in/) · [Casano](https://casano.in) · [X](https://x.com/ankush_sin62125) · [ankush@casano.in](mailto:ankush@casano.in)

</div>

---

## What I'm building

**[SCOR AI](https://scorai.casano.in/home/)** helps a team describe one decision an AI agent can make, model its financial impact and keep the assumptions beside the result. [Try the studio](https://scorai.casano.in/studio/) or [read the method](https://scorai.casano.in/methodology/).

**[Casano](https://casano.in/)** is a local fashion marketplace I’m building with Piyush Yadav. We’re starting in Bengaluru 560100 with shop-owned stock and a 10-minute doorstep trial. [Check availability](https://casano.in/availability) · [How I removed two mobile loading delays](https://casano.in/journal).

## Research notes

**[FitRoute](https://github.com/ankushsingh21123-blip/fitroute)** asks how much a support classifier learns from familiar wording. I fine-tuned the last transformer block of MiniLM for six fashion support intents. On 576 synthetic requests containing both new products and unfamiliar phrasing, the released model got 434 right. A frozen encoder got 413 right on the same examples.

[Try the model in your browser](https://ankushsingh21123-blip.github.io/fitroute/) · [Read the experiment and limitations](https://github.com/ankushsingh21123-blip/fitroute/blob/main/PAPER.md) · [Download the weights](https://github.com/ankushsingh21123-blip/fitroute/releases/tag/v1.0.0)


**[What can a 1% refund error rate hide?](https://scorai.casano.in/field-notes/)** In 10,000 synthetic refunds, the same 100 mistakes cost between $2,000 and $200,000 depending on which amounts were affected. This is a simulation with explicit assumptions.

[Interactive experiment](https://scorai.casano.in/field-notes/#experiment) · [Code and tests](research/refund-exposure/) · [27 test cases (CSV)](https://scorai.casano.in/assets/refund_results.csv)

## Selected work

| Repo | What it is |
| --- | --- |
| [SCORAI-platform](https://github.com/ankushsingh21123-blip/SCORAI-platform) | [Earlier SCOR AI platform prototype](https://scorai-platform.vercel.app/) |
| [SCOR-AI-Engine](https://github.com/ankushsingh21123-blip/SCOR-AI-Engine) | C++20 Monte-Carlo risk quantification engine |
| [casano-freshcheck](https://github.com/ankushsingh21123-blip/casano-freshcheck) | Checks whether an AI answer has gone stale |
| [casano-agentbench](https://github.com/ankushsingh21123-blip/casano-agentbench) | Agent evaluation tasks, scoring and offline fallbacks |
| [personal-ai](https://github.com/ankushsingh21123-blip/personal-ai) | A personal assistant with deny-first tool permissions and a fallback model chain |
| [rag-demo](https://github.com/ankushsingh21123-blip/rag-demo) | Semantic Support Atlas retrieves exact quotes with browser embeddings, FastAPI and pgvector |
| [evaltrack](https://github.com/ankushsingh21123-blip/evaltrack) | [Evaluation workbench](https://evaltrack-green.vercel.app) for model answers, with rater-agreement scoring |
| [qa-autopilot](https://github.com/ankushsingh21123-blip/qa-autopilot) | Turns plain-language test suites into Playwright runs, flags flaky checks |
| [dayspark](https://github.com/ankushsingh21123-blip/dayspark) | [Offline-first PWA](https://dayspark-pwa.netlify.app) for tasks, habits and gym progress |
| [messs](https://github.com/ankushsingh21123-blip/messs) | Cafeteria entry logging with face recognition |

[Browse project demos](https://scorai.casano.in/projects/) · [All public repositories](https://github.com/ankushsingh21123-blip?tab=repositories)

## How I work

I start with a failure I can reproduce. For a support assistant, that could be a stock answer that changed overnight or a request phrased differently from anything in the training set. I publish small test cases alongside the implementation so you can try a different assumption.

## Stack

Python · PyTorch · Hugging Face Transformers · Ollama · FastAPI · PostgreSQL · pgvector  
TypeScript · React · Next.js · Node.js · Tailwind · Java · C++ · Playwright

---

Computer Science student at **BITS Pilani** and **Scaler School of Technology** · [LinkedIn](https://www.linkedin.com/in/ankush-singh-8b43b3388/)
