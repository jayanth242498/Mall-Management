import os
from generate_assets import render_code_snippet

# Figure 1: Class Implementation example - StoreUnit.java
render_code_snippet(
    "StoreUnit.java", 1,
    [
        "import java.time.LocalDateTime;",
        "",
        "public sealed abstract class StoreUnit implements Leasable permits RetailShop, RestaurantOutlet {",
        "    private final String unitCode;",
        "    private final MallWing wing;",
        "    private final LocalDateTime leaseStartDate;",
        "",
        "    public StoreUnit(String unitCode) {",
        "        this(unitCode, MallWing.NORTH_ATRIUM);",
        "    }"
    ],
    highlight_lines=[(2, 5)],
    out_filename="fig1_class.png"
)

# Figure 2: this () and this implementation in StoreUnit.java
render_code_snippet(
    "StoreUnit.java", 8,
    [
        "    // constructor chaining using this()",
        "    public StoreUnit(String unitCode) {",
        "        this(unitCode, MallWing.NORTH_ATRIUM);",
        "    }",
        "",
        "    public StoreUnit(String unitCode, MallWing wing) {",
        "        this.unitCode = unitCode;",
        "        this.wing = wing;",
        "        this.leaseStartDate = LocalDateTime.now();",
        "    }"
    ],
    highlight_lines=[(2, 2), (6, 8)],
    out_filename="fig2_this.png"
)

# Figure 3: Method Overloading Implementation in StoreUnit.java
render_code_snippet(
    "StoreUnit.java", 31,
    [
        "    @Override",
        "    public double calculateMonthlyRent(double areaSqMeters) {",
        "        if (areaSqMeters <= 0) {",
        "            throw new IllegalArgumentException(\"Floor area must be greater than zero.\");",
        "        }",
        "        return areaSqMeters * wing.getBaseSqMeterRate();",
        "    }",
        "",
        "    public double calculateMonthlyRent(double areaSqMeters, double promotionalDiscountPercent) {",
        "        double base = calculateMonthlyRent(areaSqMeters);",
        "        return base - (base * (promotionalDiscountPercent / 100.0));",
        "    }"
    ],
    highlight_lines=[(1, 1), (8, 8)],
    out_filename="fig3_method_overloading.png"
)

# Figure 4: Varargs implementation in MallManagementSystem.java
render_code_snippet(
    "MallManagementSystem.java", 23,
    [
        "    public void registerUnits(StoreUnit... units) throws MallCapacityExceededException {",
        "        for (var u : units) {",
        "            if (activeUnits.size() >= maxUnits) {",
        "                throw new MallCapacityExceededException(\"Cannot lease \" + u.getUnitCode() + \": Mall is at full occupancy!\");",
        "            }",
        "            activeUnits.add(u);",
        "        }",
        "    }"
    ],
    highlight_lines=[(0, 0)],
    out_filename="fig4_varargs.png"
)

# Figure 5: LVTI Implementation in MallManagementSystem.java
render_code_snippet(
    "MallManagementSystem.java", 24,
    [
        "        for (var u : units) {",
        "            if (activeUnits.size() >= maxUnits) { ... }",
        "            activeUnits.add(u);",
        "        }",
        "        ...",
        "        var mall = new MallManagementSystem(5);",
        "        var sb = new StringBuilder(\"\\n=== MONTHLY LEASE LEDGER ===\\n\");"
    ],
    highlight_lines=[(0, 0), (5, 6)],
    out_filename="fig5_lvti.png"
)

# Figure 6: Encapsulation implementation in StoreUnit.java
render_code_snippet(
    "StoreUnit.java", 4,
    [
        "    private final String unitCode;",
        "    private final MallWing wing;",
        "    private final LocalDateTime leaseStartDate;",
        "    ...",
        "    public String getUnitCode() {",
        "        return unitCode;",
        "    }",
        "    public MallWing getWing() {",
        "        return wing;",
        "    }",
        "    public LocalDateTime getLeaseStartDate() {",
        "        return leaseStartDate;",
        "    }"
    ],
    highlight_lines=[(0, 2), (4, 12)],
    out_filename="fig6_encapsulation.png"
)

