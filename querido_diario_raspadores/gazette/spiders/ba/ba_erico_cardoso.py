from datetime import date

from gazette.spiders.base.procede_portal import BaseProcedePortalSpider


class BaEricoCardosoSpider(BaseProcedePortalSpider):
    TERRITORY_ID = "2900504"
    name = "ba_erico_cardoso"
    allowed_domains = ["ericocardoso.ba.gov.br", "procede.api.br", "procede.org"]
    base_url = "https://ericocardoso.ba.gov.br"
    start_date = date(2021, 1, 4)
