module bangla {
    requires app;
    provides app.api.Greeter with bangla.Greet; // I can do it
}
