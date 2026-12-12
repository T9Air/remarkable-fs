A FUSE filesystem driver for reMarkable
=======================================


``remarkable-fs`` lets you access a reMarkable tablet as a folder on your
computer. You can copy PDF and EPUB files to the device, create folders, and
move or delete files and folders. Existing document contents cannot be edited.
Handwritten notes and PDF annotations are not exposed.


This project was last tested against reMarkable firmware in 2019. Current
firmware compatibility has not been verified. Back up your documents before
using it.


Installation
------------

``remarkable-fs`` supports Linux and requires Python 3.11 or newer. Install
the FUSE 2 library using your distribution's package manager. On Debian or
Ubuntu:


.. code-block:: console

   sudo apt install libfuse2


Create a virtual environment and install the project:


.. code-block:: console

   python3 -m venv .venv
   . .venv/bin/activate
   python -m pip install .


Running
-------

Connect the reMarkable to your Linux computer over USB. Create an empty mount
directory, then run:


.. code-block:: console

   mkdir -p ~/remarkable
   remarkable-fs ~/remarkable


The program prompts for the device's root password if SSH key authentication
does not succeed. Find this password in the tablet's **Settings > About**
screen. You may also provide a device address as a second argument:


.. code-block:: console

   remarkable-fs ~/remarkable 10.11.99.1


When mounted, the program stops the tablet's document service. Stop
``remarkable-fs`` with Ctrl-C before using the tablet again. PDF and EPUB
files copied into the mount are uploaded; DjVu and PostScript uploads require
``ddjvu`` and ``ps2pdf`` respectively.


The SSH client automatically accepts unknown host keys. Verify that the
reMarkable is connected directly and securely before the first connection.


Copyright
---------

The software is licensed under the MIT licence, except
``remarkable_fs/rM2svg.py``, which is licensed under the GNU Lesser General
Public License version 3 and is derived from https://github.com/phil777/maxio.
