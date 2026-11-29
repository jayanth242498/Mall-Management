import java.util.Date;

public final class TenantProfile {
    private final String tenantName;
    private final Date contractSignedDate;

    public TenantProfile(String tenantName, Date contractSignedDate) {
        this.tenantName = tenantName;
        this.contractSignedDate = new Date(contractSignedDate.getTime());
    }

    public String getTenantName() {
        return tenantName;
    }

    public Date getContractSignedDate() {
        return new Date(contractSignedDate.getTime());
    }
}
