// Arnés aislado: reproduce el escenario de SmolVectorDBTests (vectores de 3 floats)
// contra VectorDB.cpp de SmolChat-Android af1ad0a (incluido por ruta, sin copiar).
// Simula lo que hace el JNI: copia EMBEDDING_DIM floats desde un buffer de 3.
#include "/tmp/ref141/SmolChat-Android/smolvectordb/src/main/cpp/VectorDB.cpp"
#include <cstdio>
#include <cstring>
static std::array<float, EMBEDDING_DIM> fromJniLike(const float* src) {
    std::array<float, EMBEDDING_DIM> a;
    for (int i = 0; i < EMBEDDING_DIM; ++i) a[i] = src[i];  // igual que smolvectordb.cpp:97-100
    return a;
}
int main() {
    std::printf("EMBEDDING_DIM=%d\n", EMBEDDING_DIM);
    float* e1 = new float[3]{1.0f, 0.0f, 0.0f};
    float* e2 = new float[3]{0.0f, 1.0f, 0.0f};
    float* e3 = new float[3]{0.0f, 0.0f, 1.0f};
    float* q  = new float[3]{0.8f, 0.1f, 0.1f};
    VectorDB db;
    db.insertRecord(VectorDBRecord("one", fromJniLike(e1)));
    db.insertRecord(VectorDBRecord("two", fromJniLike(e2)));
    db.insertRecord(VectorDBRecord("three", fromJniLike(e3)));
    auto r = db.nearestNeighbor(fromJniLike(q), 1);
    std::printf("top1=%s\n", r.empty() ? "(none)" : r[0].text.c_str());
    // Vector nulo: magnitud 0 -> similitud NaN
    std::array<float, EMBEDDING_DIM> zero{}; VectorDB db2;
    db2.insertRecord(VectorDBRecord("zero", zero));
    std::array<float, EMBEDDING_DIM> one{}; one[0] = 1.0f;
    auto r2 = db2.nearestNeighbor(one, 1);
    std::printf("zero-vector k=1 -> size=%zu\n", r2.size());
    return 0;
}
