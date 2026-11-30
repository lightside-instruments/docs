# The gpib4pi - GPIB for Raspberry Pi hat
![Title](title.png)

# Introduction
We wanted to manage instruments with GPIB interface from a Raspberry Pi. We also wanted a board that had an opensource KiCAD project that we can modify and produce ourselves when needed.
We decided to base the design on the pinout already supported in the gpib_bitbang.ko driver part of the linux-gpib project and the schematics of a board that supports that pinout - http://elektronomikon.org (if you have one of these boards you can use them too)

However since they did not provide KiCAD design files and BOM for the production of PCB we designed one in KiCAD and published it OSHWA UID: NO000003 (https://github.com/lightside-instruments/gpib4pi) . Feel free to either produce it yourself or buy it on Amazon https://www.amazon.com/dp/B0BY32HH4G or from our webstore - https://lightside-instruments.com/product/gpib4pi
5 improvements to the original elektromikron design:

* Mounting holes for Raspberry Pi Zero form factor control boards
* Pull-up and pull-down SMD resistors matching the IEEE standard values instead of slightly deviating throug-hole arrays present on the elektromikron board
* Complete board design and BOM not only schematic published as certified OSHWA UID: NO000003 project
* The boards purchased after 2024-07-01 have 2x M3.5 stainless steel thumb screws for fastening the board to GPIB ports added to the package. We had to drill the #40-4 original threaded hole part of the Centronix standard to match the GPIB 3.5 mm non-threaded mounting holes.
* There is a stackable 2x20 connector added to the board package that allows connecting the gpib4pi on top of a Raspberry Pi (in addition to Pi Zero that do not need extra offset)

# Installation

These steps build Linux-GPIB `4.3.7-lsi1` on 64-bit Raspberry Pi OS Trixie. The packages and the external GPIB modules were built on a Raspberry Pi 5 running `6.18.60+rpt-rpi-2712`. For Raspberry Pi OS releases older than Bookworm, see the [4.3.5-lsi4 branch](https://github.com/lightside-instruments/gpib-debian/tree/debian/4.3.5-lsi4).

```sh
sudo apt-get update
sudo apt-get upgrade
```

If the upgrade installed a new kernel, reboot before installing its headers and building the modules.

```sh
sudo apt-get install git dpkg-dev debhelper dh-python autotools-dev automake \
    bison flex bzip2 doxygen docbook-utils docbook-to-man perl \
    python3-all-dev python3-setuptools
git clone -b debian/4.3.7-lsi1 https://github.com/lightside-instruments/gpib-debian.git gpib
cd gpib
dpkg-buildpackage -b -us -uc
cd ..
sudo apt install ./libgpib0_4.3.7-lsi1_arm64.deb \
    ./libgpib-bin_4.3.7-lsi1_arm64.deb ./libgpib-dev_4.3.7-lsi1_arm64.deb \
    ./python3-gpib_4.3.7-lsi1_arm64.deb
```

Use your local release checkout for the build if the branch has yet to be published. On other architectures, replace `arm64` with the output of `dpkg --print-architecture`.

Check whether the running kernel already supplies the GPIO driver.

```sh
sudo modinfo gpib_bitbang
```

If the module is missing, as on Raspberry Pi OS kernel `6.18.60+rpt-rpi-2712`, build the external modules against the running kernel's headers.

```sh
sudo apt install module-assistant "linux-headers-$(uname -r)" \
    ./gpib-modules-source_4.3.7-lsi1_all.deb
sudo module-assistant auto-install gpib-modules-source
```

Edit `/etc/gpib.conf` using the included [example configuration](gpib.conf). Set `board_type = "gpib_bitbang"` and adjust the instrument addresses to match your setup. The examples use address 1 for the oscilloscope, 2 for the power supply, and 3 for the relay actuator.

This is the corresponding test setup:
![Test Setup](test-setup.png)

Load the driver and configure the board.

```sh
sudo modprobe gpib_bitbang
sudo gpib_config
```

For a gpib4pi 1.1 board, use `sudo modprobe gpib_bitbang pin_map=gpib4pi-1.1` in place of the first command. The 4.3.7 driver uses GPIO descriptors. Remove any `gpio_offset` option from older module-loading commands or `modprobe.d` files.

You can use `ibtest` or `ibterm` to check communication with an attached instrument.

# Writing
[gpibtest.py](gpibtest.py):

```python
import time

import gpib

con = gpib.dev(0, 3)
gpib.write(con, 'A1B23456')
time.sleep(1)
gpib.write(con, 'B123456')
```

Running:

```
python3 gpibtest.py
```

This connects A1 to C1 on the HP 59306A relay actuator for one second, then switches all six channels back to B.
Same in C.

[gpibtest.c](gpibtest.c):

```C
#include <unistd.h>
#include <gpib/ib.h>

int main(void)
{
    int dev = ibdev(0, 3, 0, T3s, 0, 0);

    ibwrt(dev, "A1B23456", 8);
    sleep(1);
    ibwrt(dev, "B123456", 7);
    return 0;
}
```

Running:

```
gcc gpibtest.c -lgpib -o gpibtest
./gpibtest
```

Here is the script used to produce the video enabling A<->C switch connections for 1, 2 and 3 in a loop.
[gpibtest-loop.py](gpibtest-loop.py):

```python
import gpib
import time

con=gpib.dev(0,3)

gpib.write(con,'B123456')
i=0
while(i<10):
        gpib.write(con,'A1B3')
        time.sleep(0.1)
        gpib.write(con,'A2B1')
        time.sleep(0.1)
        gpib.write(con,'A3B2')
        time.sleep(0.1)
        i=i+1
```

# Diode characterization example
For a more complex example we convert  the Diode characterization example from the [Keysight E364xA Dual Output DC Power Supplies User’s and Service Guide](https://www.keysight.com/zz/en/assets/9018-01166/user-manuals/9018-01166.pdf)  to Python -
[diode.py](diode.py):

```python
import gpib
import time

def cmd(con, cmd):
        result = ""
        gpib.write(con,cmd)

        c = gpib.read(con,2048)
        result=c.decode("utf-8")

        return result


con=gpib.dev(0,2)


reply=cmd(con,'*IDN?\n')
print("Instrument identification string:")
print("    " + reply)

gpib.write(con,'*RST\n')        # Set power-on condition
gpib.write(con,'Current 0.5\n') # Set current limit to 0.5A
gpib.write(con,'Output on\n')   # Turn output on

print("Voltage Current\n\n")

# Step from 0.6 to 0.8 volt in 0.02 step
voltage = 0.6
while(voltage<0.8001):
    voltage = voltage + 0.02
    # Set output voltage
    gpib.write(con,'Volt %f\n'%(voltage))
    time.sleep(0.5)
    # Measure output current
    reply = cmd(con,"Measure:Current?\n")
    current=float(reply)
    print("%.3f %6.4f\n"%(voltage, current))

gpib.write(con,'Output off\n') # Turn output off
```
Running the program:

```
pi@raspberrypi:~ $ sudo python3 diode.py
Instrument identification string:
    Agilent Technologies,E3647A,0,1.7-5.0-1.0

Voltage Current

0.620 -0.0000

0.640 -0.0000

0.660 0.0000

0.680 0.0001

0.700 0.0003

0.720 0.0008

0.740 0.0016

0.760 0.0035

0.780 0.0074

0.800 0.0154

0.820 0.0301

pi@raspberrypi:~ $
```

# Oscilloscope Waveform Capture (DL1540L)
[oscilloscope.py](oscilloscope.py):

```python
import sys
import gpib
import time
import os

def cmd(con, cmd):
        result = ""
        gpib.write(con,cmd)

        c = gpib.read(con,2048)
        result=c.decode("utf-8")

        return result

def setup_channel(channel):
        reply=cmd(con, ':CHANnel'+str(channel)+'?\n')
        print (reply)
        gpib.write(con,':CHAN'+str(channel)+':MODE ON\n')
#       gpib.write(con,':CHAN'+str(channel)+':POS 0\n')
        gpib.write(con, 'CHAN'+str(channel)+':VDIV:VALue 50V\n')


def read_waveform(trace) :
        gpib.write(con, 'WAVeform:TRACE '+ str(trace) + '\n')

        gpib.write(con, 'WAVeform:FORMAT ASCII\n')

        gpib.write(con, 'WAVeform:START ' + str(0) + '\n')
        gpib.write(con, 'WAVeform:END '+ str(110-1) + '\n')

        reply=cmd(con, "WAVeform:BITS?\n")
        print(reply)

        reply=cmd(con, "WAVeform:TYPE?\n")
        print(reply)

        reply=cmd(con, 'WAVeform?\n')
        print(reply)
        reply=cmd(con, "WAVeform:SEND?\n")
        print(reply)

con=gpib.dev(0,1)

#gpib.write(con, '*RST\n')
reply=cmd(con, '*IDN?\n')
print (reply)
reply=cmd(con, ':CHANnel'+str(1)+'?\n')
print (reply)


gpib.write(con,':TIM:TDIV 100ns\n')

setup_channel(1)
setup_channel(2)
setup_channel(3)
setup_channel(4)

gpib.write(con, 'START\n')

time.sleep(2)

gpib.write(con,':STOP\n')

read_waveform(1)
read_waveform(2)
read_waveform(3)
read_waveform(4)
```

# Other features tested
Event notification using SRQ events were also tested and work. There was a known problem in earlier versions which are solved in 4.3.6-lsi7 version of the linux-gpib packages.

# Network access
Check the [Wireless LAN/GPIB gateway with open-source hardware article](https://www.hackster.io/lightside-instruments/wireless-lan-gpib-gateway-with-open-source-hardware-6e0af8) if you want to start vxi11 server with this setup and run your testcases on any machine with network connectivity to the board.

# History
We have made available a git repository (https://github.com/lightside-instruments/docs/tree/gpib4pi-guide) where we maintain a markdown version of this document.
