from datetime import date

from gazette.spiders.base.procede_portal import BaseProcedePortalSpider


class BaIgaporaSpider(BaseProcedePortalSpider):
    TERRITORY_ID = "2913408"
    name = "ba_igapora"
    allowed_domains = ["igapora.ba.gov.br", "procede.api.br", "procede.org"]
    base_url = "https://igapora.ba.gov.br"
    start_date = date(2017, 1, 3)
