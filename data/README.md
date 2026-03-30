# Data Directory

Datasets are located at: `S:\Modelling\Datasets`

This directory cannot use symlinks (NAS limitation).
Reference the datasets path directly in your scripts:

```python
from pathlib import Path
DATA_DIR = Path(r"S:\Modelling\Datasets")
```
