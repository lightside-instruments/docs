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
