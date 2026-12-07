# -*- coding: utf-8 -*-

# %% Importe GEE modules

import ee
import geemap

# %% Initialize by pass Google Cloud Project ID

## Authenticate once (open browser window to log in and ask for token)
# ee.Authenticate()

## Initialize
ee.Initialize(project='vietnamtree2030')
print(ee.String('Connected to GEE for vietnamtree2030 study.').getInfo())

# %% Minimal test analysis

