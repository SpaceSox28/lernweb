import { h, rich, shuffle } from "../util.js";

function mixedOrder(length) {
  const base = Array.from({ length }, (_, i) => i);
  if (length < 2) return base;
  for (let attempt = 0; attempt < 6; attempt++) {
    const candidate = shuffle(base);
    if (candidate.some((value, index) => value !== index)) return candidate;
  }
  return base.reverse();
}

export default {
  id: "reihenfolge",
  build(question) {
    const items = (question.schritte || []).map((entry) =>
      typeof entry === "string" ? entry : entry.text || entry.titel || ""
    );
    const startOrder = mixedOrder(items.length);
    let order = startOrder.slice();
    let locked = false;

    const list = h("div", { class: "order-list" });
    const node = h(
      "div",
      { class: "order-wrap" },
      h("p", { class: "mini-hint" }, "Mit den Pfeilen in die richtige Reihenfolge bringen."),
      list
    );

    function draw() {
      list.replaceChildren(
        ...order.map((original, position) => {
          const row = h(
            "div",
            { class: "order-row" },
            h("span", { class: "order-pos" }, String(position + 1)),
            h("span", { class: "order-text", html: rich(items[original]) }),
            h(
              "span",
              { class: "order-buttons" },
              h(
                "button",
                {
                  type: "button",
                  class: "move",
                  "aria-label": "nach oben",
                  disabled: position === 0 || locked,
                  onClick: () => move(position, -1),
                },
                "↑"
              ),
              h(
                "button",
                {
                  type: "button",
                  class: "move",
                  "aria-label": "nach unten",
                  disabled: position === order.length - 1 || locked,
                  onClick: () => move(position, 1),
                },
                "↓"
              )
            )
          );
          return row;
        })
      );
    }

    function move(position, delta) {
      if (locked) return;
      const target = position + delta;
      if (target < 0 || target >= order.length) return;
      [order[position], order[target]] = [order[target], order[position]];
      draw();
    }

    draw();

    return {
      node,
      ready: () => items.length > 0,
      check() {
        const ok = order.every((value, index) => value === index);
        locked = true;
        list.classList.add(ok ? "order-ok" : "order-bad");
        draw();
        return { ok, detail: ok ? "" : "Die richtige Reihenfolge wird beim Klick auf „Lösung“ gezeigt." };
      },
      reveal() {
        order = items.map((_, index) => index);
        locked = true;
        list.classList.remove("order-bad");
        list.classList.add("order-ok");
        draw();
      },
      reset() {
        order = startOrder.slice();
        locked = false;
        list.classList.remove("order-ok", "order-bad");
        draw();
      },
    };
  },
};
