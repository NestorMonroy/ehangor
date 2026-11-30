/* Stub de experimento (ehangor 1.4.2, fuera del repositorio): sustituye el log de Android por stderr. */
#pragma once
#include <stdio.h>
#define ANDROID_LOG_INFO 4
#define ANDROID_LOG_ERROR 6
#define __android_log_print(prio, tag, ...) (fprintf(stderr, "[%d] %s ", prio, tag), fprintf(stderr, __VA_ARGS__), fprintf(stderr, "\n"))
