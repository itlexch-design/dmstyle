// DmStyle - restyles the on-screen touch buttons of DmGamepad (looks only).
// It never touches touch handling, layout or input state.
#import <UIKit/UIKit.h>
#import <QuartzCore/QuartzCore.h>
#import <objc/runtime.h>
#import "DmIcons.h"

static BOOL gLogged = NO;

static NSString *DmDocs(void) {
    return NSSearchPathForDirectoriesInDomains(NSDocumentDirectory, NSUserDomainMask, YES).firstObject;
}
static void DmAppendLog(NSString *s) {
    NSString *p = [DmDocs() stringByAppendingPathComponent:@"dmstyle_log.txt"];
    NSFileHandle *h = [NSFileHandle fileHandleForWritingAtPath:p];
    if (!h) { [@"" writeToFile:p atomically:YES encoding:NSUTF8StringEncoding error:nil]; h = [NSFileHandle fileHandleForWritingAtPath:p]; }
    [h seekToEndOfFile];
    [h writeData:[[s stringByAppendingString:@"\n"] dataUsingEncoding:NSUTF8StringEncoding]];
    [h closeFile];
}
static UIColor *Hex(uint32_t v) {
    return [UIColor colorWithRed:((v >> 16) & 255) / 255.0 green:((v >> 8) & 255) / 255.0 blue:(v & 255) / 255.0 alpha:1];
}

typedef struct { const char *label; const char *icon; uint32_t color; } DmStyleRow;
// label text (upper-case) -> icon name + ring colour. Edit freely.
static const DmStyleRow kRows[] = {
    {"A","jump",0x4cd27a}, {"B","attack",0xffb25a}, {"X","shuriken",0x4a8cff}, {"Y","chakra",0x2fc4f0},
    {"LB","person",0x2fc4f0}, {"RB","person",0x2fc4f0}, {"L1","person",0x2fc4f0}, {"R1","person",0x2fc4f0},
    {"LT","swap",0xa67cf0}, {"L2","swap",0xa67cf0}, {"RT","shield",0xe4e8f0}, {"R2","shield",0xe4e8f0},
    {"R3","target",0xf0505c}, {"L3","target",0xf0505c},
    {"BACK","prev",0xaab4c8}, {"VIEW","prev",0xaab4c8}, {"SELECT","prev",0xaab4c8}, {"-","prev",0xaab4c8},
    {"START","next",0xaab4c8}, {"MENU","next",0xaab4c8}, {"+","next",0xaab4c8},
};

static const DmIcon *FindIcon(const char *name) {
    for (int i = 0; i < DM_ICON_COUNT; i++) if (!strcmp(dm_icons[i].name, name)) return &dm_icons[i];
    return NULL;
}
static CGPathRef MakeIconPath(const DmIcon *ic) {
    CGMutablePathRef p = CGPathCreateMutable();
    for (int i = 0; i < ic->n; i++) {
        const DmOp *o = &ic->ops[i];
        switch (o->op) {
            case 'M': CGPathMoveToPoint(p, NULL, o->v[0], o->v[1]); break;
            case 'L': CGPathAddLineToPoint(p, NULL, o->v[0], o->v[1]); break;
            case 'C': CGPathAddCurveToPoint(p, NULL, o->v[0], o->v[1], o->v[2], o->v[3], o->v[4], o->v[5]); break;
            case 'Z': CGPathCloseSubpath(p); break;
        }
    }
    return p;
}

static NSString *LabelText(CATextLayer *l) {
    id s = l.string;
    if ([s isKindOfClass:[NSAttributedString class]]) s = [(NSAttributedString *)s string];
    return [s isKindOfClass:[NSString class]] ? [(NSString *)s uppercaseString] : nil;
}

static void StyleKey(CAShapeLayer *k, CATextLayer *l, NSString *text, BOOL full) {
    const DmStyleRow *row = NULL;
    for (size_t i = 0; i < sizeof(kRows) / sizeof(kRows[0]); i++)
        if (text && !strcmp(kRows[i].label, text.UTF8String)) { row = &kRows[i]; break; }
    if (!row) return;
    UIColor *c = Hex(row->color);
    CGRect bb = CGPathGetBoundingBox(k.path);
    if (CGRectIsNull(bb) || bb.size.width < 4) return;
    k.masksToBounds = NO;
    k.strokeColor = c.CGColor;
    k.lineWidth = MAX(2.5, bb.size.width * 0.06);
    k.shadowColor = c.CGColor; k.shadowOpacity = 0.85; k.shadowRadius = bb.size.width * 0.16; k.shadowOffset = CGSizeZero;
    if (full) k.fillColor = [Hex(0x1d222c) colorWithAlphaComponent:0.92].CGColor;
    if (l) l.hidden = YES;
    CAShapeLayer *icon = nil;
    for (CALayer *s in k.sublayers) if ([s.name isEqualToString:@"dmx_icon"]) { icon = (CAShapeLayer *)s; break; }
    const DmIcon *ic = FindIcon(row->icon);
    if (!ic) return;
    if (!icon) {
        icon = [
