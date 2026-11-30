import time

import gpib

con = gpib.dev(0, 3)
gpib.write(con, 'A1B23456')
time.sleep(1)
gpib.write(con, 'B123456')