# Figure 7: Interface Leasable with calculateMonthlyRent method
render_code_snippet(
    "Leasable.java", 1,
    [
        "public interface Leasable {",
        "    double calculateMonthlyRent(double areaSqMeters);",
        "",
        "    default String getFormattedLeaseInvoice(double areaSqMeters) {",
        "        double rent = calculateMonthlyRent(areaSqMeters);",
        "        return \"Lease Invoice | Area: \" + areaSqMeters + \" sqm | Monthly Total: \" + formatCurrency(rent);",
        "    }"
    ],
    highlight_lines=[(1, 1)],
    out_filename="fig7_interface.png"
)

# Figure 8: RetailShop and RestaurantOutlet inherited from StoreUnit class
render_code_snippet(
    "RetailShop.java", 1,
    [
        "public final class RetailShop extends StoreUnit {",
        "    public RetailShop(String unitCode, MallWing wing) {",
        "        super(unitCode, wing);",
        "    }",
        "}",
        "// In RestaurantOutlet.java:",
        "public final class RestaurantOutlet extends StoreUnit {",
        "    private final boolean hasCommercialKitchen;",
        "    ..."
    ],
    highlight_lines=[(0, 0), (6, 6)],
    out_filename="fig8_inheritance.png"
)

# Figure 9: RestaurantOutlet class Overriding calculateMonthlyRent()
render_code_snippet(
    "RestaurantOutlet.java", 12,
    [
        "    @Override",
        "    public double calculateMonthlyRent(double areaSqMeters) {",
        "        double baseRent = super.calculateMonthlyRent(areaSqMeters);",
        "        return hasCommercialKitchen ? baseRent + 500.00 : baseRent;",
        "    }"
    ],
    highlight_lines=[(0, 4)],
    out_filename="fig9_overriding.png"
)

# Figure 10: Polymorphism Implementation using Overloaded and Overridden Methods
render_code_snippet(
    "MallManagementSystem.java", 112,
    [
        "    case \"3\" -> {",
        "        for (StoreUnit u : mall.activeUnits) {",
        "            // Dynamic dispatch invokes subclass rent calculation via interface default method",
        "            System.out.println(mall.inspectUnitCategory(u) + \" -> 50sqm Rent: \" + ",
        "                               u.getFormattedLeaseInvoice(50.0));",
        "        }",
        "    }"
    ],
    highlight_lines=[(3, 4)],
    out_filename="fig10_polymorphism.png"
)

# Figure 11: super() and super. Implementation in RestaurantOutlet.java
render_code_snippet(
    "RestaurantOutlet.java", 4,
    [
        "    public RestaurantOutlet(String unitCode, MallWing wing, boolean hasCommercialKitchen) {",
        "        super(unitCode, wing); // invokes StoreUnit parent constructor",
        "        this.hasCommercialKitchen = hasCommercialKitchen;",
        "    }",
        "    ...",
        "    @Override",
        "    public double calculateMonthlyRent(double areaSqMeters) {",
        "        double baseRent = super.calculateMonthlyRent(areaSqMeters); // invokes parent method",
        "        return hasCommercialKitchen ? baseRent + 500.00 : baseRent;",
        "    }"
    ],
    highlight_lines=[(1, 1), (7, 7)],
    out_filename="fig11_super.png"
)

# Figure 12: MallCapacityExceededException Checked Exception Implementation
render_code_snippet(
    "MallCapacityExceededException.java", 1,
    [
        "public class MallCapacityExceededException extends Exception {",
        "    public MallCapacityExceededException(String message) {",
        "        super(message);",
        "    }",
        "}"
    ],
    highlight_lines=[(0, 0)],
    out_filename="fig12_checked_exception.png"
)

# Figure 13: Try Catch statement to manage MallCapacityExceededException
render_code_snippet(
    "MallManagementSystem.java", 98,
    [
        "        try {",
        "            mall.registerUnits(new RetailShop(code, MallWing.LUXURY_GALLERIA));",
        "            System.out.println(\"Retail shop leased successfully.\");",
        "        } catch (MallCapacityExceededException e) {",
        "            System.err.println(\"Error: \" + e.getMessage());",
        "        }"
    ],
    highlight_lines=[(0, 5)],
    out_filename="fig13_try_catch.png"
)

