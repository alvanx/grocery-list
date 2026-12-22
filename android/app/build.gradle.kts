plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

// The app shows the web prototype (../prototype/aisle.html) as its whole screen.
// The prototype is only a page body, so the build adds a small HTML head in front
// of it and puts the result in the app as assets/www/index.html.
val prototype = rootProject.file("../prototype/aisle.html")
val generatedAssets = layout.buildDirectory.dir("generated/aisleAssets")

val buildPage by tasks.registering {
    inputs.file(prototype)
    inputs.file("src/main/html/head.html")
    outputs.dir(generatedAssets)
    doLast {
        val out = generatedAssets.get().file("www/index.html").asFile
        out.parentFile.mkdirs()
        out.writeText(file("src/main/html/head.html").readText() + prototype.readText() + "\n</body>\n</html>\n")
    }
}

android {
    namespace = "com.alvanx.aisle"
    compileSdk = 36

    defaultConfig {
        applicationId = "com.alvanx.aisle"
        minSdk = 26
        targetSdk = 36
        versionCode = 4
        versionName = "0.3.1"
    }

    sourceSets["main"].assets.srcDir(generatedAssets)

    buildTypes {
        release {
            isMinifyEnabled = false
        }
    }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions {
        jvmTarget = "17"
    }
}

tasks.named("preBuild") { dependsOn(buildPage) }

dependencies {
    implementation("androidx.core:core-ktx:1.13.1")
    implementation("androidx.activity:activity-ktx:1.9.3")
    implementation("androidx.webkit:webkit:1.12.1")
}
