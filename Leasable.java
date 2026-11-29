public interface Leasable {
    double calculateMonthlyRent(double areaSqMeters);

    default String getFormattedLeaseInvoice(double areaSqMeters) {
        double rent = calculateMonthlyRent(areaSqMeters);
        return "Lease Invoice | Area: " + areaSqMeters + " sqm | Monthly Total: " + formatCurrency(rent);
    }

    private String formatCurrency(double amount) {
        return String.format("EUR %.2f", amount);
    }

    static void printComplianceNotice() {
        System.out.println("[MALL AUTHORITY NOTICE] All retail leases include 23% commercial VAT and fire safety levy.");
    }
}
