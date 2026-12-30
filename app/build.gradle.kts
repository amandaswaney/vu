import java.util.Properties

plugins { id("com.android.application") }

// The signing key stays out of this public repository. Put keystore.properties next to settings.gradle.kts to sign.
val keys = Properties().apply { rootProject.file("keystore.properties").takeIf { it.exists() }?.inputStream()?.use { load(it) } }

// GitHub numbers its builds, so each one counts as newer than the last.
val build = System.getenv("BUILD")?.toInt() ?: 0

android {
    namespace = "ca.disparue.app"
    compileSdk = 36
    defaultConfig { applicationId = "ca.disparue.app"; minSdk = 30; targetSdk = 36; versionCode = 1 + build; versionName = "1.$build" }
    signingConfigs {
        if (keys.isNotEmpty()) create("own") {
            storeFile = file(keys.getProperty("file")); storePassword = keys.getProperty("pass"); keyAlias = keys.getProperty("alias"); keyPassword = keys.getProperty("pass")
        }
    }
    buildTypes { release { isMinifyEnabled = false; signingConfig = signingConfigs.findByName("own") } }
    sourceSets["main"].assets.srcDir(rootProject.file("web"))
    compileOptions { sourceCompatibility = JavaVersion.VERSION_17; targetCompatibility = JavaVersion.VERSION_17 }
    androidResources { noCompress += listOf("mp3", "webp", "woff2") }
}

dependencies { implementation("androidx.webkit:webkit:1.12.1") }
