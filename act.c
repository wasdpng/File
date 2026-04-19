#include <stdio.h>
#include <stdlib.h>

int stack[5];
int top = -1;

void push() {
    int value;

    if (top == 4) {
        printf("Stack Overflow\n");
    } else {
        printf("Enter value: ");
        scanf("%d", &value);

        top = top + 1;
        stack[top] = value;
    }
}

void pop() {
    if (top == -1) {
        printf("Stack Underflow\n");
    } else {
        printf("Popped: %d\n", stack[top]);
        top = top - 1;
    }
}

void peek() {
    if (top == -1) {
        printf("Stack is empty\n");
    } else {
        printf("Top value: %d\n", stack[top]);
    }
}

void display() {
    int i;

    if (top == -1) {
        printf("Stack is empty\n");
    } else {
        printf("Stack elements:\n");

        for (i = top; i >= 0; i--) {
            printf("%d\n", stack[i]);
        }
    }
}

int main() {

    int choice;

    while (1) {

        printf("\n1 Push\n");
        printf("2 Pop\n");
        printf("3 Peek\n");
        printf("4 Display\n");
        printf("5 Exit\n");

        printf("Enter choice: ");
        scanf("%d", &choice);

        if (choice == 1) {
            push();
        }
        else if (choice == 2) {
            pop();
        }
        else if (choice == 3) {
            peek();
        }
        else if (choice == 4) {
            display();
        }
        else if (choice == 5) {
            exit(0);
        }
        else {
            printf("Invalid choice\n");
        }
    }

    return 0;
}