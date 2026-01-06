from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="History of the Universe", description="A flashy pink journey through cosmic history")

# Setup templates
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    """Main page displaying the history of the universe"""
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/api/history")
async def get_history():
    """API endpoint returning the history of the universe"""
    history = """
    The universe began approximately 13.8 billion years ago with the Big Bang, a cataclysmic explosion 
    that created space, time, matter, and energy from an infinitely dense and hot singularity. Within 
    the first fraction of a second, the universe expanded exponentially during inflation, and fundamental 
    forces separated. Over the next 380,000 years, the universe cooled enough for atoms to form, allowing 
    light to travel freely—this cosmic microwave background radiation still permeates the cosmos today. 
    Gravity pulled matter together, forming the first stars and galaxies around 400 million years after 
    the Big Bang. These early stars fused hydrogen into heavier elements, which were scattered across 
    space when massive stars exploded as supernovae. Our solar system formed about 4.6 billion years ago 
    from a cloud of gas and dust enriched by these stellar explosions. On Earth, life emerged around 3.8 
    billion years ago, evolving through countless forms to eventually produce conscious beings capable of 
    contemplating their cosmic origins. Today, the universe continues expanding at an accelerating rate, 
    driven by dark energy, while galaxies drift apart and new stars are born in stellar nurseries, 
    continuing the eternal cycle of cosmic creation and destruction.
    """
    return {"history": history.strip()}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)


