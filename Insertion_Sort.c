#include<stdio.h>
#include<stdlib.h>
#include<time.h>

void insertion_Sort(int arr[],int n){
    for(int i=1;i<n;i++){
        int key = arr[i];
        int j = i-1;
        while(j>=0 && arr[j]>key){
            arr[j+1]=arr[j];
            j--; 
        }
        arr[j+1]=key;
    }
}

void generate_random_array(int arr[], int n){
    for(int i=0;i<n;i++){
        arr[i]=rand()%10000;
    }
}

int main(){
    int n,key;
    printf("enter size of array (n):");
    scanf("%d",&n);

    int *arr = (int*)malloc(n*sizeof(int));
    if(arr == NULL){
        printf("Memory is full!");
    }

    srand(time(NULL));
    generate_random_array(arr,n);

    time_t start = clock();
    for(int i=0;i<n;i++){
        insertion_Sort(arr,n);
    }
    time_t end = clock();

    double total_time = ((double)(end-start))/CLOCKS_PER_SEC;
    printf("Time taken to %d element using insertion_sort is:%.6f\n",n,total_time);

    return 0;
}