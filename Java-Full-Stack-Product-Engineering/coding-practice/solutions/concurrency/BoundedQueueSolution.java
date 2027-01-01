import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.Objects;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.locks.Condition;
import java.util.concurrent.locks.ReentrantLock;

public class BoundedQueueSolution<T> {

    private final Object[] buffer;
    private int head;
    private int tail;
    private int count;

    private final ReentrantLock lock = new ReentrantLock();
    private final Condition notFull = lock.newCondition();
    private final Condition notEmpty = lock.newCondition();

    public BoundedQueueSolution(int capacity) {
        if (capacity <= 0) throw new IllegalArgumentException("capacity must be >= 1");
        this.buffer = new Object[capacity];
    }

    public void put(T item) throws InterruptedException {
        Objects.requireNonNull(item, "item must not be null");
        lock.lockInterruptibly();
        try {
            while (count == buffer.length) {
                notFull.await();
            }
            buffer[tail] = item;
            tail = (tail + 1) % buffer.length;
            count++;
            notEmpty.signal();
        } finally {
            lock.unlock();
        }
    }

    @SuppressWarnings("unchecked")
    public T take() throws InterruptedException {
        lock.lockInterruptibly();
        try {
            while (count == 0) {
                notEmpty.await();
            }
            T item = (T) buffer[head];
            buffer[head] = null; // help GC avoid retaining taken objects
            head = (head + 1) % buffer.length;
            count--;
            notFull.signal();
            return item;
        } finally {
            lock.unlock();
        }
    }

    public int size() {
        lock.lock();
        try {
            return count;
        } finally {
            lock.unlock();
        }
    }

    public static void main(String[] args) throws InterruptedException {
        BoundedQueueSolution<Integer> queue = new BoundedQueueSolution<>(4);
        int producers = 4;
        int consumers = 4;
        int itemsPerProducer = 250;
        int total = producers * itemsPerProducer;

        List<Integer> received = Collections.synchronizedList(new ArrayList<>());
        CountDownLatch done = new CountDownLatch(producers + consumers);

        try (ExecutorService exec = Executors.newVirtualThreadPerTaskExecutor()) {
            for (int p = 0; p < producers; p++) {
                final int base = p * itemsPerProducer;
                exec.submit(() -> {
                    try {
                        for (int i = 0; i < itemsPerProducer; i++) queue.put(base + i);
                    } catch (InterruptedException e) {
                        Thread.currentThread().interrupt();
                    } finally {
                        done.countDown();
                    }
                });
            }
            for (int c = 0; c < consumers; c++) {
                exec.submit(() -> {
                    try {
                        for (int i = 0; i < itemsPerProducer; i++) received.add(queue.take());
                    } catch (InterruptedException e) {
                        Thread.currentThread().interrupt();
                    } finally {
                        done.countDown();
                    }
                });
            }
        }

        if (!done.await(5, TimeUnit.SECONDS)) throw new AssertionError("Timed out — possible deadlock!");
        if (received.size() != total) throw new AssertionError("Expected " + total + " got " + received.size());
        if (queue.size() != 0) throw new AssertionError("Queue should be empty");
        Collections.sort(received);
        for (int i = 0; i < total; i++) {
            if (received.get(i) != i) throw new AssertionError("Mismatch at " + i + ": " + received.get(i));
        }
        System.out.println("BoundedQueueSolution (1000 items, 4P/4C Virtual Threads): ALL TESTS PASSED");
    }
}
