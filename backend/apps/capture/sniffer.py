from scapy.all import sniff, IP, TCP, UDP, ICMP
from django.conf import settings
from .models import PacketDocument
import logging

logger = logging.getLogger(__name__)

def process_packet(packet):
    """
    Esta función se ejecuta por cada paquete que pasa por la red.
    Extrae la información importante y la guarda en MongoDB.
    """

    # Solo nos interesan paquetes que tengan capa IP
    if not packet.haslayer(IP):
        return

    ip = packet[IP]
    src_ip   = ip.src
    dst_ip   = ip.dst
    size     = len(packet)
    protocol = None
    src_port = None
    dst_port = None
    flags    = None

    # Detectar el protocolo y extraer puertos
    if packet.haslayer(TCP):
        protocol = "TCP"
        src_port = packet[TCP].sport
        dst_port = packet[TCP].dport
        # Flags TCP: SYN, ACK, FIN, RST, etc.
        flags    = str(packet[TCP].flags)

    elif packet.haslayer(UDP):
        protocol = "UDP"
        src_port = packet[UDP].sport
        dst_port = packet[UDP].dport

    elif packet.haslayer(ICMP):
        protocol = "ICMP"

    else:
        protocol = "OTHER"

    # Crear el documento y guardarlo en MongoDB
    try:
        doc = PacketDocument(
            src_ip   = src_ip,
            dst_ip   = dst_ip,
            protocol = protocol,
            size     = size,
            src_port = src_port,
            dst_port = dst_port,
            flags    = flags,
        )
        settings.MONGO_DB["packets"].insert_one(doc.to_dict())

    except Exception as e:
        logger.error(f"Error guardando paquete: {e}")


def start_capture(packet_count=100, iface=None):
    """
    Inicia la captura de paquetes.
    - packet_count: cuántos paquetes capturar antes de parar
    - iface: interfaz de red (None = todas)
    """
    logger.info(f"Iniciando captura de {packet_count} paquetes...")

    sniff(
        prn=process_packet,   # función que se llama por cada paquete
        count=packet_count,   # cuántos capturar
        iface=iface,          # interfaz (None = todas)
        store=False,          # no guardar en memoria, solo procesar
    )

    logger.info("Captura finalizada.")