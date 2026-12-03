# Teknik dayanaklar

Aşağıdaki bölümler özgün taslaktan alınmıştır. Örnek ID ve byte düzenlerinin durumu merkezi karar kaydında izlenir.

# 37. DDM Function System

DDM yalnızca VALUE değil, gerektiğinde taşınabilir davranış tanımları da saklayabilmelidir.

Fonksiyon sistemi belirli bir programlama dilinin callable yapısına bağımlı olmamalıdır.

Aşağıdaki fonksiyon kategorilerini değerlendir:

```text
UniversalFunction
IRFunction
WASMFunction
NativeFunction
ExternalFunction
ExpressionFunction
LazyFunction
RemoteFunction
FunctionRef
```

Bunların mantıksal fonksiyon tipi, implementation türü ve yürütme politikası birbirinden ayrılmalıdır.

## 37.1. Function Registry

Bir fonksiyon aşağıdaki metadata'yı taşıyabilmelidir:

```text
FUNCTION_ID
FUNCTION_NAME
FUNCTION_VERSION
PARAMETERS
RETURN_TYPE
SIGNATURE
IMPLEMENTATION_COUNT
DEPENDENCIES
CAPABILITIES
EXECUTION_POLICY
```

Bir fonksiyonun birden fazla programlama dilindeki implementasyonları saklanabilmelidir.

Örneğin:

```text
FUNCTION: add

SIGNATURE:
    a: INT
    b: INT
    return: INT

IMPLEMENTATIONS:
    DDM-IR
    C++
    Rust
    WASM
```

Runtime desteklediği ve yetkilendirildiği implementation'ı seçebilir.

Birden fazla implementation aynı mantıksal fonksiyon sözleşmesine uymalıdır.

Dil bağımlı native kodun bütün platformlarda çalışacağı varsayılmamalıdır.

## 37.2. Dependency Registry

Fonksiyonların bağımlılıkları tanımlanabilmelidir.

```text
LANGUAGE
LANGUAGE_VERSION
RUNTIME
LIBRARY
LIBRARY_VERSION
ABI
PLATFORM
ARCHITECTURE
RESOURCE_REFERENCE
CONTENT_HASH
```

Gerekirse dependency version constraints kullanılabilir.

Bağımlılıklar dosya açıldığı anda otomatik olarak internetten indirilmemeli veya çalıştırılmamalıdır.

## 37.3. FunctionRef

FunctionRef, fonksiyonun tamamını her kullanımda yeniden saklamamalıdır.

```text
FUNCTION_REF -> Function Registry entry
```

Bir RECORD field, LIST item, schema computed field veya başka bir fonksiyon FunctionRef taşıyabilir.

FunctionRef identity ve version binding kuralları kesin olarak tanımlanmalıdır.

## 37.4. Closure

Closure aşağıdaki bileşenleri taşıyabilir:

```text
FUNCTION_REFERENCE
CAPTURED_VALUES
CAPTURED_REFERENCES
CAPTURE_MODE
```

Captured environment taşınabilir DDM VALUE'larından oluşmalıdır.

Rastgele native memory pointer veya process-local state serialize edilmemelidir.

---


# 38. DDM-IR ve Runtime

DDM-IR programlama dilinden bağımsız intermediate representation olarak geliştirilmelidir.

Amaç universal function'ların farklı platformlarda aynı mantıksal kurallarla çalışmasını sağlamaktır.

Örnek:

```text
FUNCTION add(a: INT, b: INT) -> INT

LOAD_ARG 0
LOAD_ARG 1
ADD
RETURN
```

Opcode sistemi aşağıdaki kategorileri değerlendirmelidir:

```text
CONSTANT
LOAD
STORE
ARITHMETIC
COMPARISON
BOOLEAN
BITWISE
CONTROL_FLOW
CALL
RETURN
COLLECTION
RECORD
REFERENCE
CONVERSION
ERROR_HANDLING
```

Arbitrary-precision integer işlemleri runtime tarafından desteklenmelidir.

Örneğin:

```text
UINT(255) + UINT(1) = UINT(256)
```

