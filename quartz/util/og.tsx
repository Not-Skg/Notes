import { promises as fs } from "fs"
import { FontWeight, SatoriOptions } from "satori/wasm"
import { GlobalConfiguration } from "../cfg"
import { QuartzPluginData } from "../plugins/vfile"
import { JSXInternal } from "preact/src/jsx"
import { FontSpecification, getFontSpecificationName, ThemeKey } from "./theme"
import path from "path"
import { QUARTZ } from "./path"
import { formatDate, getDate } from "../components/Date"
import readingTime from "reading-time"
import { i18n } from "../i18n"
import { styleText } from "util"
import sharp from "sharp"

const defaultHeaderWeight = [700]
const defaultBodyWeight = [400]

export async function getSatoriFonts(headerFont: FontSpecification, bodyFont: FontSpecification) {
  // Get all weights for header and body fonts
  const headerWeights: FontWeight[] = (
    typeof headerFont === "string"
      ? defaultHeaderWeight
      : (headerFont.weights ?? defaultHeaderWeight)
  ) as FontWeight[]
  const bodyWeights: FontWeight[] = (
    typeof bodyFont === "string" ? defaultBodyWeight : (bodyFont.weights ?? defaultBodyWeight)
  ) as FontWeight[]

  const headerFontName = typeof headerFont === "string" ? headerFont : headerFont.name
  const bodyFontName = typeof bodyFont === "string" ? bodyFont : bodyFont.name

  // Fetch fonts for all weights and convert to satori format in one go
  const headerFontPromises = headerWeights.map(async (weight) => {
    const data = await fetchTtf(headerFontName, weight)
    if (!data) return null
    return {
      name: headerFontName,
      data,
      weight,
      style: "normal" as const,
    }
  })

  const bodyFontPromises = bodyWeights.map(async (weight) => {
    const data = await fetchTtf(bodyFontName, weight)
    if (!data) return null
    return {
      name: bodyFontName,
      data,
      weight,
      style: "normal" as const,
    }
  })

  const [headerFonts, bodyFonts] = await Promise.all([
    Promise.all(headerFontPromises),
    Promise.all(bodyFontPromises),
  ])

  // Filter out any failed fetches and combine header and body fonts
  const fonts: SatoriOptions["fonts"] = [
    ...headerFonts.filter((font): font is NonNullable<typeof font> => font !== null),
    ...bodyFonts.filter((font): font is NonNullable<typeof font> => font !== null),
  ]

  return fonts
}

/**
 * Get the `.ttf` file of a google font
 * @param fontName name of google font
 * @param weight what font weight to fetch font
 * @returns `.ttf` file of google font
 */
export async function fetchTtf(
  rawFontName: string,
  weight: FontWeight,
): Promise<Buffer<ArrayBufferLike> | undefined> {
  const fontName = rawFontName.replaceAll(" ", "+")
  const cacheKey = `${fontName}-${weight}`
  const cacheDir = path.join(QUARTZ, ".quartz-cache", "fonts")
  const cachePath = path.join(cacheDir, cacheKey)

  // Check if font exists in cache
  try {
    await fs.access(cachePath)
    return fs.readFile(cachePath)
  } catch (error) {
    // ignore errors and fetch font
  }

  // Get css file from google fonts
  const cssResponse = await fetch(
    `https://fonts.googleapis.com/css2?family=${fontName}:wght@${weight}`,
  )
  const css = await cssResponse.text()

  // Extract .ttf url from css file
  const urlRegex = /url\((https:\/\/fonts.gstatic.com\/s\/.*?.ttf)\)/g
  const match = urlRegex.exec(css)

  if (!match) {
    console.log(
      styleText(
        "yellow",
        `\nWarning: Failed to fetch font ${rawFontName} with weight ${weight}, got ${cssResponse.statusText}`,
      ),
    )
    return
  }

  // fontData is an ArrayBuffer containing the .ttf file data
  const fontResponse = await fetch(match[1])
  const fontData = Buffer.from(await fontResponse.arrayBuffer())
  await fs.mkdir(cacheDir, { recursive: true })
  await fs.writeFile(cachePath, fontData)

  return fontData
}

