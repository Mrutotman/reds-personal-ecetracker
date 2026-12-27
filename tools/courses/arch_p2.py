from arch_core import *

c.module(5, "Memory hierarchy and caches", "Caches", "Open notes on computer organization", r"""
Split an address into tag, index and offset
Follow hits and misses by hand
Compute the average access time
Write code that uses the cache well
""", r"""
Offset bits :: o=\log_2(\text{block size in bytes})
Number of sets :: S=\frac{\text{cache size}}{\text{block size}\times\text{ways}}
Index bits :: i=\log_2S
Tag bits :: t=\text{address bits}-i-o
Average memory access time :: AMAT=t_{hit}+m\times t_{penalty}
Two cache levels :: AMAT=t_1+m_1\left(t_2+m_2\,t_{mem}\right)
CPI with memory stalls :: CPI=CPI_{base}+a\times m\times\text{penalty}
Set of a block :: \text{set}=\left\lfloor\frac{\text{address}}{\text{block size}}\right\rfloor\bmod S
Total bits of a cache line :: \text{data}+\text{tag}+\text{valid}+\text{dirty}
""", r"""
# 5.1 Why caches?
| Level | Size | Time
| Register | 128 bytes | 0.3 ns
| L1 cache | 32 to 64 KB | 1 ns
| L2 cache | 0.25 to 2 MB | 4 ns
| L3 cache | 4 to 64 MB | 10 to 20 ns
| DRAM | 8 to 64 GB | 80 ns
| SSD | 1 TB | 100 µs
Programs use the same data again soon (**temporal locality**) and use neighbors (**spatial locality**). So a small fast memory catches most accesses.

# 5.2 Where is a block?
!cache | An address is split into tag, index and offset. | 540
@Offset bits
@Number of sets
@Index bits
@Tag bits
| Type | Ways | Remark
| Direct mapped | 1 | fast, but two blocks can fight for one place
| Set associative | 2 to 16 | usual
| Fully associative | all | small caches, TLB
ex: 32 KB, 64-byte blocks, 4 ways, 32-bit address
$ o&=6,\quad S=\frac{32768}{64(4)}=128,\quad i=7
$ t&=32-7-6=19
ans: tag 19, index 7, offset 6
@Set of a block
@Total bits of a cache line

# 5.3 Three kinds of misses
| Miss | Reason | Repair
| **Compulsory** | first use | larger blocks, prefetch
| **Capacity** | the data do not fit | larger cache, work in blocks
| **Conflict** | too many blocks for one set | more ways, other layout

# 5.4 Replace and write
**LRU** throws out the block that was not used for the longest time.
| On a write | Work | Remark
| Write-through | cache and memory at once | simple, much traffic
| Write-back | memory only when the block leaves (**dirty bit**) | usual

# 5.5 Time
@Average memory access time
where: m = miss rate ; t_{penalty} = extra time for a miss
@Two cache levels
where: m_1, m_2 = local miss rates
@CPI with memory stalls
where: a = memory accesses for each instruction, with the fetch
ex: hit 1 ns, 5% misses, penalty 80 ns
$ AMAT&=1+0.05(80)=5\ \mathrm{ns}
ans: 95% hits, and still five times slower than the cache

# 5.6 Write code for the cache
```
for (i = 0; i < N; i++)        // fast: goes along the rows
  for (j = 0; j < N; j++)
    sum += a[i][j];
```
C stores a matrix **row by row**. With the loops exchanged, each step jumps by one row and can miss every time.
- Use arrays in place of linked lists.
- Keep data together that are used together.
- Work in small blocks that fit in the cache (**blocking**).
- Measure: `perf stat -e cache-misses`.

tip: Do it like this
- Write the address in binary and draw the borders.
- Direct mapped: same index, other tag = conflict.
- Check the sum: tag + index + offset = address bits.

trap:
- KB in cache sizes is 1024 bytes.
- The number of blocks used in place of the number of sets.
- A 1% better hit rate looks small, but it can halve the misses.
""", r"""
A loop reads the same variable 1000 times. Which locality is it? :: Temporal :: Spatial :: Virtual :: None :: The same address soon again.
A loop reads an array from the first to the last element. Which locality helps? :: Spatial :: Temporal only :: None :: Conflict :: Neighbors are in the same block.
The first access to a block always misses. What is it called? :: Compulsory miss :: Capacity miss :: Conflict miss :: Page fault :: Cold miss.
Two arrays fight for the same sets of a direct-mapped cache. What helps? :: More ways, or another start address :: A smaller cache :: A slower clock :: More registers only :: Conflict misses.
Your data have 10 MB, and the cache has 1 MB. Which misses dominate in repeated runs? :: Capacity :: Compulsory :: Conflict only :: None :: They do not fit.
A matrix program gets 8 times faster when the two loops are exchanged. Why? :: The new order goes along the rows in memory :: Fewer instructions :: A higher clock :: Less overflow :: Cache blocks are used completely.
The hit rate rises from 98% to 99%. What happens to the number of misses? :: It halves :: It falls by 1% :: It doubles :: It stays :: 2% to 1%.
What does LRU replace? :: The block that was not used for the longest time :: The newest block :: A random block always :: The largest block :: Least recently used.
What does a dirty bit tell? :: The block was changed and must be written back :: The block is broken :: The block is empty :: The block is shared :: Write-back caches.
Which write method makes more memory traffic? :: Write-through :: Write-back :: Both the same :: None writes :: Each store goes to memory.
What does the valid bit tell? :: The line holds real data :: The data are correct :: The data are encrypted :: The line is new :: After power on, all are 0.
Why are linked lists slow for large data? :: The nodes are spread in memory: many misses :: They need no memory :: They are sorted :: Pointers are always wrong :: Bad spatial locality.
Which cache has no conflict misses? :: Fully associative :: Direct mapped :: 2-way :: 4-way :: Every place is possible.
Why is the L1 cache small? :: It must answer in very few cycles :: Memory is expensive only there :: Programs are small :: It needs no tags :: Speed.
Why are L1 instruction and data caches separate? :: Fetch and load can happen in the same cycle :: To save tags :: Instructions are larger :: Data are secret :: No structural hazard.
A larger block size helps at first and then hurts. Why? :: Fewer blocks fit, and unused bytes are loaded :: The tag gets longer :: The clock stops :: LRU fails :: Cache pollution.
Two threads change two different variables in the same cache block. What happens? :: The block jumps between the cores (false sharing) :: Nothing :: A page fault :: An overflow :: Put them in different blocks.
What does hardware prefetch do? :: Loads the next blocks before they are asked for :: Deletes old blocks :: Predicts branches :: Doubles the clock :: Good for regular steps.
An access with a hit time of 1 ns and a miss penalty of 100 ns: where do you begin to improve? :: The miss rate :: The hit time :: The register file :: The disk :: 5% · 100 ns = 5 ns.
Which part of the address selects the byte inside of a block? :: Offset :: Index :: Tag :: Valid :: The lowest bits.
Which part is compared to find out if it is a hit? :: Tag :: Offset :: Index :: PC :: With all ways of the set.
A program with a random access pattern over 1 GB. What do you expect? :: Almost every access misses the caches :: Almost all hit :: Only compulsory misses at the start :: No memory access :: No locality.
A microcontroller without a cache reads flash with wait states. What helps for a fast interrupt routine? :: Put the routine in RAM :: Use a larger stack :: Use recursion :: Add more comments :: Tightly coupled memory.
""")
@c.t(5)
def fld(r):
    C, B_, w = r.choice([4, 8, 16, 32, 64, 256, 512, 1024]), r.choice([16, 32, 64]), r.choice([1, 2, 4, 8]); S_ = C * 1024 // (B_ * w); assert S_ >= 8; o, i = int(math.log2(B_)), int(math.log2(S_)); t = 32 - o - i; f = lambda a: f"tag {a[0]}, index {a[1]}, offset {a[2]}"; g = int(math.log2(w)); nm = "a direct-mapped cache" if w == 1 else f"a {w}-way cache" if w != 8 else "an 8-way cache"; return Mc(r"Split a 32-bit address for ‹nm› with ‹C› KB and ‹B_›-byte blocks.", pool((t, i, o), [(t - g, i + g, o) if g else (t + 1, i - 1, o), (t + o - 2, i, 2) if o != 2 else (t, o, i), (32 - i, i, o), (t, o, i), (t - 1, i + 1, o)], f), r"\(o=\log_2‹B_›=‹o›\). There are \(\frac{‹C*1024›}{‹B_›(‹w›)}=‹S_›\) sets, so the index has ‹i› bits. The tag has \(32-‹i›-‹o›=‹t›\) bits.")