# Figure 14: InvalidLeaseTermException Unchecked Exception Implementation
render_code_snippet(
    "MallManagementSystem.java", 7,
    [
        "class InvalidLeaseTermException extends RuntimeException {",
        "    public InvalidLeaseTermException(String message) {",
        "        super(message);",
        "    }",
        "}"
    ],
    highlight_lines=[(0, 0)],
    out_filename="fig14_unchecked_exception.png"
)

# Figure 15: InvalidLeaseTermException is thrown in categorizeLeaseMonths
render_code_snippet(
    "MallManagementSystem.java", 50,
    [
        "    public String categorizeLeaseMonths(int months) {",
        "        return switch (months) {",
        "            case int m when m <= 0  -> throw new InvalidLeaseTermException(\"Lease months must be positive: \" + m);",
        "            case 1                  -> \"Pop-Up Short Lease (1 month)\";",
        "            case int m when m <= 12 -> \"Standard Annual Lease (\" + m + \" months)\";",
        "            case int m              -> \"Anchor Multi-Year Lease (\" + m + \" months - eligible for 10% rebate)\";",
        "        };",
        "    }"
    ],
    highlight_lines=[(2, 2)],
    out_filename="fig15_exception_thrown.png"
)

# Figure 16: MallWing Names and Rates as Enum
render_code_snippet(
    "MallWing.java", 1,
    [
        "public enum MallWing {",
        "    NORTH_ATRIUM(45.0),",
        "    FOOD_COURT(60.0),",
        "    LUXURY_GALLERIA(120.0);",
        "    ...",
        "}"
    ],
    highlight_lines=[(1, 3)],
    out_filename="fig16_enum_constants.png"
)

# Figure 17: MallWing constructor and getBaseSqMeterRate method
render_code_snippet(
    "MallWing.java", 6,
    [
        "    private final double baseSqMeterRate;",
        "",
        "    MallWing(double baseSqMeterRate) {",
        "        this.baseSqMeterRate = baseSqMeterRate;",
        "    }",
        "",
        "    public double getBaseSqMeterRate() {",
        "        return baseSqMeterRate;",
        "    }"
    ],
    highlight_lines=[(2, 4), (6, 8)],
    out_filename="fig17_enum_methods.png"
)

# Figure 18: Varargs which in the backend is treated as an array
render_code_snippet(
    "MallManagementSystem.java", 23,
    [
        "    public void registerUnits(StoreUnit... units) throws MallCapacityExceededException {",
        "        // units is internally represented and handled as StoreUnit[]",
        "        for (var u : units) {",
        "            if (activeUnits.size() >= maxUnits) {",
        "                throw new MallCapacityExceededException(...);",
        "            }",
        "            activeUnits.add(u);",
        "        }",
        "    }"
    ],
    highlight_lines=[(2, 7)],
    out_filename="fig18_varargs_array.png"
)

# Figure 19: String APIs and Text Blocks implementation
render_code_snippet(
    "MallManagementSystem.java", 80,
    [
        "    // Java Text Block and String formatting APIs",
        "    String menu = \"\"\"",
        "            === ATHLONE TOWN CENTRE MALL SYSTEM ===",
        "            1. Lease a Retail Shop",
        "            2. Lease a Restaurant Outlet",
        "            3. Inspect All Active Store Units",
        "            4. Filter Units by Mall Wing",
        "            5. Evaluate Lease Term Category (Java 27 Preview)",
        "            6. Generate Sample Lease Ledger",
        "            7. Exit",
        "            Select option:\\s\"\"\";",
        "    ...",
        "    return String.format(\"EUR %.2f\", amount);"
    ],
    highlight_lines=[(1, 10), (12, 12)],
    out_filename="fig19_string_apis.png"
)

# Figure 20: StringBuilder Implementation for Monthly Ledger
render_code_snippet(
    "MallManagementSystem.java", 58,
    [
        "    public String generateMonthlyLedger(LeaseReceipt[] receipts) {",
        "        var sb = new StringBuilder(\"\\n=== MONTHLY LEASE LEDGER ===\\n\");",
        "        for (LeaseReceipt r : receipts) {",
        "            sb.append(\"Receipt #\").append(r.receiptId())",
        "              .append(\" | Unit: \").append(r.unitCode())",
        "              .append(\" | Area: \").append(r.areaSqMeters()).append(\" sqm\")",
        "              .append(\" | Paid: EUR \").append(String.format(\"%.2f\", r.totalPaid()))",
        "              .append(\"\\n\");",
        "        }",
        "        return sb.toString();",
        "    }"
    ],
    highlight_lines=[(1, 1), (3, 7), (9, 9)],
    out_filename="fig20_stringbuilder.png"
)