// ---------------------------------------------------------------------------
// Section accents: pages under "Notes/" (CTF writeups) use the theme's own
// secondary/tertiary colors (the warm rust already configured in
// quartz.config.ts). Anything outside "Notes/" (e.g. Toolbox) gets an
// alternate accent instead, so the two kinds of content read as visually
// distinct at a glance. Add more entries here if a third section ever needs
// its own accent — nothing else needs to change.
// ---------------------------------------------------------------------------
export type AccentPalette = { secondary: string; tertiary: string }

const SECTION_ACCENTS: Record<string, AccentPalette> = {
  Toolbox: { secondary: "#3d6a82", tertiary: "#9cc1d1" },
}

export function getAccent(
  relativePath: string | undefined,
  cfg: GlobalConfiguration,
  colorScheme: ThemeKey,
): AccentPalette {
  const theme = cfg.theme.colors[colorScheme]
  const themeDefault: AccentPalette = { secondary: theme.secondary, tertiary: theme.tertiary }
  if (!relativePath) return themeDefault
  const topFolder = relativePath.split("/")[0]
  return SECTION_ACCENTS[topFolder] ?? themeDefault
}

// ---------------------------------------------------------------------------
// Kicker: a short breadcrumb shown above the title (e.g. "UK OSINT ·
// OPERATION SERPIENTE", or just "TOOLBOX"), replacing the old duplicated
// description paragraph. Derived purely from the file's folder path, so it
// needs no frontmatter and stays correct automatically as pages move/are
// added. The top-level "Notes" segment itself is never shown.
// ---------------------------------------------------------------------------
export function getKicker(relativePath: string | undefined): string | undefined {
  if (!relativePath) return undefined
  const segments = relativePath.split("/")
  segments.pop() // drop the filename
  if (segments[0] === "Notes") segments.shift()
  if (segments.length === 0) return undefined
  return segments.join(" · ").toUpperCase()
}

// ---------------------------------------------------------------------------
// Title sizing: more than one breakpoint so a mid-length title like
// "TraceLabs Search Party" (22 chars) doesn't sit at full size and run into
// the card's edge, while short titles still get the biggest, most legible
// size.
// ---------------------------------------------------------------------------
export function titleFontSize(len: number): number {
  if (len <= 20) return 96
  if (len <= 32) return 84
  if (len <= 44) return 72
  return 64
}

// ---------------------------------------------------------------------------
// Watermark resolution (runs at build time, before satori rendering, since it
// needs filesystem access the JSX-producing `imageStructure` doesn't have).
// Three tiers, checked in order:
//   1. an explicit cover image for this page/series, opt-in via a `cover:`
//      frontmatter field (manual, one-time per series — this is the one part
//      of the design that still needs a human to pick and crop an image)
//   2. the logo of the CTF platform hosting this series, if the series'
//      top-level folder name matches one of the platforms listed in "Mes
//      plateformes" (fully automatic — no extra work needed per series)
//   3. nothing: the caller falls back to the generic site icon
// ---------------------------------------------------------------------------
export type WatermarkInfo = {
  src: string
  width: number
  height: number
  opacity: number
  round: boolean
  tier: "cover" | "badge"
}

// Recurring platforms (from "Mes plateformes" / PlatformProfiles.tsx),
// matched against the series' top-level folder name.
const PLATFORM_LOGOS: Record<string, string> = {
  ukosint: "uko.png",
  tryhackme: "tryhackme.png",
  osint4fun: "osint4fun.png",
  oscarzulu: "oscar_zulu.png",
  osintfr: "osintfr.png",
  isfred: "isfred.png",
  osintopia: "osintopia.png",
  youareplayer: "yap.png",
  osintindustries: "osint_industries.png",
  osintnewsletter: "onl.png",
}

