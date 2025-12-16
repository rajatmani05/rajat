using MarutiCars.API.Models;

namespace MarutiCars.API.Services;

public class CarService
{
    private readonly List<Car> _cars = new()
    {
        new Car { Id = 1, Name = "Maruti Swift", Model = "ZXi", Year = 2022, Mileage = 15000, Status="OK"},
        new Car { Id = 2, Name = "Maruti Baleno", Model = "Alpha", Year = 2023, Mileage = 8000, Status="In Service"},
        new Car { Id = 3, Name = "Maruti Brezza", Model = "ZDi", Year = 2021, Mileage = 22000, Status="OK"}
    };

    public IEnumerable<Car> GetCars() => _cars;
}
