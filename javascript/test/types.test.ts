import { GrailedClient } from "../src/index.js";

const client = new GrailedClient({ apiKey: "test-key" });
void client.collection({"id": 1});
void client.request("grailed-collection", {"id": 1});
const streamResponse: Promise<Response> = client.request("grailed-collection", {"id": 1}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("grailed-collection", {"id": 1}, { responseType: "stream" });
const directStream: Promise<Response> = client.collection({"id": 1}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("grailed-collection", {"id": 1}, { responseType: "text" });
const rawText: Promise<string> = client.request("grailed-collection", {"id": 1}, { responseType: "text" });
void rawText;


void client.categories();
void client.request("grailed-categories");
// @ts-expect-error The selected operation requires its documented params.
void client.collection();
