import fs from "fs";
import path from "path";

const DATA_FILE = path.join(process.cwd(), "src/data/live_data.json");

export function getCmsData() {
  try {
    if (fs.existsSync(DATA_FILE)) {
      const content = fs.readFileSync(DATA_FILE, "utf-8");
      return JSON.parse(content);
    }
  } catch (error) {
    console.error("Error reading CMS live data:", error);
  }
  return null;
}

export function saveCmsData(data: Record<string, unknown>) {
  try {
    fs.writeFileSync(DATA_FILE, JSON.stringify(data, null, 2), "utf-8");
    return true;
  } catch (error) {
    console.error("Error saving CMS live data:", error);
    return false;
  }
}
