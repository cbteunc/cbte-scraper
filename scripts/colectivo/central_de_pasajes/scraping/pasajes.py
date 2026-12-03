import logging 
import logging.config 

logging.config.fileConfig('logging_config/logging.conf') 
logger = logging.getLogger('root')

def obtener_precios_pasajes(data):
    viajes = []
    for trip in data:
        item = trip.get('item')

        viaje = {
            'Origen': item.get('departureBusStop', {}).get('name', ''),
            'Destino': item.get('arrivalBusStop', {}).get('name', ''),
            'Empresa': item.get('provider', {}).get('name', ''),
            'Precio': item.get('offers', {}).get('price', '')
        }

        viajes.append(viaje)
        
    return viajes
