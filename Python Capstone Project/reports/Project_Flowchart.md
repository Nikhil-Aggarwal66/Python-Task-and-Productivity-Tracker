# PROJECT FLOWCHART

```mermaid
flowchart TD
    A([Start]) --> B[Display Main Menu]
    B --> C[User Selects an Option]
    C --> D{Selected Option}
    D -->|Add| E[Add New Task]
    D -->|View| F[View All Tasks]
    D -->|Update| G[Update Task]
    D -->|Delete| H[Delete Task]
    D -->|Search| I[Search Task]
    D -->|Analysis| J[Show Productivity Analysis]
    D -->|Exit| K([End])
    E --> L[Save Task Records]
    G --> L
    H --> L
    F --> B
    I --> B
    J --> B
    L --> B
