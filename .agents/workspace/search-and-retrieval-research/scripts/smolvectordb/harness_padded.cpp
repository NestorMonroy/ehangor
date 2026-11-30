// Mismo escenario con vectores completos de EMBEDDING_DIM (relleno con ceros) y vector nulo.
#include "/tmp/ref141/SmolChat-Android/smolvectordb/src/main/cpp/VectorDB.cpp"
#include <cstdio>
#include <cmath>
static std::array<float, EMBEDDING_DIM> v3(float a, float b, float c) {
    std::array<float, EMBEDDING_DIM> x{}; x[0]=a; x[1]=b; x[2]=c; return x;
}
int main() {
    VectorDB db;
    db.insertRecord(VectorDBRecord("one", v3(1,0,0)));
    db.insertRecord(VectorDBRecord("two", v3(0,1,0)));
    db.insertRecord(VectorDBRecord("three", v3(0,0,1)));
    auto r = db.nearestNeighbor(v3(0.8f,0.1f,0.1f), 2);
    std::printf("k=2 -> %s, %s\n", r[0].text.c_str(), r[1].text.c_str());
    VectorDB db2;
    db2.insertRecord(VectorDBRecord("zero", v3(0,0,0)));
    db2.insertRecord(VectorDBRecord("x", v3(1,0,0)));
    auto r2 = db2.nearestNeighbor(v3(0,1,0), 2);
    std::printf("zero-vector present, k=2 -> size=%zu first=%s\n", r2.size(), r2[0].text.c_str());
    auto r3 = db.nearestNeighbor(v3(1,0,0), 10);
    std::printf("k=10 over 3 records -> size=%zu\n", r3.size());
    return 0;
}
