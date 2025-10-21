from azure.ai.documentintelligence import DocumentIntelligenceClient
from azure.ai.documentintelligence.models import AnalyzeDocumentRequest
from azure.core.credentials import AzureKeyCredential

from utils.config import Config


def analyze_credit_card(card_url):
    try:
        credential = AzureKeyCredential(Config.SUBSCRIPTION_KEY)
        document_client = DocumentIntelligenceClient(
            endpoint=Config.ENDPOINT,
            credential=credential
        )

        card_info = document_client.begin_analyze_document_from_url("prebuilt-creditCard", AnalyzeDocumentRequest(url_source=card_url))
        result = card_info.result()

        for document in result.documents:
            fields = document.get('fields', {})
            
            return {
                "card_name": fields.get("CardHolderName", {}).get('content'),
                "card_number": fields.get("CardNumber", {}).get('content'),
                "bank_name": fields.get("IssuingBank", {}).get('content'),
                "expiry_date": fields.get("ExpirationDate", {}).get('content')
            }
       

    except Exception as ex:
        print(f"Erro ao analisar o documento: {ex}")
        return None
