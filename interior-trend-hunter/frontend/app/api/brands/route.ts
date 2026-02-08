import { NextResponse } from 'next/server';
import path from 'path';
import fs from 'fs';

export async function GET() {
    try {
        // Go up two levels from frontend/app/api/brands to frontend/app/api then frontend/app then frontend then interior-trend-hunter
        // actually, process.cwd() should be the root of the next app (frontend).
        // The data folder is one level up from frontend: ../data/brands.json

        const dataDir = path.join(process.cwd(), '..', 'data');
        const filePath = path.join(dataDir, 'brands.json');

        if (!fs.existsSync(filePath)) {
            return NextResponse.json({ brands: [] });
        }

        const fileContent = fs.readFileSync(filePath, 'utf-8');
        const brands = JSON.parse(fileContent);

        return NextResponse.json({ brands });
    } catch (error) {
        console.error("Error reading brands file:", error);
        return NextResponse.json({ error: 'Failed to data' }, { status: 500 });
    }
}
