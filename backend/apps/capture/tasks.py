from celery import shared_task
from .sniffer import start_capture
import logging

logger = logging.getLogger(__name__)

@shared_task
def capture_packets():
    """
    Tarea programada que captura paquetes de red.
    Celery Beat la va a ejecutar automáticamente cada 60 segundos.
    """
    logger.info("Ejecutando tarea de captura...")
    try:
        start_capture(packet_count=50)
        logger.info("Tarea de captura completada.")
    except Exception as e:
        logger.error(f"Error en tarea de captura: {e}")