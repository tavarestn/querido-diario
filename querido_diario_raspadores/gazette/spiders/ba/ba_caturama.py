from datetime import date

from gazette.spiders.base.procede_portal import BaseProcedePortalSpider


class BaCaturamaSpider(BaseProcedePortalSpider):
    TERRITORY_ID = "2907558"
    name = "ba_caturama"
    allowed_domains = ["caturama.ba.gov.br", "procede.api.br", "procede.org"]
    base_url = "https://caturama.ba.gov.br"
    start_date = date(2025, 1, 2)
