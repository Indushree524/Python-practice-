#include <stdio.h>

int main() {
    int a[5], i, largest, second;

    for (i = 0; i < 5; i++)
        scanf("%d", &a[i]);

    largest = second = -2147483648;

    for (i = 0; i < 5; i++) {
        if (a[i] > largest) {
            second = largest;
            largest = a[i];
        }
        else if (a[i] > second && a[i] != largest) {
            second = a[i];
        }
    }

    if (second == -2147483648)
        printf("No second largest distinct number");
    else
        printf("Second Largest = %d", second);

    return 0;
}
