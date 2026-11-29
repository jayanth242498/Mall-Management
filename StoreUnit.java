import java.time.LocalDateTime;

public sealed abstract class StoreUnit implements Leasable permits RetailShop, RestaurantOutlet {
    private final String unitCode;
    private final MallWing wing;
    private final LocalDateTime leaseStartDate;

    public StoreUnit(String unitCode) {
        this(unitCode, MallWing.NORTH_ATRIUM);
    }

    public StoreUnit(String unitCode, MallWing wing) {
        this.unitCode = unitCode;
        this.wing = wing;
        this.leaseStartDate = LocalDateTime.now();
    }

    public String getUnitCode() {
        return unitCode;
    }

    public MallWing getWing() {
        return wing;
    }

    public LocalDateTime getLeaseStartDate() {
        return leaseStartDate;
    }

    @Override
    public double calculateMonthlyRent(double areaSqMeters) {
        if (areaSqMeters <= 0) {
            throw new IllegalArgumentException("Floor area must be greater than zero.");
        }
        return areaSqMeters * wing.getBaseSqMeterRate();
    }

    public double calculateMonthlyRent(double areaSqMeters, double promotionalDiscountPercent) {
        double base = calculateMonthlyRent(areaSqMeters);
        return base - (base * (promotionalDiscountPercent / 100.0));
    }

    public String getUnitSummary() {
        return "[" + unitCode + "] Wing: " + wing + " (Rate: EUR " + wing.getBaseSqMeterRate() + "/sqm)";
    }
}
