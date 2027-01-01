# JUnit 5 & Mockito (Fast, Clean Unit Tests)

```java
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.ValueSource;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;
import java.math.BigDecimal;
import java.util.Optional;
import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.Mockito.*;

@ExtendWith(MockitoExtension.class)
class TransferUnitTest {
    @Mock AccountRepository accountRepo;
    @InjectMocks TransferService service;

    @Test
    void rejectsTransferWhenSourceMissing() {
        when(accountRepo.findById(99L)).thenReturn(Optional.empty());
        assertThrows(AccountNotFoundException.class,
                () -> service.transfer(99L, 2L, new BigDecimal("100.00")));
        verify(accountRepo, never()).save(any());
    }

    @ParameterizedTest
    @ValueSource(strings = {"0.00", "-10.00"})
    void rejectsNonPositiveAmounts(String amt) {
        assertThrows(IllegalArgumentException.class,
                () -> service.transfer(1L, 2L, new BigDecimal(amt)));
    }
}
```
*(Reference JUnit 5/Mockito pattern — requires Maven test dependencies.)*
- **Anti-pattern:** Over-mocking your own value objects/records or asserting private implementation steps instead of observable behavior!