@c.t(5)
def amat(r): h, m, p = r.choice([1, 1.5, 2]), r.choice([1, 2, 3, 4, 5, 8, 10]), r.choice([50, 60, 80, 100, 120]); v = h + m / 100 * p; return N(r"A cache has a hit time of ‹h› ns and a miss rate of ‹m›%. A miss costs ‹p› ns more. Find the average access time.", v, [m / 100 * p, h + p, (1 - m / 100) * h + m / 100 * p * 2, h + m * p / 10], "ns", r"\(‹h›+‹m/100›(‹p›)\) ns. The answer is ‹ANS›.")
@c.t(5)
def amat2(r): a, m1, b, m2, M_ = 1, r.choice([4, 5, 8, 10]), r.choice([8, 10, 12]), r.choice([20, 25, 40, 50]), r.choice([100, 150, 200]); v = a + m1 / 100 * (b + m2 / 100 * M_); return N(r"L1: hit time 1 cycle, miss rate ‹m1›%. L2: ‹b› cycles, local miss rate ‹m2›%. Memory: ‹M_› cycles. Find the average access time in cycles.", v, [a + m1 / 100 * M_, a + m1 / 100 * b + m2 / 100 * M_, m1 / 100 * (b + m2 / 100 * M_), a + b + M_ * m2 / 100], "", r"\(1+‹m1/100›(‹b›+‹m2/100›(‹M_›))\). The answer is ‹ANS›.")
def sim(A, B_, S_, w):
    T_ = [[] for _ in range(S_)]; H = []
    for a in A:
        b = a // B_; s = T_[b % S_]; H.append(b in s); b in s and s.remove(b); s.append(b); len(s) > w and s.pop(0)
    return H
