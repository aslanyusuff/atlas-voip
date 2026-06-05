using Microsoft.AspNetCore.Mvc;
using ChatApi.Models;

namespace ChatApi.Controllers;

[ApiController]
[Route("api/[controller]")]
public class ChatController : ControllerBase
{
    [HttpPost]
    public IActionResult Post([FromBody] ChatRequest request)
    {
        if (string.IsNullOrWhiteSpace(request.Message))
        {
            return BadRequest(new { error = "Message boş olamaz" });
        }

        var response = new ChatResponse
        {
            Response = "Merhaba, size nasıl yardımcı olabilirim?"
        };

        return Ok(response);
    }
}