// One-off CTF events (from the "🏆 CTF & Investigations OSINT" section of
// the activity journal / heatmap.js's `ctfResults`), also matched against
// the series' top-level folder name. Kept in sync by hand with heatmap.js —
// add an entry here whenever a new event gets its own Logo_CTF badge.
const CTF_EVENT_LOGOS: Record<string, string> = {
  "404ctf": "L_404.png",
  "maltegoqualifierb": "M_Q.png",
  "percelefrontnumeriquev2": "L_PLF.png",
  "opérationculot": "L_OPC.png",
  "deepthreats": "L_DT.png",
  "l'appeldelaforêt": "L_AF.png",
  "lecairenidd'espions": "L_LCS.png",
  "medileak3": "L_M3.png",
  "bleuetdefrancev5": "L_BV5.png",
  "bellatrixorion26": "L_BO.png",
}

function normalizePlatformKey(name: string): string {
  return name.toLowerCase().replace(/[\s_-]/g, "")
}

const MIME_BY_EXT: Record<string, string> = {
  png: "image/png",
  webp: "image/webp",
  jpg: "image/jpeg",
  jpeg: "image/jpeg",
}

function toDataUri(buf: Buffer, filename: string): string {
  const ext = filename.split(".").pop()?.toLowerCase() ?? "png"
  const mime = MIME_BY_EXT[ext] ?? "image/png"
  return `data:${mime};base64,${buf.toString("base64")}`
}

const COVER_BASENAME = "_cover"

export async function resolveWatermark(
  contentDir: string,
  fileData: QuartzPluginData,
): Promise<WatermarkInfo | undefined> {
  const relativePath = fileData.relativePath as string | undefined

  // Tier 1a: explicit cover for this exact page, opt-in via frontmatter —
  // use this for a one-off page (e.g. a single Toolbox page) that shouldn't
  // share a cover with its siblings.
  const coverField = fileData.frontmatter?.cover as string | undefined
  if (coverField && relativePath) {
    try {
      const dir = path.dirname(path.join(contentDir, relativePath))
      const buf = await fs.readFile(path.join(dir, coverField))
      return {
        src: toDataUri(buf, coverField),
        width: 620,
        height: 480,
        opacity: 0.4,
        round: false,
        tier: "cover",
      }
    } catch (err) {
      console.warn(
        styleText(
          "yellow",
          `\nWarning: cover "${coverField}" referenced by ${relativePath} could not be read`,
        ),
      )
    }
  }

  // Tier 1b: no frontmatter override — a "_cover.*" file sitting directly in
  // this page's own folder is picked up automatically, with no frontmatter
  // at all. This is the convenient path for a whole series (e.g. every
  // challenge under "Notes/Medileak 3/" shares one "_cover.png" dropped
  // once in that folder).
  if (relativePath) {
    const dir = path.dirname(path.join(contentDir, relativePath))
    for (const ext of ["png", "webp", "jpg", "jpeg"]) {
      const name = `${COVER_BASENAME}.${ext}`
      try {
        const buf = await fs.readFile(path.join(dir, name))
        return {
          src: toDataUri(buf, name),
          width: 620,
          height: 480,
          opacity: 0.4,
          round: false,
          tier: "cover",
        }
      } catch {
        // try the next extension
      }
    }
  }

  // Tiers 2 & 3 both resolve to a small square-ish badge (CTF event logo,
  // then recurring platform logo), displayed the same way.
  const loadBadge = async (folder: string, file: string): Promise<WatermarkInfo | undefined> => {
    try {
      const buf = await fs.readFile(path.join(contentDir, folder, file))
      const meta = await sharp(buf).metadata()
      const w = meta.width ?? 1
      const h = meta.height ?? 1
      const longSide = 220
      const scale = longSide / Math.max(w, h)
      const ratio = w / h
      return {
        src: toDataUri(buf, file),
        width: Math.round(w * scale),
        height: Math.round(h * scale),
        opacity: 0.14,
        round: ratio > 0.85 && ratio < 1.15,
        tier: "badge",
      }
    } catch (err) {
      console.warn(styleText("yellow", `\nWarning: badge "${folder}/${file}" could not be read`))
      return undefined
    }
  }

  if (relativePath) {
    const segments = relativePath.split("/")
    segments.pop() // drop the filename
    if (segments[0] === "Notes") segments.shift()
    const seriesRoot = segments[0]
    const key = seriesRoot ? normalizePlatformKey(seriesRoot) : undefined

    // Tier 2: logo of the specific CTF event, if this series has one
    const ctfLogoFile = key ? CTF_EVENT_LOGOS[key] : undefined
    if (ctfLogoFile) {
      const badge = await loadBadge("Logo_CTF", ctfLogoFile)
      if (badge) return badge
    }

    // Tier 3: logo of the recurring platform hosting this series
    const platformLogoFile = key ? PLATFORM_LOGOS[key] : undefined
    if (platformLogoFile) {
      const badge = await loadBadge("Logo", platformLogoFile)
      if (badge) return badge
    }
  }

  // Tier 4: no match — caller falls back to the generic site icon
  return undefined
}

