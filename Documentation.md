# Project Documentation: ShopFood Online Food Delivery Platform

## 1. Problem Statement
ShopFood is a fast-growing online food delivery platform facing challenges during peak hours, including slow response times, inefficient order allocation, and difficulty in handling real-time updates for delivery tracking. The system requires a redesign using a scalable and distributed architecture to manage high concurrency, ensure fault tolerance, and maintain data consistency for orders and payments while maintaining high availability.

## 2. Proposed Solution
The proposed solution involves transitioning to a **Microservices Architecture**. By decoupling the system into independent services (User Service, Restaurant Service, Order Service, Delivery Service, and Payment Service), we can scale individual components independently based on demand. 

To resolve real-time tracking issues, we will introduce **WebSockets** and a **Message Broker (e.g., Kafka)** to handle asynchronous event streaming efficiently. A combination of SQL (for transactional data) and NoSQL (for high-volume read/write data like tracking) databases will be employed.

## 3. System Architecture

```mermaid
graph TD
    Client[Client App / Web] --> API_GW[API Gateway]
    
    API_GW --> US[User Service]
    API_GW --> RS[Restaurant Service]
    API_GW --> OS[Order Service]
    API_GW --> DS[Delivery Service]
    API_GW --> PS[Payment Service]
    
    OS --> Kafka((Event Bus / Kafka))
    PS --> Kafka
    DS --> Kafka
    
    US -.-> DB_Users[(PostgreSQL: Users)]
    RS -.-> DB_Rest[(MongoDB: Restaurants)]
    OS -.-> DB_Orders[(PostgreSQL: Orders)]
    DS -.-> DB_Del[(Redis: Tracking)]
    PS -.-> DB_Pay[(PostgreSQL: Payments)]
    
    Kafka --> Notification[Notification Service]
```

### Architecture Highlights:
- **API Gateway**: Acts as a single entry point, handling authentication, rate limiting, and request routing.
- **Event-Driven Asynchronous Processing**: Heavy tasks like matching a delivery partner are handled asynchronously via Kafka to prevent blocking the Order Service.
- **Caching**: Redis is used to cache restaurant menus and manage real-time geolocation data of delivery partners, heavily reducing database load.

## 4. Module Description
- **User Service**: Handles user registration, authentication, and profile management.
- **Restaurant Service**: Manages restaurant onboarding, menu updates, and availability. Optimized for high-read throughput.
- **Order Service**: Core service that manages the cart, validates orders, communicates with payment, and tracks the order lifecycle.
- **Delivery Service**: Responsible for partner allocation algorithm (matching based on distance and load) and handling real-time GPS coordinates.
- **Payment Service**: Integrates with third-party payment gateways (Stripe/Razorpay) ensuring ACID properties for financial transactions.

## 5. Database Design

| Service | Database Type | Reason |
|---------|---------------|--------|
| **User** | Relational (PostgreSQL) | Requires structured data and strong consistency for user credentials. |
| **Restaurant** | NoSQL (MongoDB) | Menus are hierarchical and unstructured; NoSQL allows fast retrieval and flexible schema. |
| **Order** | Relational (PostgreSQL) | Orders require strict ACID compliance to avoid lost or duplicate orders. |
| **Delivery** | Redis / Cassandra | Needs to handle extremely high-velocity write operations for continuous GPS pings. |

### Sample Schema (Orders)
- `order_id` (PK, UUID)
- `user_id` (FK)
- `restaurant_id` (FK)
- `status` (ENUM: PENDING, PREPARING, DELIVERED)
- `total_amount` (DECIMAL)
- `created_at` (TIMESTAMP)

## 6. Technology Stack
- **Backend Framework**: Python (FastAPI) for high performance and async capabilities.
- **Databases**: PostgreSQL, MongoDB, Redis.
- **Message Broker**: Apache Kafka.
- **Deployment**: Docker, Kubernetes for orchestration.
- **Real-Time Communication**: WebSockets for live tracking.

## 7. Implementation Details
The current prototype is implemented using **FastAPI** with an in-memory database simulation to demonstrate core interactions:
- `OrderService.place_order` handles the synchronous validation and creation of an order.
- `DeliveryService.assign_partner` simulates the asynchronous allocation of an available delivery partner to the order.
- The use of `Pydantic` models ensures strict data validation simulating a robust API contract.

## 8. Screenshots
*(In a complete submission, screenshots of the running FastAPI Swagger UI, order placement requests, and JSON responses would be placed here. Below is a simulated response.)*

**Placing an Order Response:**
```json
{
  "order_id": 1,
  "user_id": 1,
  "restaurant_id": 1,
  "status": "PREPARING",
  "total_amount": 8.98
}
```

## 9. Future Scope
- **Surge Pricing Module**: Implementing a dynamic pricing algorithm during peak hours based on supply and demand metrics.
- **AI-Powered Recommendations**: Leveraging machine learning to recommend restaurants and dishes based on past user behavior.
- **Advanced Route Optimization**: Utilizing map APIs to provide better ETA predictions considering live traffic conditions.