# Figure 21: ArrayList usage in MallManagementSystem
render_code_snippet(
    "MallManagementSystem.java", 14,
    [
        "public class MallManagementSystem {",
        "    private final List<StoreUnit> activeUnits = new ArrayList<>();",
        "    private final int maxUnits;",
        "    ...",
        "    public void registerUnits(StoreUnit... units) throws MallCapacityExceededException {",
        "        for (var u : units) {",
        "            activeUnits.add(u);",
        "        }",
        "    }"
    ],
    highlight_lines=[(1, 1), (6, 6)],
    out_filename="fig21_arraylist.png"
)

# Figure 22: Date and LocalDateTime API usage
render_code_snippet(
    "MallManagementSystem.java", 69,
    [
        "        Date rawDate = new Date();",
        "        TenantProfile tenant = new TenantProfile(\"Emerald Retail Ltd\", rawDate);",
        "        rawDate.setTime(0); // Attempt mutation",
        "        System.out.println(\"Immutable Tenant Contract Signed: \" + tenant.getContractSignedDate());",
        "        ...",
        "        // In StoreUnit.java:",
        "        this.leaseStartDate = LocalDateTime.now();"
    ],
    highlight_lines=[(0, 3), (6, 6)],
    out_filename="fig22_date_api.png"
)

# Figure 23: Call by Value Primitive Type in Rent Calculation
render_code_snippet(
    "StoreUnit.java", 39,
    [
        "    // Primitive double values passed by value (copied)",
        "    public double calculateMonthlyRent(double areaSqMeters, double promotionalDiscountPercent) {",
        "        double base = calculateMonthlyRent(areaSqMeters);",
        "        return base - (base * (promotionalDiscountPercent / 100.0));",
        "    }"
    ],
    highlight_lines=[(1, 1)],
    out_filename="fig23_call_by_value_primitive.png"
)

# Figure 24: Call by Value Object Reference in registerUnits
render_code_snippet(
    "MallManagementSystem.java", 74,
    [
        "        // Object references copied by value into registerUnits method",
        "        mall.registerUnits(",
        "            new RetailShop(\"SHOP-101\", MallWing.NORTH_ATRIUM),",
        "            new RestaurantOutlet(\"FOOD-204\", MallWing.FOOD_COURT, true)",
        "        );"
    ],
    highlight_lines=[(2, 3)],
    out_filename="fig24_call_by_value_object.png"
)

# Figure 25: Defensive Copying in TenantProfile
render_code_snippet(
    "TenantProfile.java", 6,
    [
        "    public TenantProfile(String tenantName, Date contractSignedDate) {",
        "        this.tenantName = tenantName;",
        "        // Defensive copy on constructor input to prevent external modification",
        "        this.contractSignedDate = new Date(contractSignedDate.getTime());",
        "    }",
        "",
        "    public Date getContractSignedDate() {",
        "        // Defensive copy on getter output to maintain encapsulation",
        "        return new Date(contractSignedDate.getTime());",
        "    }"
    ],
    highlight_lines=[(3, 3), (8, 8)],
    out_filename="fig25_defensive_copying.png"
)

# Figure 26: Private Method formatCurrency in Leasable Interface
render_code_snippet(
    "Leasable.java", 9,
    [
        "    // Private helper method inside interface for encapsulation and reuse",
        "    private String formatCurrency(double amount) {",
        "        return String.format(\"EUR %.2f\", amount);",
        "    }"
    ],
    highlight_lines=[(1, 3)],
    out_filename="fig26_private_interface_method.png"
)

# Figure 27: Default Interface method getFormattedLeaseInvoice
render_code_snippet(
    "Leasable.java", 4,
    [
        "    default String getFormattedLeaseInvoice(double areaSqMeters) {",
        "        double rent = calculateMonthlyRent(areaSqMeters);",
        "        return \"Lease Invoice | Area: \" + areaSqMeters + \" sqm | Monthly Total: \" + formatCurrency(rent);",
        "    }"
    ],
    highlight_lines=[(0, 3)],
    out_filename="fig27_default_interface_method.png"
)

