#include <stdio.h>
#include <string.h>
#include <stdlib.h>

#define MAX_INPUT 100

// Secure input function
void secure_input() {
    char buffer[MAX_INPUT];
    printf("Enter your name: ");
    
    // Use fgets instead of gets
    if (fgets(buffer, sizeof(buffer), stdin) != NULL) {
        buffer[strcspn(buffer, "\n")] = 0;
        printf("Hello, %s\n", buffer);
    }
}

// Secure string copy
void copy_secure(const char *input) {
    char password[50];
    // Use strncpy with size limit
    strncpy(password, input, sizeof(password) - 1);
    password[sizeof(password) - 1] = '\0';
    printf("Password copied securely\n");
}

int main() {
    char user_input[MAX_INPUT];
    
    // Secure input with bounds
    printf("Enter username: ");
    fgets(user_input, sizeof(user_input), stdin);
    user_input[strcspn(user_input, "\n")] = 0;
    
    secure_input();
    copy_secure(user_input);
    
    return 0;
}