package mrgreat.modules.security.password;

/**
 * Kata Sandi
 * Copyright (c) All rights reserved.
 * Website: https://www.renren.io
 */
public class PasswordUtils {
    private static PasswordEncoder passwordEncoder = new BCryptPasswordEncoder();

    /**
 * 
     *
 * @param str 
 * @return 
     */
    public static String encode(String str) {
        return passwordEncoder.encode(str);
    }

    /**
 * Kata Sandi
     *
 * @param str Kata Sandi
 * @param password Kata Sandi
 * @return true: Berhasil false: Gagal
     */
    public static boolean matches(String str, String password) {
        return passwordEncoder.matches(str, password);
    }

    public static void main(String[] args) {
        String str = "admin";
        String password = encode(str);

        System.out.println(password);
        System.out.println(matches(str, password));
    }

}
