# Actions Security Lab

## What is this?

---

This is a small lab where I practice how to make CI pipeline and initialize code to runner using Checkout actions.

---

## What does it do?

---

works for push and pull requests that install dependencies and run unit tests.

---

## How to run it locally

---

```

pip install flask pytest
pytest test_app.py
python app.py
```

---

## Project structure

---

```

├───.github
│ └───workflows
│ └───ci.yml
├─── app.py
└─── test_app.py

```

---

## What I learned?

---

Learned how to make github Workflow using yml file, how it works, what will happened if it fails during test and what is github runner.
learned what happened if a file is broken in the CI pipeline and how to know the error

---
