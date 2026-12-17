var connect = function(root) {
    if (root === null)
        return null;

    let leftmost = root;

    while (leftmost.left !== null) {
        let curr = leftmost;

        while (curr !== null) {
            curr.left.next = curr.right;

            if (curr.next !== null)
                curr.right.next = curr.next.left;

            curr = curr.next;
        }

        leftmost = leftmost.left;
    }

    return root;
};