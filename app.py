import arxiv
import os
import datetime as dt
from openai import OpenAI
from dotenv import load_dotenv

# Get the API keyyyyy from a secret env file
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# These are hand-made codes!!! not AI generated :> .

def get_arxiv_papers_by_date(date):
    end_date = date + dt.timedelta(days=1)

    start_str = date.strftime("%Y%m%d%H%M%S")
    end_str = end_date.strftime("%Y%m%d%H%M%S")
    
    # DATE is from date to date + 1
    date_query = f"submittedDate:[{start_str} TO {end_str}]"

    # category includes bio-physics and 
    category_query = f"cat:physics.bio-ph OR cat:physics.flu-dyn OR cat:physics.data-an"

    # both category ANDDD date need to be satisfied
    full_query = f"({category_query}) AND {date_query}"

    # now we use arxiv search to get papers
    client = arxiv.Client() 
    search = arxiv.Search(
        query=full_query,
        max_results=10, # maximum 10 papers, cuz LLM selection costs a lot
    )

    papers = client.results(search)
    return papers

def agent_select_and_summarize_papers(papers,keywords,batch = 5):
    papers = list(papers)
    n = len(papers)
    LLM_response_lst = []

    for i in range(0,n,batch):
        abstracts = []
        batch_lst = papers[i:i + batch]
        for p in batch_lst:
            abstracts.append({
                "title": p.title,
                "url": p.entry_id,
            })
        prompt = f"""
        You are an AI research assistant.
        You are given a list of arXiv papers with titles and urls.
        You have access to full papers via PDF URLs.

        Your task:
        1. Select only papers related to these keywords: {", ".join(keywords)}.
        2. For each selected paper, write a short summary (2–3 bullet points).
        3. Return results only as markdown with title, link, and summary. No commentary, no prose, no code fences.

        Papers:
        {abstracts}
        """
        LLM_response = client.chat.completions.create(
            model="gpt-5-mini",
            messages=[{"role":"user","content":prompt}],
            n = 1, # only one answer
            temperature=1,
        )
        # choices[0] is the first answer from LLM
        LLM_response_lst.append(LLM_response.choices[0].message.content) 

    final_summary = "\n\n".join(LLM_response_lst)    
    return final_summary 

def main():

    date_input = input("Input date with format (YYYY/MM/DD, 2024/04/05 for example): ")
    
    try:
        year, month, day = date_input.split('/')
        date = dt.date(int(year), int(month), int(day))
    except (ValueError, IndexError):
        print("Invalid date format! Please use YYYY/MM/DD")
        return

    # Get keywords input
    keywords_input = input("Input keywords (key1,key2 for example): ")
    keywords = [kw.strip() for kw in keywords_input.split(',')] # strip removes spaces

    papers = get_arxiv_papers_by_date(date)
    final_summary = agent_select_and_summarize_papers(papers,keywords)

    out = f"arxiv_digest_{date}_{keywords_input}.md"
    with open(out, "w", encoding="utf-8") as f:
        f.write(final_summary)
    print("done!")
# prevent app.py from running when imported
if __name__ == "__main__":
    main()