# Figure 28: Static Interface Method printComplianceNotice
render_code_snippet(
    "Leasable.java", 13,
    [
        "    static void printComplianceNotice() {",
        "        System.out.println(\"[MALL AUTHORITY NOTICE] All retail leases include 23% commercial VAT and fire safety levy.\");",
        "    }"
    ],
    highlight_lines=[(0, 2)],
    out_filename="fig28_static_interface_method.png"
)

# Figure 29: Records Implementation in LeaseReceipt.java
render_code_snippet(
    "LeaseReceipt.java", 1,
    [
        "// Java Record - concise immutable data carrier with compiler-generated components",
        "public record LeaseReceipt(String receiptId, String unitCode, double areaSqMeters, double totalPaid) {}"
    ],
    highlight_lines=[(1, 1)],
    out_filename="fig29_records.png"
)

# Figure 30: TenantProfile as Custom Immutable Class
render_code_snippet(
    "TenantProfile.java", 3,
    [
        "public final class TenantProfile {",
        "    private final String tenantName;",
        "    private final Date contractSignedDate;",
        "",
        "    public TenantProfile(String tenantName, Date contractSignedDate) {",
        "        this.tenantName = tenantName;",
        "        this.contractSignedDate = new Date(contractSignedDate.getTime());",
        "    }",
        "    ...",
        "}"
    ],
    highlight_lines=[(0, 2)],
    out_filename="fig30_custom_immutable.png"
)

# Figure 31: Lambda and Predicate used to filter units by MallWing
render_code_snippet(
    "MallManagementSystem.java", 32,
    [
        "    public void printUnitsByWing(MallWing targetWing) {",
        "        Predicate<StoreUnit> wingFilter = u -> u.getWing() == targetWing;",
        "        System.out.println(\"\\n--- Store Units in \" + targetWing + \" ---\");",
        "        activeUnits.stream()",
        "                   .filter(wingFilter)",
        "                   .map(StoreUnit::getUnitSummary)",
        "                   .forEach(System.out::println);",
        "    }"
    ],
    highlight_lines=[(1, 1), (4, 4)],
    out_filename="fig31_lambda_predicate.png"
)

# Figure 32: Method Reference Implementation in stream pipeline
render_code_snippet(
    "MallManagementSystem.java", 35,
    [
        "        activeUnits.stream()",
        "                   .filter(wingFilter)",
        "                   .map(StoreUnit::getUnitSummary)     // Method reference to instance method",
        "                   .forEach(System.out::println);      // Method reference to PrintStream println"
    ],
    highlight_lines=[(2, 3)],
    out_filename="fig32_method_reference.png"
)

# Figure 33: Switch Expression for CLI Menu and Unit Category Inspection
render_code_snippet(
    "MallManagementSystem.java", 41,
    [
        "    public String inspectUnitCategory(StoreUnit unit) {",
        "        return switch (unit) {",
        "            case RestaurantOutlet r -> \"Food & Dining Outlet (\" + r.getUnitCode() + \")\";",
        "            case RetailShop s       -> \"General Retail Shop (\" + s.getUnitCode() + \")\";",
        "        };",
        "    }"
    ],
    highlight_lines=[(1, 4)],
    out_filename="fig33_switch_expression.png"
)

# Figure 34: Sealed Class Implementation in StoreUnit.java
render_code_snippet(
    "StoreUnit.java", 3,
    [
        "public sealed abstract class StoreUnit implements Leasable permits RetailShop, RestaurantOutlet {",
        "    private final String unitCode;",
        "    private final MallWing wing;",
        "    private final LocalDateTime leaseStartDate;",
        "    ..."
    ],
    highlight_lines=[(0, 0)],
    out_filename="fig34_sealed_class.png"
)

# Figure 35: Flexible Constructor Body implementation
render_code_snippet(
    "StoreUnit.java", 8,
    [
        "    // Flexible Constructor Body allows preprocessing statements before this()/super()",
        "    public StoreUnit(String unitCode) {",
        "        // Parameter normalization and validation prior to delegation",
        "        String normalizedCode = Objects.requireNonNull(unitCode).trim().toUpperCase();",
        "        this(normalizedCode, MallWing.NORTH_ATRIUM);",
        "    }"
    ],
    highlight_lines=[(3, 4)],
    out_filename="fig35_flexible_constructor.png"
)

print("All 35 figures generated successfully!")
