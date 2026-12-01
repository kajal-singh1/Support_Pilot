
def analyze_ticket(ticket):

    text = (
        ticket["title"] + " " +
        ticket["description"]
    ).lower()

    keywords = []

    possible_keywords = [
        "vpn",
        "network",
        "firewall",
        "authentication",
        "timeout",
        "timed out",
        "connection",
        "dns",
        "password"
]

    for keyword in possible_keywords:
        if keyword in text:
            keywords.append(keyword)

    return {
        "ticket_id": ticket["id"],
        "category": ticket.get("category"),
        "priority": ticket.get("priority"),
        "keywords": keywords,
        "query": text
    }
if __name__ == "__main__":

    ticket = {
        "id": "T-2023-4521",
        "title": "VPN Connection Failing on Corporate Network",
        "description": """
        Unable to connect to VPN since this morning.
        Error message: Connection timed out.
        """,
        "category": "Network Connectivity",
        "priority": "High"
    }

    analysis = analyze_ticket(ticket)

    print(analysis)