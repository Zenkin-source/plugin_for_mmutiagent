# Design Patterns Reference

## Creational Patterns
- **Singleton**: Global state, configuration, logging
- **Factory**: Object creation with complex logic
- **Builder**: Complex object construction with many parameters

## Structural Patterns
- **Adapter**: Interface compatibility between systems
- **Decorator**: Dynamically add behavior to objects
- **Facade**: Simplify complex subsystem interfaces

## Behavioral Patterns
- **Observer**: Event-driven architectures, pub/sub systems
- **Strategy**: Interchangeable algorithms (e.g., sorting, payment methods)
- **Command**: Request queuing, undo/redo operations

## Architecture Patterns
- **MVC/MVT**: Web framework pattern (Django, Rails)
- **Repository**: Data access abstraction layer
- **Service Layer**: Business logic encapsulation
- **Middleware Pipeline**: Request/response processing chain

## When to Use
- REST API → MVC + Repository + Service Layer
- CLI Tool → Command Pattern
- Data Pipeline → Pipeline + Observer
- Library → Factory + Strategy
