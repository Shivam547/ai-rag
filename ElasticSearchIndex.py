from elasticsearch import Elasticsearch

class ElasticSearchIndex:
    def __init__(self, es_client, index_name, text_fields=None, keyword_fields=None):
        self.es = es_client
        self.index_name = index_name
        self.text_fields = text_fields or ["question", "section", "answer"]
        self.keyword_fields = keyword_fields or ["course"]

    def search(self, query, filter_dict=None, boost_dict=None, num_results=5):
        # Build multi_match fields with optional boosting (e.g., {"question": 3.0})
        boost_dict = boost_dict or {}
        fields = [
            f"{field}^{boost_dict[field]}" if field in boost_dict else field
            for field in self.text_fields
        ]

        # Build filter clauses for keyword fields (like course)
        filters = []
        if filter_dict:
            for field, value in filter_dict.items():
                filters.append({"term": {field: value}})

        es_query = {
            "bool": {
                "must": [
                    {
                        "multi_match": {
                            "query": query,
                            "fields": fields,
                            "type": "best_fields"
                        }
                    }
                ],
                "filter": filters
            }
        }

        response = self.es.search(
            index=self.index_name,
            query=es_query,
            size=num_results
        )

        # Return just the document dicts, matching what RAGBase expects
        return [hit["_source"] for hit in response["hits"]["hits"]]