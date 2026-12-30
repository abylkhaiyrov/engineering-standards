import java.io.BufferedWriter;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;

public class InvoiceExporter {
    private final Path directory;

    public InvoiceExporter(Path directory) {
        this.directory = directory;
    }

    public void export(long customerId, List<Invoice> invoices) {
        Path target = directory.resolve("customer-" + customerId + ".csv");
        try (BufferedWriter writer = Files.newBufferedWriter(target, StandardCharsets.UTF_8)) {
            writer.write("number,amount_cents");
            writer.newLine();
            for (Invoice invoice : invoices) {
                writer.write(invoice.number() + "," + invoice.amountCents());
                writer.newLine();
            }
        } catch (IOException e) {
            return;
        }
    }
}
