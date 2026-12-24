# Try the demo

Explore the real app with sample projects. A scripted agent stands in for a real one, so you need no agent account and nothing is charged.

```mermaid
flowchart LR
  You["You"] --> App["Stedra app"]
  App --> Demo["Demo server"]
  Demo --> Projects["Two sample projects<br/>with work in progress"]
  Demo --> Agent["Scripted agent"]
```

You need [Git](https://git-scm.com/downloads), [uv](https://docs.astral.sh/uv/) and [Node.js](https://nodejs.org/).

## 1. Start the demo server

```bash
git clone https://github.com/mfgaspar/stedra.git
cd stedra
uv run python app/dev/demo_server.py
```

Leave it running. After about a minute it prints `Ready`, with the address it uses: normally `http://127.0.0.1:8765`.

## 2. Open the app

In a second terminal, from the same `stedra` folder:

```bash
cd app
npm install
npm run dev
```

Open `http://localhost:5173`. On **Connect**, add the address from step 1.

## 3. Things to try

Open the **billing-engine-v2** project. It has work in every state:

| Try this | How |
|---|---|
| Answer a review | Open an item that needs attention, read the evidence and approve |
| See finished work | Open a completed item and select its steps |
| Fix a failed check | Open a buggy item and choose **Retry** |
| Start something new | Choose **New Feature / Bug** and describe an idea |
| Import from a backlog | Open the **Import** tab and select a sample issue |
| Plan with the agent | Open **Intention & Foundation** and describe a goal |

## When you are done

Press Ctrl+C in both terminals. The demo deletes its sample projects and never touches your own.

The agent's work, the costs and the backlog issues are made up; the app and its server are the real ones. Ready for your own project? [Install Stedra](install.md).

Working on Stedra itself? The [demo server notes](https://github.com/mfgaspar/stedra/blob/main/app/dev/README.md) cover its options and test data.
