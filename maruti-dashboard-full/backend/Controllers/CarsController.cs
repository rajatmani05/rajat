using Microsoft.AspNetCore.Mvc;
using MarutiCars.API.Services;

namespace MarutiCars.API.Controllers;

[ApiController]
[Route("api/[controller]")]
public class CarsController : ControllerBase
{
    private readonly CarService _service;

    public CarsController(CarService service)
    {
        _service = service;
    }

    [HttpGet]
    public IActionResult GetCars() => Ok(_service.GetCars());
}