Fiziksel genişlik otomatik olarak genişleyebilmelidir.

Runtime:

- Bytecode verification.
- Type checking.
- Stack validation veya register validation.
- Instruction budget.
- Memory budget.
- Recursion limit.
- Execution deadline.
- Capability enforcement.
- Dependency validation.
- Deterministic execution mode.
- Error handling.

sağlamalıdır.

Dosya parsing ve fonksiyon execution birbirinden ayrı aşamalar olmalıdır.

Varsayılan davranış:

```text
OPEN FILE:
    Parse only.

EXECUTE FUNCTION:
    Explicit authorization required.
```

DDM fonksiyonlarının varsayılan olarak aşağıdakilere erişimi olmamalıdır:

```text
File system
Network
Shell
Process spawning
Native library loading
Credentials
Host memory
```

İzinler açık capability modeliyle verilmeli ve runtime tarafından uygulanmalıdır.

---


# 60. Security ve güvenli binary parsing

DDM parser güvenilmeyen dosyaları açabilmelidir.

Aşağıdaki risklere karşı koruma geliştir:

```text
Integer overflow
Buffer overflow
Out-of-bounds read
Out-of-bounds write
Use-after-free
Malformed header
Invalid widths
Corrupt lengths
Invalid offsets
Overlapping sections
Invalid UTF-8
Invalid type IDs
Duplicate registry IDs
Recursive nesting attacks
Cyclic reference attacks
Decompression bombs
Excessive allocation
Hash collision denial of service
Malformed bytecode
Untrusted function execution
```

Her parser allocation öncesinde length ve resource limits kontrolü yapmalıdır.

Bir reference graph'ın döngü içermesi tek başına geçersiz değildir. Ancak traversal ve materialization algoritmaları döngüleri güvenli yönetmelidir.

Varsayılan limits:

```text
Maximum file size
Maximum logical value length
Maximum allocation
Maximum nesting depth
Maximum registry entries
Maximum decoded elements
Maximum decompression ratio
Maximum runtime instructions
Maximum function recursion
```

konfigüre edilebilir olmalıdır.

Limit aşıldığında açık ve yapılandırılmış error döndürülmelidir.

---


# 61. Error model

DDM yapılandırılmış bir hata sistemi kullanmalıdır.

Örnek kategoriler:

```text
INVALID_MAGIC
UNSUPPORTED_VERSION
UNSUPPORTED_PROFILE
UNSUPPORTED_ENCODING
INVALID_HEADER
INVALID_WIDTH
INVALID_LENGTH
TRUNCATED_INPUT
INVALID_OFFSET
TYPE_MISMATCH
SCHEMA_VIOLATION
WIDTH_OVERFLOW
REFERENCE_ERROR
CHECKSUM_MISMATCH
RESOURCE_LIMIT
UNSUPPORTED_FEATURE
EXECUTION_DENIED
TRANSACTION_CONFLICT
DATABASE_CORRUPTION
```

Error metadata mümkün olduğunda şunları içermelidir:

```text
Error code
File offset
Section ID
Field ID
Schema ID
Expected value
Actual value
Context
```

Malformed data nedeniyle undefined behavior oluşmamalıdır.

Parser hataları, recoverable database hataları ve fatal corruption hataları ayrılmalıdır.

---


# 62. Compatibility ve versioning

Aşağıdaki version kategorilerini ayrı tut:

```text
Specification version
Profile version
Schema version
Physical layout version
Encoding version
Runtime version
Database format version
```

Yeni optional özellik eski reader tarafından güvenli biçimde atlanabilmelidir.

Unknown required feature durumunda reader işlemi reddetmelidir.

Yeni Type ID bilinmiyorsa davranış specification tarafından tanımlanmalıdır.

Gerektiğinde bilinmeyen VALUE opaque bytes olarak korunabilir; ancak uygulamanın bunu doğru şekilde yorumladığı iddia edilmemelidir.

Converter bilinmeyen alanları sessizce silmemelidir.

Registry extension'lar açık framing ve length bilgisi taşımalıdır.

Reserved ID'ler amaç dışı kullanılmamalıdır.

---
