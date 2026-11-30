import java.util.ArrayList;
import java.util.Date;
import java.util.List;
import java.util.Scanner;
import java.util.function.Predicate;

class InvalidLeaseTermException extends RuntimeException {
    public InvalidLeaseTermException(String message) {
        super(message);
    }
}

public class MallManagementSystem {
    private final List<StoreUnit> activeUnits = new ArrayList<>();
    private final int maxUnits;

    public MallManagementSystem(int maxUnits) {
        if (maxUnits <= 0) {
            throw new IllegalArgumentException("Maximum unit count must be greater than zero.");
        }
        this.maxUnits = maxUnits;
    }

    public void registerUnits(StoreUnit... units) throws MallCapacityExceededException {
        for (var u : units) {
            if (activeUnits.size() >= maxUnits) {
                throw new MallCapacityExceededException(
                        "Cannot lease " + u.getUnitCode() + ": Mall is at full occupancy!");
            }
            activeUnits.add(u);
        }
    }

    public void printUnitsByWing(MallWing targetWing) {
        Predicate<StoreUnit> wingFilter = u -> u.getWing() == targetWing;
        System.out.println("\n--- Store Units in " + targetWing + " ---");
        activeUnits.stream()
                .filter(wingFilter)
                .map(StoreUnit::getUnitSummary)
                .forEach(System.out::println);
    }

    public String inspectUnitCategory(StoreUnit unit) {
        return switch (unit) {
            case RestaurantOutlet r -> "Food & Dining Outlet (" + r.getUnitCode() + ")";
            case RetailShop s -> "General Retail Shop (" + s.getUnitCode() + ")";
        };
    }

    // Java 27 primitive switch pattern matching (JEP 532)
    public String categorizeLeaseMonths(int months) {
        return switch (months) {
            case int m when m <= 0 -> throw new InvalidLeaseTermException("Lease months must be positive: " + m);
            case 1 -> "Pop-Up Short Lease (1 month)";
            case int m when m <= 12 -> "Standard Annual Lease (" + m + " months)";
            case int m -> "Anchor Multi-Year Lease (" + m + " months - eligible for 10% loyalty rebate)";
        };
    }

    public String generateMonthlyLedger(LeaseReceipt[] receipts) {
        var sb = new StringBuilder("\n=== MONTHLY LEASE LEDGER ===\n");
        for (LeaseReceipt r : receipts) {
            sb.append("Receipt #").append(r.receiptId())
                    .append(" | Unit: ").append(r.unitCode())
                    .append(" | Area: ").append(r.areaSqMeters()).append(" sqm")
                    .append(" | Paid: EUR ").append(String.format("%.2f", r.totalPaid()))
                    .append("\n");
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        Leasable.printComplianceNotice();
        var mall = new MallManagementSystem(5);

        Date rawDate = new Date();
        TenantProfile tenant = new TenantProfile("Emerald Retail Ltd", rawDate);
        rawDate.setTime(0);
        System.out.println("Immutable Tenant Contract Signed: " + tenant.getContractSignedDate());

        // Pre-load sample units via varargs
        try {
            mall.registerUnits(
                    new RetailShop("SHOP-101", MallWing.NORTH_ATRIUM),
                    new RestaurantOutlet("FOOD-204", MallWing.FOOD_COURT, true));
        } catch (MallCapacityExceededException e) {
            System.err.println(e.getMessage());
        }

        String menu = """

                === ATHLONE TOWN CENTRE MALL SYSTEM ===
                1. Lease a Retail Shop
                2. Lease a Restaurant Outlet
                3. Inspect All Active Store Units
                4. Filter Units by Mall Wing
                5. Evaluate Lease Term Category (Java 27 Preview)
                6. Generate Sample Lease Ledger
                7. Exit
                Select option:\s""";

        try (Scanner scanner = new Scanner(System.in)) {
            boolean running = true;
            while (running) {
                System.out.print(menu);
                String choice = scanner.nextLine().trim();

                switch (choice) {
                    case "1" -> {
                        System.out.print("Enter Shop Unit Code: ");
                        String code = scanner.nextLine().toUpperCase();
                        try {
                            mall.registerUnits(new RetailShop(code, MallWing.LUXURY_GALLERIA));
                            System.out.println("Retail shop leased successfully.");
                        } catch (MallCapacityExceededException e) {
                            System.err.println("Error: " + e.getMessage());
                        }
                    }
                    case "2" -> {
                        System.out.print("Enter Restaurant Unit Code: ");
                        String code = scanner.nextLine().toUpperCase();
                        System.out.print("Includes commercial kitchen extraction? (true/false): ");
                        boolean kitchen = Boolean.parseBoolean(scanner.nextLine());
                        try {
                            mall.registerUnits(new RestaurantOutlet(code, MallWing.FOOD_COURT, kitchen));
                            System.out.println("Restaurant outlet leased successfully.");
                        } catch (MallCapacityExceededException e) {
                            System.err.println("Error: " + e.getMessage());
                        }
                    }
                    case "3" -> {
                        for (StoreUnit u : mall.activeUnits) {
                            System.out.println(mall.inspectUnitCategory(u) + " -> 50sqm Rent: "
                                    + u.getFormattedLeaseInvoice(50.0));
                        }
                    }
                    case "4" -> mall.printUnitsByWing(MallWing.FOOD_COURT);
                    case "5" -> {
                        System.out.print("Enter lease duration in months: ");
                        int months = Integer.parseInt(scanner.nextLine());
                        System.out.println(mall.categorizeLeaseMonths(months));
                    }
                    case "6" -> {
                        LeaseReceipt[] receipts = {
                                new LeaseReceipt("L01", "SHOP-101", 50.0, 2250.00),
                                new LeaseReceipt("L02", "FOOD-204", 50.0, 3500.00)
                        };
                        System.out.println(mall.generateMonthlyLedger(receipts));
                    }
                    case "7" -> running = false;
                    default -> System.out.println("Invalid option.");
                }
            }
        }
    }
}
