from slinn import ApiDispatcher, AsyncRequest, HttpResponse


dp = ApiDispatcher(prefix='example')


@dp.get()
async def index(request: AsyncRequest):
    await request.respond(HttpResponse, 'Привет из slinn2_example_plugin!')
