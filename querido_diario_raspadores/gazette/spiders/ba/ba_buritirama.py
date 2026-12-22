from datetime import date

from gazette.spiders.base.procede_portal import BaseProcedePortalSpider


class BaBuritiramaSpider(BaseProcedePortalSpider):
    TERRITORY_ID = "2904753"
    name = "ba_buritirama"
    allowed_domains = ["buritirama.ba.gov.br", "procede.api.br", "procede.org"]
    base_url = "https://buritirama.ba.gov.br"
    start_date = date(2021, 1, 4)
