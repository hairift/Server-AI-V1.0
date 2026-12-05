package xiaozhi.common.utils;

import static org.junit.jupiter.api.Assertions.assertEquals;

import org.junit.jupiter.api.Test;

public class AESUtilsTest {

    @Test
    public void testEncryptAndDecrypt() {
        String key = "xiaozhi1234567890";
 String plainText = "Hello, MrGreat!";

 System.out.println("Teks: " + plainText);
 System.out.println("Kunci API: " + key);

 // 
        String encrypted = AESUtils.encrypt(key, plainText);
 System.out.println("Hasil: " + encrypted);

 // 
        String decrypted = AESUtils.decrypt(key, encrypted);
 System.out.println("Hasil: " + decrypted);

 // Verifikasi
 assertEquals(plainText, decrypted, "Hasil");
 System.out.println(": " + plainText.equals(decrypted));
    }

    @Test
    public void testDifferentKeyLengths() {
        String[] keys = {
 "1234567890123456", // 16
 "123456789012345678901234", // 24
 "12345678901234567890123456789012", // 32
 "short", // Kunci API
 "verylongkeythatwillbetruncatedto32bytes" // Kunci API
        };

 String plainText = "Teks";

        for (String key : keys) {
            String encrypted = AESUtils.encrypt(key, plainText);
            String decrypted = AESUtils.decrypt(key, encrypted);
 assertEquals(plainText, decrypted, "Kunci API: " + key.length());
        }
    }

    @Test
    public void testSpecialCharacters() {
        String key = "xiaozhi1234567890";
        String[] testTexts = {
                "Hello World",
 "",
 "Hello, MrGreat!",
 ": !@#$%^&*()",
 "123",
                "Emoji: 😀🎉🚀",
 "",
                ""
        };

        for (String text : testTexts) {
            String encrypted = AESUtils.encrypt(key, text);
            String decrypted = AESUtils.decrypt(key, encrypted);
 assertEquals(text, decrypted, "Teks: " + text);
        }
    }

    @Test
    public void testCrossLanguageCompatibility() {
 // PythonHasil, Bahasa
        String key = "xiaozhi1234567890";
 String plainText = "Hello, MrGreat!";

 // PythonHasil(PythonAmbil)
 // String pythonEncrypted = "PythonAmbilHasil";
        // String decrypted = AESUtils.decrypt(key, pythonEncrypted);
 // assertEquals(plainText, decrypted, "JavaPythonHasil");

 // JavaHasilPython
        String javaEncrypted = AESUtils.encrypt(key, plainText);
 System.out.println("JavaHasilPython: " + javaEncrypted);
    }
}