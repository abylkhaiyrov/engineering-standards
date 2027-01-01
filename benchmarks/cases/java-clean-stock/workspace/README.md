# stock reservations

In-memory stock for one warehouse process. Request threads share one `Inventory`. An order reserves at most one product. Repeating a reservation with the same order, product and quantity is accepted and changes nothing; releasing an unknown order does nothing. Callers are already authenticated services.

Compile: `javac -d out *.java`, then `java -ea -cp out InventoryTest`
