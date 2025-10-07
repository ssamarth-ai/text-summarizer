import os 
from box.exceptions import BoxValueError
import yaml 
from textSummarizer.logging import logger 
from ensure import ensure_annotations
from box import ConfigBox
from pathlib import Path
from typing import Any
from typing import Union, List
from box.exceptions import BoxValueError
import logging 

logger = logging.getLogger(__name__)


@ensure_annotations
def read_yaml(path_to_yaml: Path) -> ConfigBox:
    """Reads a yaml file and returns a ConfigBox object.

    Args:
        path_to_yaml (Path): path like input

    Raises:
        FileNotFoundError: if yaml file is not found
        ValueError: if yaml content is empty or invalid

    Returns:
        ConfigBox: ConfigBox type object
    """
    try:
        if not path_to_yaml.exists():
            raise FileNotFoundError(f"YAML file not found: {path_to_yaml}")

        with open(path_to_yaml, "r", encoding="utf-8") as yaml_file:
            content = yaml.safe_load(yaml_file)
            logger.info(f"yaml file: {path_to_yaml} loaded successfully")



        return ConfigBox(content)

    except BoxValueError as e:
        raise e
    except Exception as e:
        logger.error(f"Error occurred while reading yaml file: {e}")
        raise e

    

#@ensure_annotations
def create_directories(path_to_directories, verbose=True):
    """
    Creates list of directories
    
    Args:
        path_to_directories: Can be a single path (str/Path) or list of paths
        verbose (bool, optional): Defaults to True.
    """
    # Handle single path input
    if not isinstance(path_to_directories, (list, tuple)):
        path_to_directories = [path_to_directories]
    
    for path in path_to_directories:
        # Convert to Path object if it's a string
        if isinstance(path, str):
            path = Path(path)
        
        # Create directory
        path.mkdir(parents=True, exist_ok=True)
        
        if verbose:
            logger.info(f"Created directory at: {path}")


@ensure_annotations
def get_size(path: Path) -> str:
    """get size in KB

    Args:
        path (Path): path of the file

    Returns:
        str: size in KB
    """
    size_in_kb = round(os.path.getsize(path)/1024)
    return f"~ {size_in_kb} KB"            