@c.t(5)
def hmq(r):
    B_, S_, w = r.choice([4, 8, 16]), r.choice([2, 4]), r.choice([1, 1, 2]); base = [r.randrange(0, 8 * S_) * B_ // 2 // 4 * 4 for _ in range(4)]; A = [r.choice(base) for _ in range(8)]; H = sim(A, B_, S_, w); v = sum(H); assert 1 <= v <= 6; o = sum(sim(A, B_, S_, 3 - w)); return I(r"A cache has ‹S_› sets, ‹'1 way (direct mapped)' if w == 1 else '2 ways with LRU'› and ‹B_›-byte blocks. It is empty at the start. The byte addresses are ‹', '.join(map(str,A))›. How many hits are there?", v, [o, v + 1, v - 1, 8 - v, v + 2], "", r"The block numbers are ‹', '.join(str(a//B_) for a in A)›. Hits: ‹', '.join('yes' if h else 'no' for h in H)›. The answer is ‹ANS›.".replace("‹', '.join(str(a//B_) for a in A)›", ", ".join(str(a // B_) for a in A)).replace("‹', '.join('yes' if h else 'no' for h in H)›", ", ".join("yes" if h else "no" for h in H)))
@c.t(5)
def seto(r): B_, S_ = r.choice([16, 32, 64]), r.choice([64, 128, 256]); a = r.randrange(0x1000, 0xFFFF); v = a // B_ % S_; return I(r"A cache has ‹S_› sets and ‹B_›-byte blocks. Which set (from 0) does the address 0x‹f'{a:X}'› (= ‹a›) use?", v, [a % S_, a // B_, a // B_ % (S_ // 2) if a // B_ % (S_ // 2) != v else v + 1, a // B_ // S_], "", r"The block number is \(\lfloor‹a›/‹B_›\rfloor=‹a//B_›\). \(‹a//B_›\bmod‹S_›\). The answer is ‹ANS›.")
@c.t(5)
def strd(r): B_, e = r.choice([32, 64]), r.choice([4, 8]); s = r.choice([1, 1, 2, 4]); assert B_ / e / s >= 2; n_ = B_ // (e * s); return N(r"A loop reads every ‹'' if s == 1 else {2:'second ',4:'fourth '}[s]›element of a very large array of ‹e›-byte numbers. The cache has ‹B_›-byte blocks and no prefetch. Find the miss rate.", 100 / n_, [100 / (B_ / e) if s > 1 else 50 if n_ != 2 else 100, 100, 100 / B_, 100 * (1 - 1 / n_)], r"\%", r"One block holds \(\frac{‹B_›}{‹e*s›}=‹n_›\) of the elements that you read. Only the first one misses: \(\frac{1}{‹n_›}\times100\). The answer is ‹ANS›.")
@c.t(5)
def cmem(r): b, a, m, p = r.choice([1, 1.2, 1.5]), r.choice([1.2, 1.3, 1.4]), r.choice([1, 2, 3, 5]), r.choice([50, 100, 200]); return N(r"The base CPI is ‹b›. There are ‹a› memory accesses for each instruction, ‹m›% of them miss, and a miss costs ‹p› cycles. Find the real CPI.", b + a * m / 100 * p, [b + m / 100 * p, a * m / 100 * p, b * (1 + m / 100) + a, b + a * m / 100 * p / 2], "", r"\(‹b›+‹a›(‹m/100›)(‹p›)\). The answer is ‹ANS›.")
c.cases(5, "Which kind of miss is it, or what helps: {}?", {"Compulsory miss": "the program reads a new file for the first time", "Capacity miss": "the loop goes again and again over 20 MB with an 8 MB cache", "Conflict miss": "two arrays exactly 32 KB apart are slow in a direct-mapped 32 KB cache, although both are small", "Exchange the loops": "the inner loop goes down the columns of a C matrix", "Padding between the variables": "two cores change neighbors in the same cache block"}, "The answer is: {k}.")

c.module(6, "Virtual memory", "Virtual memory", "RISC-V privileged manual; open notes on operating systems", r"""
Translate a virtual address with page tables
Explain TLB, page fault and swapping
Compute the size of page tables
Find memory errors of a program
""", r"""
Page offset :: o=\log_2(\text{page size})
Virtual page number :: VPN=\left\lfloor\frac{VA}{\text{page size}}\right\rfloor
Physical address :: PA=PPN\times\text{page size}+\text{offset}
Size of a flat page table :: \text{size}=\frac{2^{\text{VA bits}}}{\text{page size}}\times\text{entry size}
Reach of the TLB :: \text{reach}=\text{entries}\times\text{page size}
Access time with a TLB :: t=t_{TLB}+h\,t_{mem}+(1-h)(L+1)\,t_{mem}
Access time with page faults :: t=(1-p)\,t_{mem}+p\,t_{fault}
""", r"""
# 6.1 The idea
Each program gets its own large address space. The hardware (**MMU**) translates each address to the real one.
- **Protection:** program A cannot read program B.
- **Simplicity:** each program can use the same addresses.
- **More memory than RAM:** pages that nobody uses go to the disk.

# 6.2 Translation
!vm | The page number is translated. The offset stays. | 540
@Page offset
@Virtual page number
@Physical address
A normal page has **4 KB**, so the offset has 12 bits. This is the last **three hex digits**: they never change.
ex: VA 0x00403A7C, page 0x00403 is in frame 0x1F2B0
ans: PA = 0x1F2B0A7C

# 6.3 The page table entry
| Bit | Meaning
| V | valid: the page is in memory
| R, W, X | read, write, execute allowed
| U | user programs may use it
| A, D | accessed, dirty (changed)
**W and X never together:** data must not run as code.
@Size of a flat page table
For 32 bits, 4 KB pages and 4-byte entries, each program needs 4 MB. So real systems use **levels**: RISC-V Sv32 has 2 levels with 10 bits each, Sv39 has 3 levels with 9 bits each. Tables for empty areas do not exist.

# 6.4 TLB
A page table lives in memory. Without help, each access would need several more. The **TLB** is a small cache for translations.
@Reach of the TLB
@Access time with a TLB
where: h = hit rate of the TLB ; L = levels of the page table
Large pages (2 MB) make the reach much larger. After a change of the page table, the old entry must be removed (`sfence.vma`).

# 6.5 Page fault
1. The program uses a page with V = 0. The CPU jumps to the operating system.
2. Not allowed? The program is killed: **segmentation fault**.
3. Allowed? The system finds a free frame, or it throws out an old page. Dirty pages are written to the disk first.
4. It loads the page, changes the table and repeats the instruction.
@Access time with page faults
A fault from an SSD costs about 100 µs: 1000 times more than DRAM. If the working set does not fit in RAM, the computer only swaps: **thrashing**.

# 6.6 Useful tricks
- **Copy on write:** after `fork()`, both programs share pages until one of them writes.
- **mmap:** a file looks like memory.
- **Guard page** below the stack: an overflow gives a fault at once.
| Error in C | What you see
| pointer is NULL | segmentation fault at address 0
| array index far too large | segmentation fault, or silent damage
| `free()` two times | crash later, in another place
| endless recursion | stack overflow
Small microcontrollers have no MMU. They have at most an **MPU** that protects areas.

tip: Do it like this
- Cut the last three hex digits: page number and offset.
- Use tools: `valgrind`, `-fsanitize=address`.
- Look at the resident memory (RSS), not at the virtual size.

trap:
- The offset translated too.
- "Virtual memory is the swap file." It is the translation.
- A page fault is not always an error.
""", r"""
Which part of the address is **not** changed by the translation? :: The page offset :: The page number :: The tag :: All parts :: Position inside the page.
Two programs both use the address 0x10000. Do they disturb each other? :: No, each one has its own page table :: Yes, always :: Only on Sundays :: Yes, if both read :: Different frames.
What is a TLB? :: A cache for address translations :: A cache for data :: A disk area :: A register for the stack :: Translation lookaside buffer.
What happens at a page fault for a legal page? :: The system loads the page and repeats the instruction :: The program always ends :: The CPU restarts :: The page is ignored :: Demand paging.
A C program crashes with "segmentation fault". What is likely? :: It used an address that it may not use :: The disk is full :: The TLB is too large :: The CPU is too hot :: Bad pointer.
The computer has 4 GB RAM, and the programs actively use 8 GB. What do you see? :: Thrashing: the disk works all the time :: Nothing :: A faster TLB :: Overflow of integers :: More RAM helps.
Why do real systems use page tables with levels? :: A flat table would waste memory for empty areas :: They are faster for each access :: To avoid the TLB :: To have fewer pages :: Sparse address space.
How many extra memory accesses does a TLB miss need with a 3-level table? :: 3 :: 1 :: 0 :: 12 :: One for each level.
Which bit stops a program from writing to its code? :: W = 0 :: V = 0 :: D = 1 :: A = 1 :: Permission.
Why must data pages not be executable? :: An attacker could run his data as code :: They are too slow :: The TLB forbids it :: They are too large :: W^X.
What does copy on write save? :: Memory and time after `fork()` :: Registers :: Interrupts :: Cache tags :: Copies only what changes.
Large pages of 2 MB help a database. Why? :: The TLB covers much more memory :: They are encrypted :: The offset is shorter :: They need no table :: Fewer TLB misses.
What does the dirty bit of a page say? :: The page was changed and must be saved before it is thrown out :: The page has errors :: The page is free :: The page is shared :: Write back to disk.
Why does a guard page lie below the stack? :: A stack overflow gives a fault at once :: To make the stack faster :: For the TLB :: To save the ra register :: No silent damage.
Your microcontroller has no MMU. A task writes over the data of another one. What could have helped? :: An MPU, or separate checks :: A TLB :: A swap file :: A larger page :: Memory protection unit.
Which tool finds a read behind the end of an array in C? :: AddressSanitizer :: traceroute :: A profiler for time only :: The assembler :: `-fsanitize=address`.
What is the working set? :: The pages that a program uses in a short time :: All pages of the disk :: The registers :: The set of all programs :: It should fit in RAM.
The virtual size of a program is 50 GB, and RAM is 16 GB. Is this a problem? :: Not by itself: only the used pages need RAM :: Yes, it cannot start :: Yes, it always crashes :: Only for 64-bit CPUs :: Address space is cheap.
After the system changes a page table entry, what must it do? :: Remove the old entry from the TLB :: Restart :: Clear the disk :: Change the PC :: Otherwise the old translation stays.
Which replacement comes near to LRU with little work? :: Clock (second chance) with the A bit :: Random always :: FIFO without bits :: The largest page first :: One bit for each page.
What is the offset size of a 4 KB page? :: 12 bits :: 4 bits :: 10 bits :: 32 bits :: 2¹² = 4096.
Where is the page table itself? :: In main memory :: In the registers :: On the disk only :: In the ALU :: A register holds its start address.
Who changes the page tables? :: The operating system :: The user program :: The cache :: The compiler :: Privileged mode.
""")
@c.t(6)
def trn(r):
    V = r.sample(range(2, 60), 4); P_ = r.sample(range(0x10, 0x1FF), 4); i = r.randrange(4); o = r.randrange(16, 4095); t = "\n".join(f"page 0x{v:02X} -> frame 0x{p:03X}" for v, p in sorted(zip(V, P_))); f = lambda x: cd(f"0x{x:X}"); return Mc(r"Pages have 4 KB. ‹cb(t)› Translate the virtual address ‹f(V[i]*4096+o)›.", pool(P_[i] * 4096 + o, [P_[(i + 1) % 4] * 4096 + o, P_[i] * 4096 + V[i], (P_[i] + V[i]) * 4096 + o, V[i] * 4096 + o], f), r"The last three hex digits, ‹f'{o:03X}'›, are the offset. The page is 0x‹f'{V[i]:02X}'›, and its frame is 0x‹f'{P_[i]:03X}'›.")
@c.t(6)
def ptsz(r): v, p, e = r.choice([32, 32, 30, 36, 40]), r.choice([4, 4, 8, 16, 64]), r.choice([4, 8]); n_ = 2 ** v // (p * 1024); b = n_ * e; f = lambda x: f"{x // 2 ** 30} GB" if x >= 2 ** 30 else f"{x // 2 ** 20} MB" if x >= 2 ** 20 else f"{x // 1024} KB"; return Mc(r"Virtual addresses have ‹v› bits, pages have ‹p› KB, and an entry has ‹e› bytes. How large is a flat page table for one program?", pool(b, [b * 4, b // 4, n_ if n_ != b // 4 else b // 8, b * 1024 if b < 2 ** 25 else b // 1024], f), r"\(\frac{2^{‹v›}}{‹p*1024›}=‹n_›\) entries of ‹e› bytes. The size is ‹f(b)›.")
@c.t(6)
def rch(r): e, p = r.choice([32, 64, 128, 512, 1024, 1536]), r.choice([(4, "4 KB"), (2048, "2 MB")]); v = e * p[0]; f = lambda x: f"{x / 2 ** 20:g} GB" if x >= 2 ** 20 else f"{x / 1024:g} MB" if x >= 1024 else f"{x:g} KB"; return Mc(r"A TLB has ‹e› entries, and the pages have ‹p[1]›. How much memory can it cover?", pool(v, [v * 4, v / 4, e, v * 1024], f), r"‹e› times ‹p[1]› is ‹f(v)›.")
@c.t(6)
def pft(r): m, p, d_ = r.choice([50, 80, 100]), r.choice([1e-3, 1e-4, 1e-5, 1e-6]), r.choice([(100, "100 µs"), (8000, "8 ms"), (50, "50 µs")]); v = (1 - p) * m + p * d_[0] * 1e3; q = {1e-3: "1 of 1000", 1e-4: "1 of 10,000", 1e-5: "1 of 100,000", 1e-6: "1 of 1,000,000"}[p]; return E_(r"A memory access needs ‹m› ns. ‹q› accesses makes a page fault, and this costs ‹d_[1]›. Find the average access time.", v * 1e-9, [m * 1e-9, p * d_[0] * 1e-6 if p * d_[0] * 1e3 > 3 else v * 2e-9, (m + d_[0]) * 1e-9 * 3, v * 5e-9], "s", r"\((1-‹p›)(‹m›)+‹p›(‹d_[0]*1000›)\) ns. The answer is ‹ANS›.")
@c.t(6)
def tlba(r): h, L_, t, m = r.choice([.9, .95, .98, .99]), r.choice([1, 2, 3, 4]), 1, r.choice([50, 80, 100]); v = t + h * m + (1 - h) * (L_ + 1) * m; return N(r"The TLB needs 1 ns and hits ‹round(h*100)›% of the time. A memory access needs ‹m› ns. The page table has ‹L_› ‹'level' if L_ == 1 else 'levels'›. There is no data cache. Find the average access time.", v, [t + m, t + (L_ + 1) * m, v - h * m, t + h * m + (1 - h) * m * L_ * 5], "ns", r"\(1+‹h›(‹m›)+‹1-h›(‹L_+1›)(‹m›)\) ns. The answer is ‹ANS›.")
@c.t(6)
def sv32(r): a, b, o = r.randrange(1, 1023), r.randrange(1, 1023), r.randrange(1, 4095); va = a << 22 | b << 12 | o; k = r.randint(0, 2); n_ = ["first-level index (upper 10 bits)", "second-level index (next 10 bits)", "page offset"][k]; f = lambda x: str(x); return Mc(r"Sv32 splits a virtual address into 10, 10 and 12 bits. Find the ‹n_› of ‹cd(f'0x{va:08X}')›, as a decimal number.", pool([a, b, o][k], [[b, o, a][k], [o, a, b][k], va >> 16, va & 1023], f), r"\(‹gr(va)›=‹a›(2^{22})+‹b›(2^{12})+‹o›\). The answer is ‹str([a,b,o][k])›.")
def lru(A, n, fifo=False):
    M_, f = [], 0
    for x in A:
        if x in M_:
            if not fifo: M_.remove(x); M_.append(x)
        else: f += 1; M_.append(x); len(M_) > n and M_.pop(0)
    return f
@c.t(6)
def rep(r): n_ = r.choice([3, 3, 4]); A = [r.randint(1, n_ + 2) for _ in range(10)]; k = r.random() < .6; v, w = lru(A, n_, not k), lru(A, n_, k); assert len(set(A)) > n_; return I(r"A program uses the pages ‹', '.join(map(str,A))›. There are ‹n_› empty frames. How many page faults happen with ‹'LRU' if k else 'FIFO'›?", v, [w, v + 1, v - 1, len(set(A)), v + 2], "", r"The first ‹n_› different pages always fault. Then replace the page that ‹'was not used for the longest time' if k else 'came in first'›. The answer is ‹ANS›.")
c.cases(6, "What is the reason: {}?", {"TLB misses": "random access over 8 GB is slow, although the page table is in the cache", "Thrashing": "the disk light is always on, and no program goes on", "Segmentation fault": "`int *p = 0; *p = 5;`", "Stack overflow": "a recursive function has no end condition", "Copy on write": "after fork(), the memory use grows only when the child writes"}, "It is: {k}.")

c.module(7, "I/O, buses and interrupts", "I/O and interrupts", "Open notes; microcontroller reference manuals", r"""
Choose between polling, interrupts and DMA
Write a safe interrupt routine
Compute times on UART, SPI, I2C and PCIe
Explain memory-mapped registers and bus access
""", r"""
CPU load of polling :: U=\text{polls each second}\times\frac{\text{cycles}}{f}\times100
CPU load of interrupts :: U=\text{interrupts each second}\times\frac{\text{cycles}}{f}\times100
UART bytes each second :: R=\frac{\text{baud}}{\text{bits in a frame}}
SPI transfer time :: t=\frac{8N}{f_{SCK}}
I2C transfer time :: t\approx\frac{9(N+1)+2}{f_{SCL}}
Bus bandwidth :: BW=\text{width}\times f\times\text{transfers in a cycle}
Interrupt latency :: t=t_{masked}+t_{save}+t_{fetch}
Ring buffer :: \text{next}=(\text{head}+1)\bmod N
""", r"""
# 7.1 Memory-mapped I/O
A device looks like memory: its registers have addresses.
```
#define GPIO_OUT (*(volatile uint32_t *)0x60004000)
GPIO_OUT |=  (1u << 5);     // set bit 5
GPIO_OUT &= ~(1u << 5);     // clear bit 5
```
**volatile** tells the compiler: this value can change by itself. Do not remove the access. These addresses are not cached.

# 7.2 Three ways to move data
!dma | Polling, interrupt and DMA. | 540
| Method | CPU | Good for
| **Polling** | asks again and again | very fast answers, simple code
| **Interrupt** | works on something else, then reacts | rare events
| **DMA** | only starts the transfer, gets one interrupt at the end | large blocks: display, audio, disk, ADC
@CPU load of polling
@CPU load of interrupts
ex: UART 115200 baud, one interrupt of 200 cycles for each byte, CPU at 80 MHz
$ R&=\frac{115200}{10}=11\,520\ \mathrm{bytes/s}
$ U&=\frac{11\,520(200)}{80\times10^6}\times100=2.9\%
ans: 2.9%. With DMA, it is almost zero.

# 7.3 What happens at an interrupt
1. The CPU finishes the current instruction.
2. It saves the PC and turns off other interrupts.
3. It jumps to the address in the **vector table**.
4. The routine saves registers, works, and **clears the flag** of the device.
5. It restores the registers and goes back (`mret`).
@Interrupt latency

# 7.4 Rules for an interrupt routine
- **Short.** Set a flag or put the byte in a buffer. The main loop does the work.
- No `delay()`, no `printf()`, no `malloc()`.
- Shared variables are `volatile`. A value of more than one word needs protection: turn off the interrupt for the copy.
- Clear the flag, or the routine starts again at once.
@Ring buffer
!ring | Ring buffer: the interrupt writes, the main loop reads. | 420
Empty: head = tail. Full: next(head) = tail. One place stays free.

# 7.5 Serial buses
| Bus | Wires | Speed | Devices
| **UART** | TX, RX | 9600 to 1 Mbit/s | 2
| **I2C** | SDA, SCL, with pull-ups | 100, 400 kHz, 1 MHz | many, by address
| **SPI** | SCK, MOSI, MISO, one CS for each device | 1 to 80 MHz | some
| **CAN** | CAN-H, CAN-L | 1 Mbit/s | many, strong against noise
@UART bytes each second
@SPI transfer time
@I2C transfer time
where: N = number of data bytes, plus one address byte

# 7.6 Inside a PC
@Bus bandwidth
**PCI Express** has lanes with separate directions: version 4 gives about 2 GB/s for each lane, so x4 for an SSD gives 8 GB/s. If several devices want one bus, an **arbiter** decides.

tip: Do it like this
- Rare or slow event: interrupt. Large block: DMA. Very fast answer: polling.
- Toggle a pin in the routine, and look at it with an oscilloscope.
- Look in the errata of the chip.

trap:
- The interrupt flag that is not cleared.
- A 64-bit counter read while the interrupt changes it.
- I2C without pull-up resistors.
""", r"""
A button is pressed about once in a minute. The CPU has other work. What do you use? :: An interrupt :: Fast polling only :: DMA :: A larger cache :: Rare event.
A display needs 150 KB for each picture. What do you use? :: DMA :: One interrupt for each byte :: Polling with delay :: printf :: Large block.
The interrupt routine runs again and again without end. What did you forget? :: To clear the interrupt flag :: To use `volatile` :: To add a delay :: To save the PC :: The device still asks.
`while (!done);` never ends, although the interrupt sets `done = 1`. What is missing? :: `volatile` :: `static` :: `const` :: `unsigned` :: The compiler reads it only once.
Which one belongs into an interrupt routine? :: Put the byte in a buffer and return :: `delay(100)` :: `printf()` with much text :: Wait for a button :: Short.
A 32-bit time value on an 8-bit CPU is sometimes wrong when the main loop reads it. Why? :: The interrupt changes it between two byte reads :: The crystal is broken :: The type is too large :: The cache is full :: Protect the copy.
What does `reg |= (1 << 3);` do? :: Sets bit 3 :: Clears bit 3 :: Toggles bit 3 :: Reads bit 3 :: OR with a mask.
What does `reg &= ~(1 << 3);` do? :: Clears bit 3 :: Sets bit 3 :: Toggles bit 3 :: Clears all bits :: AND with the inverted mask.
What does `reg ^= (1 << 3);` do? :: Toggles bit 3 :: Sets bit 3 :: Clears bit 3 :: Shifts 3 times :: XOR.
An I2C bus reads only 0xFF from a new sensor. Both lines are always low or float. What do you check first? :: The pull-up resistors :: The CS line :: The baud rate :: The parity :: SDA and SCL are open drain.
You must connect five sensors with few wires at 100 kHz. Which bus? :: I2C :: SPI :: UART :: PCIe :: Two wires, addresses.
You must read an SD card at 20 MHz. Which bus? :: SPI :: UART :: I2C :: CAN :: Fast.
A UART shows strange characters. What do you check first? :: The baud rate on both sides :: The CS line :: The pull-ups :: The SCK :: Timing.
Which bus do cars use between control units? :: CAN :: I2C :: SPI :: USB :: Differential, with priority.
What does DMA need the CPU for? :: To set the addresses and the length, and to react at the end :: For each byte :: For nothing at all :: To make the clock :: Direct memory access.
A DMA wrote new data to memory, but the CPU reads the old ones. Why? :: The old data are still in the cache :: The DMA is too slow :: The disk is full :: The TLB is large :: Invalidate the cache.
What does the vector table hold? :: The addresses of the interrupt routines :: The registers :: The I2C addresses :: The stack :: Jump targets.
Two interrupts come at the same time. Which one runs first? :: The one with the higher priority :: The one with the longer code :: Always the UART :: Both together :: Interrupt controller.
A watchdog timer is :: a timer that resets the chip when the program hangs :: a security camera :: a DMA channel :: a bus arbiter :: Feed it in the main loop.
How do you find out how long your interrupt routine needs? :: Set a pin at the start, clear it at the end, and measure it :: Count the lines of code :: Ask the user :: Use a longer cable :: Oscilloscope or logic analyzer.
Why is a ring buffer used between an interrupt and the main loop? :: Bytes are kept until the main loop has time :: It sorts the bytes :: It encrypts :: It is slower :: Different speeds.
Which registers must an interrupt routine save? :: All that it changes :: None :: Only the PC :: Only x0 :: The interrupted code must not notice.
An SSD on PCIe 4.0 x4 is put in an x1 slot. What happens? :: It works with about a quarter of the speed :: It breaks :: Nothing changes :: It gets faster :: Lanes.
""")
@c.t(7)
def uart(r): b, n_ = r.choice([9600, 19200, 38400, 57600, 115200]), r.choice([10, 20, 50, 100, 256, 1000]); v = n_ * 10 / b; return E_(r"A UART sends ‹n_› bytes at ‹b› baud, with 8 data bits, no parity and 1 stop bit. How long does it take?", v, [n_ * 8 / b, n_ / b, v * 2, v * 1.3], "s", r"One byte needs 10 bits: \(\frac{‹n_›(10)}{‹b›}\) s. The answer is ‹ANS›.")
@c.t(7)
def spii(r): k = r.random() < .5; n_ = r.choice([2, 6, 14, 32, 512]); f = r.choice([1, 2, 4, 8, 10, 20]) if k else r.choice([.1, .4, 1]); v = 8 * n_ / (f * 1e6) if k else (9 * (n_ + 1) + 2) / (f * 1e6); assert k or n_ < 100; return E_(r"‹'SPI' if k else 'I2C'› moves ‹n_› data bytes at ‹f if f >= 1 else round(f*1000)› ‹'MHz' if f >= 1 else 'kHz'›‹'' if k else ', after one address byte'›. ‹'Find the time, without overhead.' if k else 'Each byte needs 9 clocks, plus 2 for start and stop. Find the time.'›", v, [v / 8, v * 2, 8 * n_ / (f * 1e6) if not k else 9 * n_ / (f * 1e6) * 1.5, v * 10], "s", r"\(‹r'\frac{8('+str(n_)+')}{'+sci(f*1e6)+'}' if k else r'\frac{9('+str(n_+1)+')+2}{'+sci(f*1e6)+'}'›\) s. The answer is ‹ANS›.")
@c.t(7)
def irq(r): n_, cy, f = r.choice([1000, 8000, 11520, 44100, 50000]), r.choice([50, 100, 200, 400]), r.choice([16, 80, 160, 240]); v = n_ * cy / (f * 1e6) * 100; assert v < 95; return N(r"An interrupt comes ‹cm(n_)› times each second. Its routine needs ‹cy› cycles. The CPU has ‹f› MHz. Find the CPU load.", v, [v / 10, 100 - v, v * 2, v * 8], r"\%", r"\(\frac{‹n_›(‹cy›)}{‹f›\times10^6}\times100\). The answer is ‹ANS›.")
@c.t(7)
def bitq(r):
    v, b = r.randint(20, 235), r.randint(0, 7); k = r.choice([("reg |= (1 << %d);", v | 1 << b, "OR sets the bit"), ("reg &= ~(1 << %d);", v & ~(1 << b), "AND with the inverted mask clears the bit"), ("reg ^= (1 << %d);", v ^ 1 << b, "XOR toggles the bit")]); f = lambda x: cd(f"0x{x:02X}"); W = [v | 1 << b, v & ~(1 << b), v ^ 1 << ((b + 1) % 8), v ^ b if b else v ^ 2, (v + 1) & 255, v]; return Mc(r"<code>reg</code> is ‹f(v)›. What is it after <code>‹(k[0] % b).replace('&','&amp;').replace('<','&lt;')›</code>?", pool(k[1], W, f), r"‹k[2]›: bit ‹b› has the value ‹2**b›. In binary, ‹f'{v:08b}'› becomes ‹f'{k[1]:08b}'›.")
@c.t(7)
def ringq(r):
    N_ = r.choice([8, 16, 32]); h, t = r.randrange(N_), r.randrange(N_); assert h != t; k = r.random() < .6; v = (h - t) % N_; return I(r"A ring buffer has ‹N_› places. Head (write) is ‹h›, and tail (read) is ‹t›. How many ‹'bytes wait in it' if k else 'more bytes can be written (one place stays free)'›?", v if k else N_ - 1 - v, [abs(h - t) if k else N_ - v, N_ - v if k else v, v + 1, N_ - 1 - v if k else abs(h - t), N_], "", r"\((‹h›-‹t›)\bmod‹N_›=‹v›\) bytes wait. ‹'' if k else r'\('+str(N_)+'-1-'+str(v)+r'\).'› The answer is ‹ANS›.")
@c.t(7)
def buf(r): b, n_ = r.choice([9600, 115200, 460800, 921600]), r.choice([32, 64, 128, 256]); return E_(r"A UART receives at ‹b› baud (10 bits for each byte). The buffer has room for ‹n_› bytes. How long may the main loop be busy at most?", n_ * 10 / b, [n_ / b, n_ * 8 / b, n_ * 100 / b, n_ * 20 / b], "s", r"\(\frac{‹n_›(10)}{‹b›}\) s. The answer is ‹ANS›.")
@c.t(7)
def pci(r): g, n_ = r.choice([(3, 1), (4, 2), (5, 4)]), r.choice([1, 2, 4, 8, 16]); S_ = r.choice([10, 50, 100]); v = S_ / (g[1] * n_); return N(r"PCIe ‹g[0]›.0 gives about ‹g[1]› GB/s for each lane. How long does it take to move ‹S_› GB over ‹n_› ‹'lane' if n_ == 1 else 'lanes'›?", v, [v * 8, v / 2, S_ * g[1] / n_ if g[1] > 1 else v * 3, S_ / g[1] if n_ > 1 else v * 5], "s", r"\(\frac{‹S_›}{‹g[1]›(‹n_›)}\) s. The answer is ‹ANS›.")
c.cases(7, "Which method or bus do you choose: {}?", {"DMA": "44,100 audio samples each second go to a speaker without a gap", "Interrupt": "a wheel sensor gives 20 pulses in a second while the CPU computes", "Polling": "a short wait of 2 µs until a conversion is ready", "I2C": "a temperature sensor, a clock and a small display share two wires", "SPI": "a color display needs 20 Mbit/s", "CAN": "ten control units in a noisy vehicle"}, "Use: {k}.")

c.module(8, "Parallel processors and multicore", "Multicore", "Open notes on parallel computing; RISC-V A extension", r"""
Find parallel work and compute the speedup
Explain races, locks and deadlocks
Describe cache coherence and false sharing
Choose between SIMD, threads and GPU
""", r"""
Amdahl's law for n cores :: S=\frac{1}{(1-p)+\frac{p}{n}}
Efficiency :: E=\frac{S}{n}\times100
Gustafson's law :: S=(1-p)+p\,n
Speedup with overhead :: S=\frac{t_1}{\frac{t_1}{n}+t_o}
Parallel time of tasks :: t\ge\max\left(\frac{\sum t_i}{n},\ t_{max}\right)
SIMD elements :: n=\frac{\text{register width}}{\text{element width}}
Peak performance :: F=\text{cores}\times f\times\text{operations in a cycle}
Threads for waiting work :: n=\text{cores}\left(1+\frac{t_{wait}}{t_{compute}}\right)
""", r"""
# 8.1 Kinds of parallel work
| Kind | Meaning | Example
| Instruction level | several instructions in one cycle | superscalar CPU
| **SIMD** | one instruction, many data | SSE, AVX, NEON, RISC-V V
| **Threads, multicore** | several programs or parts | 8 cores
| **GPU** | thousands of simple threads | graphics, machine learning
| **Cluster** | many computers with a network | weather, web services
@SIMD elements
@Peak performance

# 8.2 How much faster?
@Amdahl's law for n cores
where: p = part of the time that can run in parallel ; n = number of cores
@Efficiency
@Gustafson's law
Amdahl: the same problem, more cores. Gustafson: more cores, a **larger** problem in the same time.
ex: 90% parallel, 8 cores
$ S&=\frac{1}{0.1+\frac{0.9}{8}}=4.71
$ E&=\frac{4.71}{8}\times100=59\%
ans: 4.7 times faster. With endless cores, it is only 10.
@Speedup with overhead
@Parallel time of tasks
If the tasks have different lengths, give a free core the next task (**dynamic scheduling**). Longest tasks first is even better.

# 8.3 Races and locks
Two threads run `count++`. This is three steps: load, add, store.
!race | A lost update: both threads read 5. | 480
Repair: a **mutex** around the critical section, or an **atomic** instruction (`amoadd.w` in RISC-V).
```
lock(m);
count = count + 1;
unlock(m);
```
**Deadlock:** thread A holds lock 1 and waits for 2. Thread B holds 2 and waits for 1. Repair: everybody takes the locks in the **same order**.
A lock that is held for a long time makes the program serial again. Better: each thread has its own sum, and you add the sums at the end (**reduction**).

# 8.4 Cache coherence
Each core has its own cache. If core 1 writes, core 2 must not read the old value.
| State (MESI) | Meaning
| **M**odified | only here, changed
| **E**xclusive | only here, clean
| **S**hared | also in other caches, clean
| **I**nvalid | not usable
A write makes the copies in the other caches invalid. **False sharing:** two threads use different variables in the same block, and the block jumps from core to core.
Cores may also reorder memory accesses. A **fence** or a lock gives the right order.

# 8.5 GPU
A GPU is good for many equal calculations with few branches. The data must first go over the PCIe bus, so small jobs are faster on the CPU.
@Threads for waiting work
Threads that wait for the network or the disk can be many more than the cores.

tip: Do it like this
- Make the serial version right and fast first.
- Share as little as possible.
- Measure with 1, 2, 4 and 8 threads, and plot the speedup.

trap:
- A race that shows up only once in a week.
- More threads than cores for pure calculation.
- "Two threads, so two times faster."
""", r"""
Two threads run `count++` one million times each. The result is 1,340,221. What is it? :: A race condition :: An overflow :: A deadlock :: A page fault :: Lost updates.
How do you repair `count++` for many threads? :: An atomic operation or a mutex :: A longer delay :: `volatile` :: More threads :: Read, change and write together.
Does `volatile` make `count++` safe between threads? :: No :: Yes :: Only on two cores :: Only for int :: It is still three steps.
Thread A holds lock 1 and waits for lock 2. Thread B holds lock 2 and waits for lock 1. What is it? :: A deadlock :: A race :: False sharing :: A cache miss :: Circular waiting.
How do you prevent this deadlock? :: All threads take the locks in the same order :: More locks :: More cores :: A faster clock :: No circle.
50% of a program is parallel. What is the largest possible speedup? :: 2 :: 50 :: 8 :: No limit :: 1/(1 − 0.5).
Four threads write to `sum[0]`, `sum[1]`, `sum[2]`, `sum[3]` and are slower than one. Why? :: False sharing :: A deadlock :: An overflow :: The TLB :: All four are in one cache block.
What does SIMD do? :: One instruction works on many data :: Many instructions on one datum :: One core runs two programs :: It saves power only :: Vector.
A 256-bit register holds how many `float` numbers? :: 8 :: 4 :: 16 :: 32 :: 256/32.
Which work fits a GPU best? :: The same calculation for millions of pixels :: A program with many different branches :: A single long chain of steps :: Reading a keyboard :: Data parallel.
A job of 0.1 ms takes longer on the GPU than on the CPU. Why? :: The transfer over the bus and the start cost more :: The GPU is broken :: GPUs cannot add :: The clock is negative :: Overhead.
What does the state "Invalid" in MESI mean? :: The copy must not be used :: The value is negative :: The block is locked :: The block was never used :: Another core wrote.
Core 1 writes a block that is Shared in core 2. What happens in core 2? :: Its copy becomes Invalid :: Nothing :: Its copy becomes Modified :: The core stops :: Coherence.
Tasks need 8, 1, 1, 1, 1 seconds on 4 cores. What is the shortest total time? :: 8 s :: 3 s :: 12 s :: 2 s :: The longest task is the limit.
Which scheduling is good for tasks with very different lengths? :: Dynamic: a free core takes the next task :: Static, equal numbers :: All on one core :: Alphabetic :: Load balance.
How many threads do you start for pure calculation on 8 cores? :: About 8 :: 1000 :: 1 :: 80 :: More only switch.
A web server waits 90% of the time for a database. How many threads are good on 4 cores? :: Many more than 4, about 40 :: Exactly 4 :: 1 :: 2 :: Waiting threads need no core.
What is a reduction in parallel code? :: Each thread has an own sum, and the sums are added at the end :: Fewer cores :: A shorter program :: A lower clock :: Little sharing.
Why is a very large critical section bad? :: The threads wait: the program becomes serial :: It needs more memory :: It causes overflow :: It is not allowed :: Amdahl.
A bug appears only in the release build and only sometimes. The program has threads. What do you suspect? :: A race condition :: A syntax error :: A missing file always :: A wrong font :: Timing. Use a thread sanitizer.
What is hyper-threading (SMT)? :: One core runs two threads and shares its parts :: Two cores with one clock :: A faster cache :: A GPU mode :: It uses waiting time.
Which law says that a larger problem can use more cores well? :: Gustafson :: Amdahl :: Moore :: Ohm :: Scaled speedup.
A message goes from thread A to B with a flag. B sees the flag but old data. What is missing? :: A memory fence (or lock) :: A larger stack :: More RAM :: A second flag :: Order of memory accesses.
""")
@c.t(8)
def amn(r): p, n_ = r.choice([.5, .6, .75, .8, .9, .95, .99]), r.choice([2, 4, 8, 16, 32, 64]); k = r.random() < .6; S_ = 1 / (1 - p + p / n_); return N(r"‹round(p*100)›% of a program can run in parallel. It runs on ‹n_› cores. Find the ‹'speedup' if k else 'efficiency'›.", S_ if k else S_ / n_ * 100, [n_, p * n_, 1 / (1 - p), 1 - p + p * n_] if k else [p * 100, S_ * 10, 100 / n_, (1 - p + p * n_) / n_ * 100], "" if k else r"\%", r"\[S=\frac{1}{‹1-p›+\frac{‹p›}{‹n_›}}=‹S_›\] ‹'' if k else r'\(\frac{'+sci(S_)+'}{'+str(n_)+r'}\times100\).'› The answer is ‹ANS›.")
@c.t(8)
def gus(r): p, n_ = r.choice([.8, .9, .95, .99]), r.choice([8, 16, 32, 64, 100]); return N(r"A program spends ‹round(p*100)›% of its time on ‹n_› cores in the parallel part. Find the scaled speedup (Gustafson).", 1 - p + p * n_, [1 / (1 - p + p / n_), n_, p * n_ - 1, n_ / 2], "", r"\(‹1-p›+‹p›(‹n_›)\). The answer is ‹ANS›.")
@c.t(8)
def ovh(r): t, n_, o = r.choice([10, 20, 60, 100, 200]), r.choice([4, 8, 10, 16]), r.choice([1, 2, 4, 5]); return N(r"A job needs ‹t› s on one core. It can be split completely over ‹n_› cores, but start and communication cost ‹o› s. Find the speedup.", t / (t / n_ + o), [n_, t / (t / n_), (t + o) / (t / n_), t / (t + o) * n_ * .5], "", r"\(\frac{‹t›}{\frac{‹t›}{‹n_›}+‹o›}\). The answer is ‹ANS›.")
@c.t(8)
def smd(r): w, e = r.choice([128, 256, 512]), r.choice([(8, "8-bit integers"), (16, "16-bit integers"), (32, "floats"), (64, "doubles")]); n_ = r.choice([1000, 4096, 10000, 65536]); k = w // e[0]; q = r.random() < .5; v = k if q else math.ceil(n_ / k); return I(r"‹f'How many {e[1]} fit in a SIMD register with {w} bits?' if q else f'You add two arrays with {n_:,} {e[1]}. The SIMD register has {w} bits. How many add instructions do you need?'›", v, [v * 2, v // 2, v * 4, n_ if not q else e[0]], "", r"\(\frac{‹w›}{‹e[0]›}=‹k›\) elements in one register. ‹'' if q else r'\('+str(n_)+'/'+str(k)+r'\), rounded up.'› The answer is ‹ANS›.")
@c.t(8)
def sch(r):
    n_ = r.choice([2, 3]); T_ = [r.randint(1, 9) for _ in range(r.choice([5, 6]))]
    def go(L_):
        C = [0] * n_
        for t in L_: i = C.index(min(C)); C[i] += t
        return max(C)
    a, b = go(T_), go(sorted(T_, reverse=True)); k = r.random() < .5; v = a if k else b; return I(r"Tasks need ‹', '.join(map(str,T_))› s. A free core always takes the next task ‹'in this order' if k else 'from the list sorted from long to short'›. There are ‹n_› cores. When is the last task finished?", v, [b if k else a, math.ceil(sum(T_) / n_), sum(T_), v + 1, v + 2], "s", r"Give each task to the core that is free first. The answer is ‹ANS›.")
@c.t(8)
def peak(r): n_, f, o = r.choice([4, 6, 8, 16, 64]), r.choice([2, 2.5, 3, 4]), r.choice([8, 16, 32]); return N(r"A processor has ‹n_› cores at ‹f› GHz. Each core does ‹o› floating-point operations in a cycle. Find the peak performance.", n_ * f * o, [n_ * f, f * o, n_ * o / f, n_ * f * o / 8], "GFLOPS", r"\(‹n_›(‹f›)(‹o›)\) GFLOPS. The answer is ‹ANS›.")
@c.t(8)
def thr(r): c_, w, x = r.choice([2, 4, 8, 16]), r.choice([10, 20, 45, 90]), r.choice([2, 5, 10]); return I(r"A request computes for ‹x› ms and waits ‹w› ms for the database. The server has ‹c_› cores. How many threads keep the cores busy?", round(c_ * (1 + w / x)), [c_, round(c_ * w / x), 2 * c_, round(1 + w / x)], "", r"\(‹c_›\left(1+\frac{‹w›}{‹x›}\right)\). The answer is ‹ANS›.")
@c.t(8)
def racq(r):
    v, a, b = r.choice([5, 10, 20, 100]), r.randint(1, 4), r.randint(5, 9); k = r.randint(0, 2); T_ = ["A: load  x\nB: load  x\nA: add   %d\nA: store x\nB: add   %d\nB: store x", "A: load  x\nB: load  x\nB: add   %d\nB: store x\nA: add   %d\nA: store x", "A: load  x\nA: add   %d\nA: store x\nB: load  x\nB: add   %d\nB: store x"][k]; t = T_ % ((b, a) if k == 1 else (a, b)); z = [v + b, v + a, v + a + b][k]; return Mc(r"x is ‹v›. Thread A adds ‹a›, and thread B adds ‹b›. The steps happen in this order: ‹cb(t)› What is x at the end?", [str(y) for y in pool(z, [v + a + b, v + a, v + b, v, v + a + b + 1], int)], r"‹'B loads after A has stored, so both additions count.' if k == 2 else 'Both threads loaded the old value. The last store wins, and one update is lost.'›")
c.cases(8, "What is the problem or the solution: {}?", {"Race condition": "the bank balance is sometimes wrong when two payments come at the same moment", "Deadlock": "the program stops, uses 0% CPU, and two threads wait for each other", "False sharing": "the threads use different counters side by side in memory, and it gets slower with more cores", "SIMD": "one instruction adds 8 pixels", "Load balancing": "seven cores are idle, and one core still works on the largest task"}, "It is: {k}.")