export type SocialImageOptions = {
  /**
   * What color scheme to use for image generation (uses colors from config theme)
   */
  colorScheme: ThemeKey
  /**
   * Height to generate image with in pixels (should be around 630px)
   */
  height: number
  /**
   * Width to generate image with in pixels (should be around 1200px)
   */
  width: number
  /**
   * Whether to use the auto generated image for the root path ("/", when set to false) or the default og image (when set to true).
   */
  excludeRoot: boolean
  /**
   * JSX to use for generating image. See satori docs for more info (https://github.com/vercel/satori)
   */
  imageStructure: (
    options: ImageOptions & {
      userOpts: UserOpts
      iconBase64?: string
    },
  ) => JSXInternal.Element
}

export type UserOpts = Omit<SocialImageOptions, "imageStructure">

export type ImageOptions = {
  /**
   * what title to use as header in image
   */
  title: string
  /**
   * what description to use as body in image
   */
  description: string
  /**
   * header + body font to be used when generating satori image (as promise to work around sync in component)
   */
  fonts: SatoriOptions["fonts"]
  /**
   * `GlobalConfiguration` of quartz (used for theme/typography)
   */
  cfg: GlobalConfiguration
  /**
   * full file data of current page
   */
  fileData: QuartzPluginData
  /**
   * resolved cover/platform-logo watermark for this page, if any (see
   * `resolveWatermark`). Falls back to the generic site icon when undefined.
   */
  watermark?: WatermarkInfo
}

