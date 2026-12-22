from datetime import date

from gazette.spiders.base.procede_portal import BaseProcedePortalSpider


class BaPalmasDeMonteAltoSpider(BaseProcedePortalSpider):
    TERRITORY_ID = "2923407"
    name = "ba_palmas_de_monte_alto"
    allowed_domains = ["palmasdemontealto.ba.gov.br", "procede.api.br", "procede.org"]
    base_url = "https://palmasdemontealto.ba.gov.br"
    start_date = date(2017, 1, 3)
