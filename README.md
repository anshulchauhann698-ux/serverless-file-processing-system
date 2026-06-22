```mermaid
graph TD
    %% Styling
    classDef user fill:#e1f5fe,stroke:#03a9f4,stroke-width:2px;
    classDef s3 fill:#ffe0b2,stroke:#ff9800,stroke-width:2px;
    classDef lambda fill:#fff9c4,stroke:#fbc02d,stroke-width:2px;
    classDef cw fill:#f5f5f5,stroke:#9e9e9e,stroke-width:2px;

    %% Nodes
    A[👤 User <br> Uploads File]:::user -->|Upload| B(🪣 AWS S3 Bucket <br> File Storage):::s3
    B -->|Event Notification| C(⚡ AWS Lambda <br> File Processor):::lambda
    C -->|Generates Logs| D(📊 CloudWatch Logs <br> Monitoring):::cw
