from ddgs import DDGS


def search_web(query):

    try:

        with DDGS() as ddgs:

            results = list(
                ddgs.text(
                    query,
                    max_results=5
                )
            )

            text = ""

            for item in results:

                text += (
                    item["title"]
                    + "\n"
                    + item["body"]
                    + "\n\n"
                )

            return text

    except Exception as e:

        return f"Web Error: {str(e)}"