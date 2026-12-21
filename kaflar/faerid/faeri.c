/* SPDX-License-Identifier: MIT
 * Filter six-column UTF-8 evidence tables without changing the source.
 * Exit codes: 0 matches, 1 no matches, 2 input, output or usage error.
 */
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { ID, HEIMILD, FOTUR, SKURDUR, ATHUGASEMD, SLOD, COLUMNS };
static const char header[] = "id\theimild\tfotur\tskurdur\tathugasemd\tslod";
static const char *const feet[] = {
    "einn", "badir", "ovist", "osynilegur", "onefndur", NULL
};
static const char *const cuts[] = {
    "ja", "ovist", "osynilegur", "onefndur", NULL
};

/* Reject control bytes, overlong UTF-8, surrogates and values above U+10FFFF. */
static bool valid_text(const char *s)
{
    const unsigned char *p = (const unsigned char *)s;
    if (!*p) return false;
    while (*p) {
        unsigned char lead = *p++;
        if (lead < 0x80) {
            if (lead < 0x20 || lead == 0x7f) return false;
            continue;
        }
        if (lead < 0xc2 || lead > 0xf4) return false;
        if ((lead == 0xe0 && *p < 0xa0) || (lead == 0xed && *p >= 0xa0) ||
            (lead == 0xf0 && *p < 0x90) || (lead == 0xf4 && *p >= 0x90))
            return false;
        int tail = lead < 0xe0 ? 1 : lead < 0xf0 ? 2 : 3;
        while (tail-- > 0)
            if ((*p++ & 0xc0) != 0x80) return false;
    }
    return true;
}

static bool member(const char *s, const char *const *choices)
{
    for (; *choices; ++choices)
        if (strcmp(s, *choices) == 0) return true;
    return false;
}

static bool valid_value(int column, const char *s)
{
    if (column == FOTUR) return member(s, feet);
    if (column == SKURDUR) return member(s, cuts);
    return valid_text(s);
}

/* Accept LF and CRLF, including a final record without a newline. */
static int read_line(FILE *f, char *line, size_t capacity)
{
    size_t n = 0;
    int ch;
    while ((ch = fgetc(f)) != EOF && ch != '\n') {
        if (ch == 0 || n >= capacity - 1) return -1;
        line[n++] = (char)ch;
    }
    if (ferror(f)) return -1;
    if (ch == EOF && !n) return 0;
    if (ch == '\n' && n && line[n-1] == '\r') --n;
    line[n] = '\0';
    return 1;
}

static bool split_row(char *line, char **fields)
{
    for (int i = 0; i < COLUMNS; ++i) {
        char *tab = strchr(line, '\t');
        if ((tab != NULL) != (i < COLUMNS - 1)) return false;
        if (tab) *tab = '\0';
        if (!valid_value(i, line)) return false;
        fields[i] = line;
        if (tab) line = tab + 1;
    }
    return true;
}

static int scan(FILE *f, int argc, char **argv, const int *columns)
{
    char line[16386]; /* At most 16 KiB of data, a possible CR and a NUL. */
    size_t row = 0;
    bool found = false;
    for (;;) {
        int status = read_line(f, line, sizeof line);
        if (!status) break;
        ++row;
        char *fields[COLUMNS];
        if (status < 0 || strlen(line) > 16384 ||
            (row == 1 ? strcmp(line, header) != 0 : !split_row(line, fields))) {
            fprintf(stderr, "Villa við lestur í línu %zu. Athugaðu TSV-sniðið.\n", row);
            return 2;
        }
        if (row == 1) {
            puts(header);
            continue;
        }
        bool match = true;
        for (int i = 2; i < argc; ++i) {
            const char *value = strchr(argv[i], '=') + 1;
            if (strcmp(fields[columns[i]], value) != 0) {
                match = false;
                break;
            }
        }
        if (match) {
            for (int i = 0; i < COLUMNS; ++i)
                printf("%s%c", fields[i], i + 1 == COLUMNS ? '\n' : '\t');
            found = true;
        }
    }
    if (row < 2) {
        fputs("Það vantar gögn í töfluna.\n", stderr);
        return 2;
    }
    return found ? 0 : 1;
}

int main(int argc, char **argv)
{
    if (argc < 2) {
        fputs("Notkun: faeri vitni.tsv [fotur=...] [skurdur=...] [id=...]\n", stderr);
        return 2;
    }
    int *columns = calloc((size_t)argc, sizeof *columns);
    if (!columns) {
        fputs("Minni skortir.\n", stderr);
        return 2;
    }
    for (int i = 2; i < argc; ++i) {
        const char *arg = argv[i];
        int col = strncmp(arg, "id=", 3) == 0 ? ID :
                  strncmp(arg, "fotur=", 6) == 0 ? FOTUR :
                  strncmp(arg, "skurdur=", 8) == 0 ? SKURDUR : -1;
        if (col < 0 || !valid_value(col, strchr(arg, '=') + 1)) {
            fputs("Ógilt leitarskilyrði.\n", stderr);
            free(columns);
            return 2;
        }
        columns[i] = col;
    }
    FILE *f = fopen(argv[1], "rb");
    if (!f) {
        perror("Gat ekki opnað töfluna");
        free(columns);
        return 2;
    }
    int result = scan(f, argc, argv, columns);
    free(columns);
    if (fclose(f) || fflush(stdout) || ferror(stdout)) {
        fputs("Villa við lestur eða ritun.\n", stderr);
        return 2;
    }
    return result;
}
