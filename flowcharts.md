# Flowcharts

Flowcharts are represented in Mermaid. GitHub renders Mermaid diagrams in Markdown.

## Add Student
```mermaid
flowchart TD
 A([Start]) --> B[/Read student details/]
 B --> C{Roll number exists?}
 C -- Yes --> D[Show duplicate message]
 C -- No --> E{Marks valid and subjects match?}
 E -- No --> F[Show validation error]
 E -- Yes --> G[Create dictionary and append to list]
 G --> H[Save JSON]
 H --> I[Show success]
 D --> J([Stop])
 F --> J
 I --> J
```

## Search
```mermaid
flowchart TD
 A([Start]) --> B[/Read roll number/]
 B --> C[Search list]
 C --> D{Found?}
 D -- Yes --> E[Display profile]
 D -- No --> F[Display not found]
 E --> G([Stop])
 F --> G
```

## Update / Delete
```mermaid
flowchart TD
 A([Start]) --> B[/Read roll number/]
 B --> C{Record found?}
 C -- No --> D[Show not found]
 C -- Yes --> E[Update supported field OR confirm deletion]
 E --> F[Save changes if applied]
 D --> G([Stop])
 F --> G
```

## Reports
```mermaid
flowchart TD
 A([Start]) --> B{Records available?}
 B -- No --> C[Show no data]
 B -- Yes --> D[Calculate averages / find max / filter]
 D --> E[Display report]
 C --> F([Stop])
 E --> F
```
