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
    "December"
]

def detect_month(query):

    for month in MONTHS:

        if month.lower() in query.lower():

            return month

    return None

def exact_match(query, results):

    query = query.lower().strip()

    matches = []


    for item in results:

        occasion = item.payload.get(
            "occasion",
            ""
        ).lower()


        if query in occasion:

            matches.append(item)

    return matches