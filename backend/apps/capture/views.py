from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.conf import settings
from .tasks import capture_packets
import logging

logger = logging.getLogger(__name__)

class StartCaptureView(APIView):
    """
    POST /api/capture/start/
    Inicia una captura de paquetes en segundo plano.
    """
    def post(self, request):
        try:
            capture_packets.delay()  # .delay() = ejecutar en background con Celery
            return Response(
                {"message": "Captura iniciada en segundo plano."},
                status=status.HTTP_200_OK
            )
        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class PacketListView(APIView):
    """
    GET /api/capture/packets/
    Devuelve los últimos 100 paquetes capturados.
    """
    def get(self, request):
        try:
            db = settings.MONGO_DB
            packets = list(
                db["packets"]
                .find({}, {"_id": 0})        # excluir el _id de MongoDB
                .sort("timestamp", -1)        # más recientes primero
                .limit(100)
            )
            return Response(packets, status=status.HTTP_200_OK)
        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class PacketStatsView(APIView):
    """
    GET /api/capture/stats/
    Devuelve estadísticas básicas de los paquetes capturados.
    """
    def get(self, request):
        try:
            db = settings.MONGO_DB
            total     = db["packets"].count_documents({})
            tcp_count = db["packets"].count_documents({"protocol": "TCP"})
            udp_count = db["packets"].count_documents({"protocol": "UDP"})
            icmp_count= db["packets"].count_documents({"protocol": "ICMP"})

            return Response({
                "total":    total,
                "TCP":      tcp_count,
                "UDP":      udp_count,
                "ICMP":     icmp_count,
            }, status=status.HTTP_200_OK)
        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )