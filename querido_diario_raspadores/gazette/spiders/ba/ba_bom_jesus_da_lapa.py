from datetime import date

from gazette.spiders.base.procede_portal import BaseProcedePortalSpider


class BaBomJesusDaLapaSpider(BaseProcedePortalSpider):
    TERRITORY_ID = "2903904"
    name = "ba_bom_jesus_da_lapa"
    allowed_domains = ["bomjesusdalapa.ba.gov.br", "procede.api.br", "procede.org"]
    base_url = "https://bomjesusdalapa.ba.gov.br"
    start_date = date(2018, 1, 30)
