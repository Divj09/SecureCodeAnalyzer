#include <stdio.h>
#include <string.h>

#define DB_PASSWORD "admin123"

void unsafe_input() {
    char buffer[50];
    printf("Enter name: ");
    gets(buffer);
    printf("Hello %s\n", buffer);
}

void build_query(char *username) {
    char query[200];
    sprintf(query, "SELECT * FROM users WHERE username = '" + username + "'");
}

int main() {
    char password[] = "secret123";
    char user_input[100];
    
    scanf("%s", user_input);
    unsafe_input();
    
    return 0;
}