
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int calculate_distance(char *instructions) {
    char colors[] = "roygbv";
    int current = 0;
    int total = 0;

    for (int i = 0; instructions[i] != '\0'; i++) {
        char *position = strchr(colors, instructions[i]);
        int destination = position - colors;

        int distance = (destination - current) % 6;

        if (distance < 0) {
            distance += 6;
        }

        if (distance == 0) {
            distance = 6;
        }

        total += distance;
        current = destination;
    }

    return total;
}

int main(void) {
    FILE *file = fopen("day_2_input.md", "r"); // prefix 'new_' on day_2_input.md for the rearranged input

    if (file == NULL) {
        printf("Could not open file.\n");
        return 1;
    }

    char instructions[10000];

    size_t bytes_read = fread(instructions, 1, sizeof(instructions) - 1, file);
    instructions[bytes_read] = '\0';

    while (bytes_read > 0 && instructions[bytes_read - 1] <= ' ') {
        instructions[--bytes_read] = '\0';
    }

    printf("Input length: %zu\n", bytes_read);

    fclose(file);

    printf("%d\n", calculate_distance(instructions));

    return 0;
}
