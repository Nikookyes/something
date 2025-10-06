#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#define INPUT "cyklistika.txt"

typedef struct {
    int h;
    int m;
    float s;
} TIME;

typedef struct {
    int startNum;
    char* name;
    char* surname;
    char* nation;
    int yearBorn;
    char* club;
    TIME time;
} CYKLISTA;

int totalTime(TIME t) {
    return t.h * 36000 + t.m * 600 + t.s * 10;
}

void swap(CYKLISTA *a, CYKLISTA *b){
    CYKLISTA temp;
    temp = *a;
    *a = *b;
    *b = temp;
}

void misaSort(CYKLISTA *cyclists, int cyclistCount) {
    for (int i = cyclistCount; i > 1; i--) {
        int maxIndex = 0;
        for (int j = 0; j < i; j++) {
            if (totalTime(cyclists[j].time) > totalTime(cyclists[maxIndex].time)) {
                maxIndex = j;
            }
        }
        swap(&cyclists[maxIndex], &cyclists[i - 1]);
    }
}

int oldestPerson(CYKLISTA *cyclists, int cyclistCount) {
    int oldestIndex = 0;
    for (int i = 0; i < cyclistCount; i++) {
        if (cyclists[i].yearBorn < cyclists[oldestIndex].yearBorn) {
            oldestIndex = i;
        }
    }
    return oldestIndex;
}

int getAge(CYKLISTA *cyclisti, int oldestIndex) {
    time_t t = time(NULL);
    struct tm* now = localtime(&t);

    return (now->tm_year + 1900) - cyclisti[oldestIndex].yearBorn;
}

int nationCount(const char* prompt, CYKLISTA *cyclist, int cyclistCount) {
    int nationNum = 0;
    for (int i = 0; i < cyclistCount; i++) {
        if (strcmp(prompt, cyclist[i].nation) == 0) {
            nationNum++;
        }  
    }
    return nationNum;
}

int main() {
    FILE *file = fopen(INPUT, "rb");
    if (file == NULL){
        printf("Error open file.\n");
        exit(1);
    }

    fseek(file, 0, SEEK_END);
    int size = ftell(file);
    fseek(file, 0, SEEK_SET);

    char* buffer = (char*)malloc(size + 1);
    if (buffer == NULL){
        printf("Error allocating memory\n");
        if (fclose(file) != 0){
            printf("Error close file\n");
        }
        exit(1);
    }

    fread(buffer, sizeof(char), size, file);

    int start = 0;
    for (int i = 0; i < size; i++) {
        if (buffer[i] == '\n'){
            start = i + 1;
            break;
        }
    }


    int cyclistCount = 0;
    for (int i = start; i < size; i++) {
        if (buffer[i] == ';' || buffer[i] == '\n') {
            buffer[i] = '\0';
            cyclistCount++;
        }
    }
    cyclistCount /= 7;

    CYKLISTA *cyklisti = (CYKLISTA *)malloc(cyclistCount * sizeof(CYKLISTA));
    if (cyklisti == NULL){
        printf("Error allocating memory\n");
        free(buffer);
        exit(1);
    }
    
    int offset = start;
    for (int i = 0; i < cyclistCount; i++) {
        cyklisti[i].startNum = atoi(buffer + offset);
        offset += strlen(buffer + offset) + 1;

        cyklisti[i].name = (buffer + offset);
        offset += strlen(buffer + offset) + 1;

        cyklisti[i].surname = (buffer + offset);
        offset += strlen(buffer + offset) + 1;

        cyklisti[i].nation = (buffer + offset);
        offset += strlen(buffer + offset) + 1;

        cyklisti[i].yearBorn = atoi(buffer + offset);
        offset += strlen(buffer + offset) + 1;

        cyklisti[i].club = (buffer + offset);
        offset += strlen(buffer + offset) + 1;

        int timeSize = strlen(buffer + offset);
        for (int j = 0; j < timeSize; j++) {
            if (buffer[offset + j] == ':') {
                buffer[offset + j] = '\0';
            }
        }

        cyklisti[i].time.h = atoi(buffer + offset);
        offset += strlen(buffer + offset) + 1;

        cyklisti[i].time.m = atoi(buffer + offset);
        offset += strlen(buffer + offset) + 1;

        cyklisti[i].time.s = atof(buffer + offset);
        offset += strlen(buffer + offset) + 1;
    }

    int czechs = nationCount("CZE", cyklisti, cyclistCount);
    int poles = nationCount("POL", cyklisti, cyclistCount);
    int others = cyclistCount - czechs - poles;

    misaSort(cyklisti, cyclistCount);

    for (int i = 0; i < cyclistCount; i++) {
        printf("%4d %20s %20s %3s %4d %35s %02d:%02d:%04.01f\n", cyklisti[i].startNum, cyklisti[i].name, cyklisti[i].surname,
        cyklisti[i].nation, cyklisti[i].yearBorn, cyklisti[i].club, cyklisti[i].time.h, cyklisti[i].time.m, cyklisti[i].time.s);
    }

    printf("Total: %d\n", cyclistCount);
    printf("Czechs: %d\n", czechs);
    printf("poles: %d\n", poles);
    printf("others: %d\n", others);

    int oldestIndex = oldestPerson(cyklisti, cyclistCount);
    int oldestAge = getAge(cyklisti, oldestIndex);
    printf("The oldest person is %s %s. He is %d years old.\n", cyklisti[oldestIndex].surname, cyklisti[oldestIndex].name, oldestAge);
    
    return 0;
}