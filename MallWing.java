public enum MallWing {
    NORTH_ATRIUM(45.0),
    FOOD_COURT(60.0),
    LUXURY_GALLERIA(120.0);

    private final double baseSqMeterRate;

    MallWing(double baseSqMeterRate) {
        this.baseSqMeterRate = baseSqMeterRate;
    }

    public double getBaseSqMeterRate() {
        return baseSqMeterRate;
    }
}
