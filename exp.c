#define _GNU_SOURCE
#include <stdio.h>
#include <unistd.h>
#include <fcntl.h>
#include <termios.h>
#include <string.h>
#include <stdint.h>
#include <errno.h>
#include <time.h> 
#include <stdlib.h>


int main(){
    struct timespec boot_st;
    struct timespec boot_end;
    struct timespec run_st;
    struct timespec run_end;
    //clock_gettime(CLOCK_MONOTONIC, &boot_st);
    int USB = open("/dev/ttyUSB1", O_RDWR | O_NOCTTY);
    
    if (USB < 0) {
        printf("Error %i from open: %s\n", errno, strerror(errno));
        return 1;
    }
    struct termios tty;

    if(tcgetattr(USB, &tty) != 0){
        printf("Error %i from tcgetattr: %s\n", errno, strerror(errno));
        return 1;
    }

    tty.c_cflag &= ~PARENB;
    tty.c_cflag &= ~CSTOPB;
    tty.c_cflag &= ~CSIZE;
    tty.c_cflag |= CS8;
    tty.c_cflag |= CREAD | CLOCAL;
    tty.c_cflag &= ~CRTSCTS;

    // local mode

    tty.c_lflag &= ~ICANON;
    tty.c_lflag &= ~ECHO;
    tty.c_lflag &= ~ECHOE;
    tty.c_lflag &= ~ECHONL;
    tty.c_lflag &= ~ISIG;

    // input mode
    tty.c_iflag &= ~(IXON | IXOFF | IXANY);
    tty.c_iflag &= ~(IGNBRK|BRKINT|PARMRK|ISTRIP|INLCR|IGNCR|ICRNL);
    // output mode
    tty.c_oflag &= ~OPOST;
    tty.c_oflag &= ~ONLCR;
    tty.c_cc[VMIN] = 2;
    tty.c_cc[VTIME] = 0;

    cfsetispeed(&tty, B9600);
    cfsetospeed(&tty, B9600);

    if (tcsetattr(USB, TCSANOW, &tty) != 0) {
        printf("Error %i from tcsetattr: %s\n", errno, strerror(errno));
    }


    tcflush(USB, TCIOFLUSH);

    uint16_t length = 16;
    /* 
    uint16_t memory[] = {0x6001, 0x7120, 0x2401
    ,0x9001, 0x7121, 0x2401, 0x9004, 
    0x7200, 0x7301,0xfb00, 0xf01c, 0xf01d};
    */

    uint16_t memory[] = {0x6001, 0x7120, 0x2401
    ,0x9001, 0x7121, 0x2401, 0x9004, 
    0x7200, 0x7301,0xfb00, 0xf01c, 0x6100, 0x8120, 0x8121, 0x9000, 0xf01d};

    write(USB, &length,sizeof(length));
    write(USB, memory, sizeof(memory));
    //sleep(1);
    long int run_time_acc = 0;
    //clock_gettime(CLOCK_MONOTONIC, &boot_end);
    for (int i = 0; i < 100; i++){
        //printf("enter data1: ");
        //fflush(stdout);
        uint16_t data1;
        data1 = (uint16_t) (rand()%(32768));
        //scanf("%hu",&data1);
        //printf("enter data2: ");
        //fflush(stdout);
        uint16_t data2;
        data2 = (uint16_t) (rand()%(32768));
        printf("data1: %hu\n", data1);
        printf("data1: %hu\n", data2);
        //scanf("%hu",&data2);
        //fflush(stdout);
        clock_gettime(CLOCK_MONOTONIC, &run_st);
        uint16_t length2 = 2;
        write(USB, &length2,2);
        write(USB, &data1,2);
        write(USB, &data2,2);
        uint16_t data3;
        read(USB, &data3,sizeof(data3));
        clock_gettime(CLOCK_MONOTONIC, &run_end);
        printf("data1: %hu\n", data1);
        printf("data1: %hu\n", data2);
        printf("caculated data: %hu \n", data3);
        printf("run_time: %ld.%09ld\n", run_end.tv_sec - run_st.tv_sec,run_end.tv_nsec- run_st.tv_nsec);
        run_time_acc += run_end.tv_nsec- run_st.tv_nsec;
        fflush(stdout); 
        sleep(1);
    }
    printf("average: %f\n", run_time_acc/100.0);
    
}



