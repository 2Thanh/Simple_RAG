class QueryRouter:

    def __init__(self):

        self.simple_queries = [
            "hi",
            "hello",
            "hey",
            "thanks",
            "thank you",
            "how are you"
        ]

    def should_retrieve(self, query):

        query = query.lower().strip()

        if query in self.simple_queries:
            return False

        return True