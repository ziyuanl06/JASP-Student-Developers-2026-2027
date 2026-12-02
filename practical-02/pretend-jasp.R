# ─────────────────────────────────────────────────────────────────────
#  pretend-jasp.R  ·  JASP Student Developers · Practical 2
#
#  A tiny pretend JASP, so you can practise analysis functions in plain R,
#  without opening JASP. Run this whole file once (source it), then go
#  back to the exercises on the Practical 2 page.
#
#  You don't need to understand the code below. You only need:
#    createJaspHtml(title, text)          → makes a text box
#    jaspResults[["label"]] <- ...        → puts a box on the shelf
#    runInPretendJasp(yourFunction, options)
#                                         → runs your function like JASP would,
#                                           and prints the shelf
# ─────────────────────────────────────────────────────────────────────

createJaspHtml <- function(title = "", text = "") {
  structure(list(title = title, text = text), class = "pretendHtml")
}

.newShelf <- function() {
  shelf <- new.env()
  shelf$.labels <- character(0)
  class(shelf) <- "pretendShelf"
  shelf
}

`[[<-.pretendShelf` <- function(x, i, value) {
  if (!is.character(i) || length(i) != 1)
    stop("A label on the shelf is one piece of text, like jaspResults[[\"welcome\"]]", call. = FALSE)
  if (!i %in% x$.labels) x$.labels <- c(x$.labels, i)
  assign(i, value, envir = x)
  x
}

`[[.pretendShelf` <- function(x, i) {
  if (!i %in% x$.labels) return(NULL)
  get(i, envir = x)
}

`$<-.pretendShelf` <- function(x, name, value) {
  if (name == ".labels") { assign(".labels", value, envir = x); return(x) }
  stop("On the shelf, always use jaspResults[[\"label\"]], not jaspResults$label", call. = FALSE)
}

print.pretendShelf <- function(x, ...) {
  labs <- x$.labels
  cat("\n📥 The shelf has", length(labs), if (length(labs) == 1) "box" else "boxes", "\n")
  cat(strrep("─", 50), "\n")
  for (lab in labs) {
    box <- get(lab, envir = x)
    cat(sprintf('[["%s"]]\n', lab))
    if (inherits(box, "pretendHtml")) {
      cat("   ", box$title, "\n")
      cat("   ", paste(box$text, collapse = " "), "\n\n")
    } else {
      cat("    (not a createJaspHtml box)\n\n")
    }
  }
  invisible(x)
}

runInPretendJasp <- function(analysis, options = list()) {
  jaspResults <- .newShelf()
  analysis(jaspResults, dataset = NULL, options = options)
  print(jaspResults)
  invisible(jaspResults)
}

gettext <- function(x, ...) x

cat("✅ Pretend JASP is ready. Back to the Practical 2 page!\n")
