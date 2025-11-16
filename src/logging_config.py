import logging
import datetime
import os

def setup_logging():
    """
    Configuração do sistema de logging para a aplicação.
    
    :return: None
    :rtype: None

    """
    log_dir = "logs"
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
    
    log_file = f"{log_dir}/nutriapp_{datetime.date.today()}.log"
    
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler()
        ]
    )

def get_logger(name):
    """
    Obtém um logger configurado pelo nome fornecido.
    
    :param name: Nome do logger.
    :type name: str
    :return: Logger configurado.
    :rtype: logging.Logger

    """
    return logging.getLogger(name)