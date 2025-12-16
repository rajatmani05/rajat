using MarutiCars.API.Services;

var builder = WebApplication.CreateBuilder(args);

builder.Services.AddSingleton<CarService>();
builder.Services.AddControllers();
builder.Services.AddEndpointsApiExplorer();
builder.Services.AddSwaggerGen();

var app = builder.Build();

app.UseSwagger();
app.UseSwaggerUI();

app.MapControllers();

app.Run();
