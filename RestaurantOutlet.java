public final class RestaurantOutlet extends StoreUnit {
    private final boolean hasCommercialKitchen;

    public RestaurantOutlet(String unitCode, MallWing wing, boolean hasCommercialKitchen) {
        super(unitCode, wing);
        this.hasCommercialKitchen = hasCommercialKitchen;
    }

    public boolean hasCommercialKitchen() {
        return hasCommercialKitchen;
    }

    @Override
    public double calculateMonthlyRent(double areaSqMeters) {
        double baseRent = super.calculateMonthlyRent(areaSqMeters);
        return hasCommercialKitchen ? baseRent + 500.00 : baseRent;
    }
}
