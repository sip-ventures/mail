from collections import defaultdict

from reports.models import CampaignReport, ContactClick, LinkStats


def build_reports(campaigns: list[dict], clicks: list[dict], contacts: dict[str, str]) -> list[CampaignReport]:
    """Aggregate clicked send_events into per-link and per-contact tables for each campaign."""
    by_campaign: dict[str, list[dict]] = defaultdict(list)
    for event in clicks:
        by_campaign[event["campaign_id"]].append(event)
    reports = []
    for campaign in campaigns:
        events = by_campaign.get(campaign["id"], [])
        if not events:
            continue
        per_link: dict[tuple[str, str], list[str]] = defaultdict(list)
        for e in events:
            per_link[(e["meta"].get("url", ""), e["meta"].get("link_label", ""))].append(e["contact_id"])
        links = [LinkStats(url=u, label=l, unique_clickers=len(set(ids)), total_clicks=len(ids)) for (u, l), ids in per_link.items()]
        clickers = [
            ContactClick(contact=contacts.get(cid, "Unknown contact"), url=u, label=l, clicks=ids.count(cid))
            for (u, l), ids in per_link.items() for cid in sorted(set(ids))
        ]
        reports.append(CampaignReport(id=campaign["id"], name=campaign["name"], links=sorted(links, key=lambda x: -x.total_clicks), clickers=clickers))
    return reports
