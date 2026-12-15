# Third-Party Notices & Attributions

This release binary (`firmware-uvk10pro-8.01.49x5.0.bin`) is built with the open-source Arm GNU Toolchain (`arm-none-eabi-gcc 13.3.Rel1`) and incorporates or references the following third-party open-source components. No proprietary compiler runtime libraries (`armlib`) are linked.

## Open-Source Components

| Component | Copyright / Author | License | Reference |
| :--- | :--- | :--- | :--- |
| PY32F071 LL Driver & CMSIS Startup | Copyright (c) 2023 Puya Semiconductor Co.; Copyright (c) 2016 STMicroelectronics | BSD-3-Clause | https://opensource.org/licenses/BSD-3-Clause |
| CherryUSB | Copyright (C) 2006 Bertrik Sikken; Copyright (c) 2016 Intel Corporation; Copyright 2020 The Apache Software Foundation; Copyright (c) 2022 sakumisu | Apache-2.0 | [`LICENSES/Apache-2.0.txt`](LICENSES/Apache-2.0.txt) |
| Arm CMSIS | Copyright (c) 2009–2020 Arm Limited | Apache-2.0 | [`LICENSES/Apache-2.0.txt`](LICENSES/Apache-2.0.txt) |
| UV-K5 / PY32 open-source community tables & references | Copyright 2023 Dual Tachyon; Copyright 2025 muzkr; and contributors | Apache-2.0 | [`LICENSES/Apache-2.0.txt`](LICENSES/Apache-2.0.txt) / https://github.com/DualTachyon/uv-k5-firmware |
| Newlib (`libc_nano`) | Copyright (c) 1994–2009 Red Hat, Inc.; Copyright (c) 1981–2000 The Regents of the University of California; Copyright (c) 2009–2015 ARM Ltd; and Newlib contributors | BSD-3-Clause / BSD permissive | https://sourceware.org/newlib/ |
| GCC Target Support Library (`libgcc`) | Copyright (C) Free Software Foundation, Inc. | GPL-3.0-or-later WITH GCC-exception-3.1 | https://www.gnu.org/licenses/gcc-exception-3.1.html |

## BSD 3-Clause Binary Redistribution Notice (Puya Semiconductor Co. & STMicroelectronics)

Copyright (c) 2023 Puya Semiconductor Co.
Copyright (c) 2016 STMicroelectronics.
All rights reserved.

Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.
2. Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.
3. Neither the name of the copyright holders nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDERS OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

## Newlib (`libc_nano`) Binary Redistribution Notices

The following copyright notices, conditions, and disclaimers from `COPYING.NEWLIB` (as shipped with Arm GNU Toolchain `13.3.Rel1`) apply to the statically linked `libc_nano` string and ARM machine routines:

```text
(1) Red Hat Incorporated

Copyright (c) 1994-2009  Red Hat, Inc. All rights reserved.

This copyrighted material is made available to anyone wishing to use,
modify, copy, or redistribute it subject to the terms and conditions
of the BSD License.   This program is distributed in the hope that
it will be useful, but WITHOUT ANY WARRANTY expressed or implied,
including the implied warranties of MERCHANTABILITY or FITNESS FOR
A PARTICULAR PURPOSE.  A copy of this license is available at
http://www.opensource.org/licenses. Any Red Hat trademarks that are
incorporated in the source code or documentation are not subject to
the BSD License and may only be used or replicated with the express
permission of Red Hat, Inc.

(2) University of California, Berkeley

Copyright (c) 1981-2000 The Regents of the University of California.
All rights reserved.

Redistribution and use in source and binary forms, with or without modification,
are permitted provided that the following conditions are met:

    * Redistributions of source code must retain the above copyright notice,
      this list of conditions and the following disclaimer.
    * Redistributions in binary form must reproduce the above copyright notice,
      this list of conditions and the following disclaimer in the documentation
      and/or other materials provided with the distribution.
    * Neither the name of the University nor the names of its contributors
      may be used to endorse or promote products derived from this software
      without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED
WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED.
IN NO EVENT SHALL THE COPYRIGHT OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT,
INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT
NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR
PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY,
WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE)
ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY
OF SUCH DAMAGE.

(35) - ARM Ltd (arm and thumb variant targets only)

 Copyright (c) 2009-2015 ARM Ltd
 All rights reserved.

 Redistribution and use in source and binary forms, with or without
 modification, are permitted provided that the following conditions
 are met:
 1. Redistributions of source code must retain the above copyright
    notice, this list of conditions and the following disclaimer.
 2. Redistributions in binary form must reproduce the above copyright
    notice, this list of conditions and the following disclaimer in the
    documentation and/or other materials provided with the distribution.
 3. The name of the company may not be used to endorse or promote
    products derived from this software without specific prior written
    permission.

 THIS SOFTWARE IS PROVIDED BY ARM LTD ``AS IS'' AND ANY EXPRESS OR IMPLIED
 WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF
 MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED.
 IN NO EVENT SHALL ARM LTD BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
 SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED
 TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR
 PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF
 LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING
 NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS
 SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
```

## Apache License 2.0 Notice

Components licensed under the Apache License, Version 2.0 (CherryUSB, Arm CMSIS, and UV-K5 community references) are provided subject to the full license text included in [`LICENSES/Apache-2.0.txt`](LICENSES/Apache-2.0.txt).

## GCC Runtime Library Exception 3.1 Notice

Integer helper routines from `libgcc` are linked under the GNU General Public License v3 with the GCC Runtime Library Exception, version 3.1 (https://www.gnu.org/licenses/gcc-exception-3.1.html), which grants permission to propagate the compiled target executable without extending GPL terms to independent code.

---

All manufacturer names, trademarks, and stock firmware components remain the property of their respective owners. No affiliation with or endorsement by Quansheng is implied.
