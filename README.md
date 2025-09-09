# arXiv Digest Generator

Generate concise digests of arXiv papers by date and keywords using the OpenAI API.

## Setup
```bash
git clone <repo_url>
cd <repo>
python -m venv venv
source venv/bin/activate   # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

Create a `.env` file with:
```
OPENAI_API_KEY=your_api_key_here
```

## Usage
```bash
python app.py
```
Enter:
- Date (YYYY/MM/DD)
- Keywords (comma-separated)

A markdown digest will be saved as:
```
arxiv_digest_<date>_<keywords>.md
```

## Example Output
```markdown
### Lagrangian Particle Tracking at Large Reynolds Numbers
http://arxiv.org/abs/2404.04215v1
- Uses particle-tracking in turbulent flows
- Computes finite-time Lyapunov exponents for chaotic mixing
```
