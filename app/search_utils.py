MONTHS = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
]


class SearchUtils:
    def detect_month(self, query):
        for month in MONTHS:
            if month.lower() in query.lower():
                return month
        return None

    def exact_match(self, query, results):
        query_lower = query.lower().strip()
        matches = []

        for item in results:
            occasion = item.payload.get("occasion", "").lower()
            if query_lower in occasion:
                matches.append(item)

        return matches


search_utils = SearchUtils()
