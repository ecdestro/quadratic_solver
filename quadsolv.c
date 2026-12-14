#include <errno.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>

static int parse_double(const char *str, double *out) {
    if (str == NULL || *str == '\0') {
        return 0;
    }
    char *end = NULL;
    errno = 0;
    double val = strtod(str, &end);
    if (errno != 0 || end == str || *end != '\0' || !isfinite(val)) {
        return 0;
    }
    *out = val;
    return 1;
}

int main(int argc, char *argv[]) {
    if (argc != 4) {
        fprintf(stderr, "Usage: %s <a> <b> <c>\n", argv[0]);
        return EXIT_FAILURE;
    }

    double a = 0.0;
    double b = 0.0;
    double c = 0.0;

    if (!parse_double(argv[1], &a) ||
        !parse_double(argv[2], &b) ||
        !parse_double(argv[3], &c)) {
        fprintf(stderr, "Error: a, b, and c must be finite numbers.\n");
        return EXIT_FAILURE;
    }

    if (a == 0.0) {
        fprintf(stderr, "Error: 'a' cannot be zero for a quadratic equation.\n");
        return EXIT_FAILURE;
    }

    double disc = (b * b) - (4.0 * a * c);

    if (disc > 0.0) {
        double sqrt_disc = sqrt(disc);
        double root1 = (-b + sqrt_disc) / (2.0 * a);
        double root2 = (-b - sqrt_disc) / (2.0 * a);
        printf("root 1: %.5f\n", root1);
        printf("root 2: %.5f\n", root2);
    } else if (disc == 0.0) {
        double root = -b / (2.0 * a);
        printf("Both roots: %.5f\n", root);
    } else {
        double real = -b / (2.0 * a);
        double imag = sqrt(fabs(disc)) / fabs(2.0 * a);
        printf("iroot1: %.5f + %.5fi\n", real, imag);
        printf("iroot2: %.5f - %.5fi\n", real, imag);
    }

    return EXIT_SUCCESS;
}