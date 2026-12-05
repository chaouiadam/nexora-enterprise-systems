# Nexora Enterprise Systems

**Internal IT support, from ticket intake to resolution.**

Nexora Enterprise Systems is Adam Chaoui’s IT service desk project. It focuses on collecting the details a support team needs up front and making it clear which requests still need attention.

[Try the live demo on PythonAnywhere](https://adamchaoui.pythonanywhere.com/#demo)

## Try the workflow

1. Enter a fictional employee ID, select a department, and describe an IT issue.
2. Submit the request. The demo assigns a ticket number and adds it to the queue.
3. Select **Resolve** on an open ticket. The queue updates its open and resolved counts.

| Feature | What it demonstrates |
| --- | --- |
| Structured intake | Employee ID, department, and issue summary on each ticket |
| Queue visibility | Ticket identifiers, sample requests, and open and resolved counts |
| Resolution | A status change that updates the queue immediately |

## What I built

I designed the ticket intake and queue workflow, implemented the interactive demo with HTML, CSS, and vanilla JavaScript, and deployed the site on PythonAnywhere using Python and WSGI. I used AI tools during development to refine the workflow and interface.

The public demo runs in the browser using fictional records. Ticket changes reset when the page reloads. Business beta testing focuses on how easily users can submit requests and how much follow-up a support team needs before it can act.

## Run locally

With Python 3 installed, run:

```bash
python app.py
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000). No external Python packages are required.
