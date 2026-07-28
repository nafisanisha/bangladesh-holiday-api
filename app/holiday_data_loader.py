from qdrant_client.models import PointStruct
from app.holiday_parser import parse_holidays
from app.pdf_loader import extract_pdf_text
from app.embedding import create_embedding
from app.qdrant_service import client, COLLECTION_NAME
import re


def extract_month(date):

    months = [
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

    for month in months:

        if month in date:
            return month

    return None

def upload_holidays():

    text = extract_pdf_text()

    holidays = parse_holidays(text)

    points = []

    for idx, holiday in enumerate(holidays):

        month = extract_month(
            holiday["date"]
        )

        text_content = (
            f"{holiday['occasion']} "
            f"{holiday['date']} "
            f"{holiday['category']}"
        )

        vector = create_embedding(
            text_content
        )


        points.append(

            PointStruct(

                id=idx,

                vector=vector,

                payload={

                    "occasion":
                    holiday["occasion"],

                    "date":
                    holiday["date"],

                    "month":
                    month,

                    "category":
                    holiday["category"]

                }

            )

        )


    client.upsert(

        collection_name=COLLECTION_NAME,

        points=points

    )

    print(
        "Holiday upload completed"
    )

if __name__ == "__main__":

    upload_holidays()