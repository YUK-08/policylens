# PolicyLens: Team Contribution Note

**Team WebForge — Syon Sabnani (55%) & Yukta Kala (45%)**

**Syon Sabnani** led the backend and core logic of PolicyLens. He built the PDF text extraction pipeline with PyMuPDF, the section/clause/table splitting logic, and the weighted keyword and phrase matching engine. He implemented the citation mapping (clause and page number), confidence levels, and the "not found" honesty handling, along with the `logic.py` adapter that connects the engine to the Flask app. He also wrote the CLI test interface and extended test suite, and handled shared repository integration, documentation and final submission.

**Yukta Kala** led the frontend and integration work. She built the Flask routes, upload and question screens, the answer card with citation and confidence badge, the "not found" card, and error/loading states with a responsive mobile layout. She designed the logo and visual style, added PDF validation and error handling in `app.py`, and set up the GitHub repository and deployment configuration.

As a team, both members defined the product idea and features, selected the "Decode the Boring" theme, tested the system on the NSUT B.Tech Regulations (2019-20), and prepared the demo video and final presentation.

**AI disclosure:** The product idea, logic design and features were defined by the team. Perplexity and DeepSeek were used by Syon for research, debugging support and code review. Claude was used by Yukta for frontend code assistance and presentation slides. All AI-assisted output was reviewed, tested and understood by the team. The final application runs on a deterministic retrieval-and-citation pipeline — every answer is grounded in an extracted clause with its page number.

**Third-party libraries:** Flask, PyMuPDF, Gunicorn