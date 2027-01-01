# Authentication, `AuthenticationManager`, `UserDetailsService` & BCrypt

## 1. Login Verification Pipeline
1. Controller receives `LoginRequest(email, password)`.
2. Calls `authenticationManager.authenticate(new UsernamePasswordAuthenticationToken(email, password))`.
3. `ProviderManager` selects **`DaoAuthenticationProvider`**.
4. Calls **`UserDetailsService.loadUserByUsername(email)`** → returns `UserDetails` (hashed password, enabled/locked flags, granted authorities).
5. Calls **`PasswordEncoder.matches(rawPassword, encodedHash)`** using **BCrypt** (or Argon2id — preferred for new greenfield systems!).
6. On mismatch → throws `BadCredentialsException` (**return generic `"Invalid credentials"`**, never reveal whether email exists → prevents user enumeration!).

## 2. Password Hashing Rules
- **Never** encrypt passwords reversibly (AES) or hash with MD5/SHA-1/plain SHA-256 (GPU brute-forceable in seconds!).
- **BCrypt** embeds a **unique random salt** and configurable **work factor (cost 10–12)**, intentionally slowing brute force.
- **Note:** BCrypt silently truncates passwords beyond **72 UTF-8 bytes** — enforce reasonable input bounds or use **Argon2id** (`Argon2PasswordEncoder`).
