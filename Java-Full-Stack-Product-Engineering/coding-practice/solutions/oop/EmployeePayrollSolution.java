import java.math.BigDecimal;
import java.math.RoundingMode;
import java.util.List;
import java.util.Objects;

public class EmployeePayrollSolution {

    public record PaySlip(String employeeId, BigDecimal grossPay, BigDecimal taxAmount, BigDecimal netPay) {}

    public interface CompensationPolicy {
        BigDecimal calculateGrossPay();
    }

    public record FullTimePolicy(BigDecimal monthlySalary) implements CompensationPolicy {
        public FullTimePolicy {
            requireNonNegative(monthlySalary, "monthlySalary");
        }
        @Override public BigDecimal calculateGrossPay() { return money(monthlySalary); }
    }

    public record ContractorPolicy(BigDecimal hourlyRate, BigDecimal hoursWorked) implements CompensationPolicy {
        public ContractorPolicy {
            requireNonNegative(hourlyRate, "hourlyRate");
            requireNonNegative(hoursWorked, "hoursWorked");
        }
        @Override public BigDecimal calculateGrossPay() { return money(hourlyRate.multiply(hoursWorked)); }
    }

    public record InternPolicy(BigDecimal stipend) implements CompensationPolicy {
        public InternPolicy {
            requireNonNegative(stipend, "stipend");
        }
        @Override public BigDecimal calculateGrossPay() { return money(stipend); }
    }

    public interface TaxPolicy {
        BigDecimal computeTax(BigDecimal grossPay);
    }

    public static final class FlatTaxPolicy implements TaxPolicy {
        private final BigDecimal rate;
        public FlatTaxPolicy(BigDecimal rate) {
            Objects.requireNonNull(rate, "tax rate required");
            if (rate.signum() < 0 || rate.compareTo(new BigDecimal("0.60")) > 0) {
                throw new IllegalArgumentException("Tax rate must be between 0.00 and 0.60");
            }
            this.rate = rate;
        }
        @Override public BigDecimal computeTax(BigDecimal grossPay) { return money(grossPay.multiply(rate)); }
    }

    public record PayrollEmployee(String id, CompensationPolicy compensationPolicy) {
        public PayrollEmployee {
            Objects.requireNonNull(id, "id required");
            Objects.requireNonNull(compensationPolicy, "compensationPolicy required");
        }
    }

    public static final class PayrollService {
        private final TaxPolicy taxPolicy;
        public PayrollService(TaxPolicy taxPolicy) {
            this.taxPolicy = Objects.requireNonNull(taxPolicy);
        }
        public List<PaySlip> run(List<PayrollEmployee> employees) {
            return employees.stream().map(emp -> {
                BigDecimal gross = emp.compensationPolicy().calculateGrossPay();
                BigDecimal tax = taxPolicy.computeTax(gross);
                BigDecimal net = money(gross.subtract(tax));
                return new PaySlip(emp.id(), gross, tax, net);
            }).toList();
        }
    }

    private static BigDecimal money(BigDecimal val) {
        return val.setScale(2, RoundingMode.HALF_EVEN);
    }

    private static void requireNonNegative(BigDecimal val, String field) {
        Objects.requireNonNull(val, field + " required");
        if (val.signum() < 0) throw new IllegalArgumentException(field + " must be >= 0");
    }

    public static void main(String[] args) {
        PayrollService service = new PayrollService(new FlatTaxPolicy(new BigDecimal("0.10")));
        List<PaySlip> slips = service.run(List.of(
                new PayrollEmployee("E-1", new FullTimePolicy(new BigDecimal("100000"))),
                new PayrollEmployee("E-2", new ContractorPolicy(new BigDecimal("100.00"), new BigDecimal("160"))),
                new PayrollEmployee("E-3", new InternPolicy(new BigDecimal("25000")))
        ));
        if (!new BigDecimal("90000.00").equals(slips.get(0).netPay())) throw new AssertionError("E-1 failed");
        if (!new BigDecimal("14400.00").equals(slips.get(1).netPay())) throw new AssertionError("E-2 failed");
        if (!new BigDecimal("22500.00").equals(slips.get(2).netPay())) throw new AssertionError("E-3 failed");
        slips.forEach(System.out::println);
        System.out.println("EmployeePayrollSolution: ALL TESTS PASSED");
    }
}