// Tags are intentionally NOT part of this tree: satori (both the pinned
// 0.19.1 and newer releases) silently drops the last child of a
// justifyContent:"space-between" flex row once it sits inside this many
// nested, padded ancestors. Rendering the tag pills as their own satori
// document and compositing them onto this card with sharp (see
// renderTagsSvg + ogImage.tsx) sidesteps the bug entirely.
export const defaultImage: SocialImageOptions["imageStructure"] = ({
  cfg,
  userOpts,
  title,
  fileData,
  iconBase64,
  watermark,
}) => {
  const { colorScheme } = userOpts
  const theme = cfg.theme.colors[colorScheme]
  const bodyFont = getFontSpecificationName(cfg.theme.typography.body)
  const headerFont = getFontSpecificationName(cfg.theme.typography.header)

  const relativePath = fileData.relativePath as string | undefined
  const accent = getAccent(relativePath, cfg, colorScheme)
  const kicker = getKicker(relativePath)

  // Format date if available
  const rawDate = getDate(cfg, fileData)
  const date = rawDate ? formatDate(rawDate, cfg.locale) : null

  // Calculate reading time
  const { minutes } = readingTime(fileData.text ?? "")
  const readingTimeText = i18n(cfg.locale).components.contentMeta.readingTime({
    minutes: Math.ceil(minutes),
  })

  const wm =
    watermark ??
    (iconBase64
      ? ({
          src: iconBase64,
          width: 260,
          height: 260,
          opacity: 0.05,
          round: true,
          tier: "badge",
        } as const)
      : undefined)

  return (
    <div
      style={{
        display: "flex",
        flexDirection: "column",
        position: "relative",
        height: "100%",
        width: "100%",
        backgroundColor: theme.light,
        fontFamily: bodyFont,
      }}
    >
      {/* left accent bar */}
      <div
        style={{
          display: "flex",
          position: "absolute",
          top: 0,
          left: 0,
          width: 14,
          height: "100%",
          backgroundColor: accent.secondary,
        }}
      />

      {/* watermark: a series cover (flush to the corner), a platform logo, or
          the generic site icon (both inset, so they never sit under the tag
          pills composited on afterwards) */}
      {wm && (
        <img
          src={wm.src}
          width={wm.width}
          height={wm.height}
          style={{
            position: "absolute",
            right: wm.tier === "cover" ? 0 : 20,
            bottom: wm.tier === "cover" ? 0 : 140,
            opacity: wm.opacity,
            ...(wm.round ? { borderRadius: "50%" } : {}),
          }}
        />
      )}

      {/* content column */}
      <div
        style={{
          display: "flex",
          flexDirection: "column",
          height: "100%",
          width: "100%",
          padding: "4rem 5rem 3.5rem 5rem",
        }}
      >
        {/* header: icon + domain */}
        <div style={{ display: "flex", alignItems: "center", gap: "0.9rem" }}>
          {iconBase64 && (
            <img
              src={iconBase64}
              width={44}
              height={44}
              style={{ borderRadius: "50%" }}
            />
          )}
          <div
            style={{
              display: "flex",
              fontSize: 26,
              color: theme.gray,
              fontFamily: bodyFont,
              letterSpacing: "0.02em",
            }}
          >
            {cfg.baseUrl}
          </div>
        </div>

        {/* kicker: series/category breadcrumb, replaces the old duplicated
            description paragraph */}
        {kicker && (
          <div
            style={{
              display: "flex",
              marginTop: "2.2rem",
              fontSize: 28,
              fontWeight: 600,
              color: accent.secondary,
              fontFamily: bodyFont,
              textTransform: "uppercase",
              letterSpacing: "0.06em",
            }}
          >
            {kicker}
          </div>
        )}

        {/* hero title */}
        <div
          style={{
            display: "flex",
            flex: 1,
            alignItems: "center",
            marginTop: kicker ? "0.6rem" : "2.2rem",
          }}
        >
          <h1
            style={{
              margin: 0,
              fontSize: titleFontSize(title.length),
              fontFamily: headerFont,
              fontWeight: 700,
              color: theme.dark,
              lineHeight: 1.08,
              display: "-webkit-box",
              WebkitBoxOrient: "vertical",
              WebkitLineClamp: 2,
              overflow: "hidden",
            }}
          >
            {title}
          </h1>
        </div>

        {/* footer: date + reading time (tag pills are composited on
            separately — see renderTagsSvg in ogImage.tsx) */}
        <div
          style={{
            display: "flex",
            width: "100%",
            alignItems: "center",
            marginTop: "1.5rem",
            paddingTop: "1.8rem",
            paddingBottom: "0.4rem",
            borderTop: `1px solid ${theme.lightgray}`,
          }}
        >
          <div
            style={{
              display: "flex",
              alignItems: "center",
              gap: "1.2rem",
              color: theme.darkgray,
              fontSize: 24,
              fontWeight: 600,
            }}
          >
            {date && <div style={{ display: "flex" }}>{date}</div>}
            {date && (
              <div style={{ display: "flex", color: theme.gray, fontWeight: 400 }}>·</div>
            )}
            <div style={{ display: "flex" }}>{readingTimeText}</div>
          </div>
        </div>
      </div>
    </div>
  )
}

/**
 * The tag pills, as their own small JSX tree, rendered through satori
 * separately from `defaultImage` and composited onto it with sharp (see
 * ogImage.tsx). Kept here so both the layout and its styling live next to
 * the rest of the card's design in one file.
 */
export const tagsImage = (
  tags: string[],
  accent: AccentPalette,
  bodyFont: string,
): JSXInternal.Element => (
  <div style={{ display: "flex", gap: "0.5rem", fontFamily: bodyFont }}>
    {tags.slice(0, 3).map((tag: string) => (
      <div
        style={{
          display: "flex",
          padding: "0.4rem 0.9rem",
          border: `1.5px solid ${accent.tertiary}`,
          color: accent.secondary,
          borderRadius: "999px",
          fontSize: 20,
          fontWeight: 600,
        }}
      >
        #{tag}
      </div>
    ))}
  </div>
)
