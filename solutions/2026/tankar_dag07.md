Det finns tre olika sorters instruktioner i inputen:

1. **Absolut**: Det står exakt vilken koordinat en viss plats har. (A is at 10606,13707)
2. **Relativ**: Det står vilken koordinat en viss plats har relativt till *en* annan plats. (B is +17,-161 from A)
3. **Mitten**: Det står vilken kordinat en viss plats har relativt till *två* andra platser. (D is between E and B)

Märk att den absoluta instruktionen beror på 0 andra platser, den relativa beror på 1 annan plats och "mitten" beror på 2 andra platser.

En relativ instruktion kan vändas åt andra hållet genom att multiplicera dom relativa kordinaterna med -1.

När platsen man söker för en "mitten" instruktion är i mitten, kan man lösa ut kordinaten genom att man tar genomsnittet för x-delarna och y-delarna för de två andra koordinaterna ($\frac{x1 + x2}{2}, \frac{y1 + y2}{2}$). Om platsen man söker inte är i mitten får man istället lösa ut koordinaten genom följande ekvation $B = 2M - A$ där $B$ är punkten som söks, $M$ är mittenpunkten och $A$ är den den andra kända punkten.

