from langchain_core.tools import tool

@tool
def analyze_review(review: str) -> str:
    """
    Analyze a customer clothing review for:
    1. Product Quality
    2. Fit & Comfort
    """

    review_lower = review.lower()

    # Product Quality keywords
    quality_positive = [
        "good quality",
        "excellent quality",
        "great quality",
        "high quality",
        "soft",
        "durable",
        "beautiful fabric",
        "fabric is beautiful",
        "excellent fabric",
        "fabric is excellent",
        "great fabric",
        "good material",
        "excellent material",
        "material is beautiful",
        "material is excellent",
    ]
    quality_negative = [
        "poor quality",
        "bad quality",
        "low quality",
        "cheap",
        "poor material",
        "bad material",
        "torn",
        "damaged",
        "rough",
    ]

    # Fit & Comfort keywords
    fit_positive = [
        "perfect fit",
        "fit is perfect",
        "fits perfectly",
        "comfortable",
        "very comfortable",
        "fits well",
        "good fit",
        "fit is good",
        "great fit",
        "fit is great",
        "true to size",
    ]
    fit_negative = [
        "too tight",
        "too loose",
        "tight",
        "loose",
        "uncomfortable",
        "doesn't fit",
        "does not fit",
        "poor fit",
        "oversized",
        "undersized",
    ]
    # Determine Product Quality sentiment
    if any(keyword in review_lower for keyword in quality_negative):
        quality_sentiment = "Negative"
    elif any(keyword in review_lower for keyword in quality_positive):
        quality_sentiment = "Positive"
    else:
        quality_sentiment = "Not Mentioned"

    # Determine Fit & Comfort sentiment
    if any(keyword in review_lower for keyword in fit_negative):
        fit_sentiment = "Negative"
    elif any(keyword in review_lower for keyword in fit_positive):
        fit_sentiment = "Positive"
    else:
        fit_sentiment = "Not Mentioned"

    return (
        f"Product Quality: {quality_sentiment}\n"
        f"Fit & Comfort: {fit_sentiment}"
    )
@tool
def get_product_info(product_name: str) -> str:
    """
    Provide basic product information based on the product name.
    """

    return (
        f"Product information requested for: {product_name}\n"
        "Use the customer review and available product data "
        "to provide relevant insights."
    )

