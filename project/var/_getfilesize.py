import os
from pathlib import Path

infilename = 'C://QPS//_WorkingAK//_PY//KMALL_Reader//0016_20250501_211858_Enotrio_025_MBES_11(EM2040).kmall'

print(os.stat(infilename).st_size)
print(Path(infilename).stat().st_size)