#include <stdio.h>
#include <stdlib.h>

// 1. The Blueprint (Structure Definition)
struct Node {
    char data;
    struct Node* left;
    struct Node* right;
};

// 2. Function to create a new node
struct Node* createNode(char data) {
    struct Node* newNode = (struct Node*)malloc(sizeof(struct Node));
    newNode->data = data;
    newNode->left = NULL;
    newNode->right = NULL;
    return newNode;
}

// 3. Your In-order Traversal Function
void inorder(struct Node* root) {
    if (root != NULL) {
        inorder(root->left);       // Traverse Left
        printf("%c ", root->data); // Visit Node
        inorder(root->right);      // Traverse Right
    }
}

// 4. Main Function to build the tree and run the code
int main() {
    // Building the tree
    struct Node* root = createNode('R');
    root->left = createNode('A');
    root->right = createNode('B');
    root->left->left = createNode('C');
    root->left->right = createNode('D');
    root->right->left = createNode('E');
    root->right->right = createNode('F');
    root->right->right->right = createNode('G');

    printf("In-order Traversal: ");
    inorder(root);
    
    return 0;
}