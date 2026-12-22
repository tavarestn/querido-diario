from datetime import date

from gazette.spiders.base.procede_portal import BaseProcedePortalSpider


class BaBotuporaSpider(BaseProcedePortalSpider):
    TERRITORY_ID = "2904209"
    name = "ba_botupora"
    allowed_domains = ["botupora.ba.gov.br", "procede.api.br", "procede.org"]
    base_url = "https://botupora.ba.gov.br"
    start_date = date(2021, 1, 4)
