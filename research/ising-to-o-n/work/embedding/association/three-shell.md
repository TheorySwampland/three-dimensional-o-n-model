# 从一个点出的普通臂耗尽另一个点的远腿

取三维零场最近邻铁磁 XY，自由态，$\beta_\chi\le\beta\le\beta_m$。采用[三荷损失](three-loss.md)的记号。写 $|x|=|x|_\infty$，
$$
         A_r=A(re_1),\quad X_r=\sum_{Q_r}G(x),\qquad
         \tau_r=\frac{r^3 A_r}{X_r}.
$$
$A(x)$ 是一条普通无限臂从原点出发访问 $x$ 的概率，$t(x)=A(x)/G(x)$。注意 $\tau_r$ 是壳上 $t$ 的下界尺度，不要求 $A_r$ 或 $G(re_1)$ 满足固定倍数的比较。以下为研究推导。

## 不同根的一次损失

任意 $i,j$，有
$$
 \boxed{\quad
        1\le C\sum_w a_{3w-i-j},\qquad
        a_{3w-i-j}\le H_{ij}(w)\min(t(w-i),t(w-j))
                      \le 2A(w-i)A(w-j).
 \quad}                                                                 \tag{1}
$$
这里 $H_{ij}(w)=c(2w-i-j)$，$a_P=\lim_{|b|\to\infty} c(P-b)/G(b)$。对 $i=j$ 第一式的单项还可用 $K(w-i)t(w-i)$ 控制。

在从 $i$ 出发的普通无限臂上沿时间读 $F_{j\infty}(q)=p_j\lambda_j(p)$，$q=p^2$ 是逐点剩余平方半径。[最后离盒](last-exit.md#结论)给最终值零，对所有固定 $j$ 同时成立。用[逐点损失 (3)](three-loss.md#按实际时间展开)，
$$
      1=\sum_w d_w^{i,j},\qquad
      d_w^{i,j}=G_{iw}\mathbb E_{iw}
                       [F_{w\infty}(q)\partial_{q_w}F_{j\infty}(q)].
                                                                            \tag{2}
$$
对 $w\ne j$，用 $F_{w\infty}\le p_w$ 和该文的[同图内再放两枚荷](three-loss.md#同图内再放两枚荷)。用有限 $b$ 逼近长腿时，每个导数项的余荷为 $w+u-j-b$，其中 $u\sim w$。普通桥从 $w$ 至 $i$，故补回 $p_w$ 及合并后总荷为 $2w+u-i-j-b$。移回一个近邻即得 $d_w^{i,j}\le C a_{3w-i-j}$。对 $w=j$，同样处理键导数。端点导数给
$$
      G_{ij}\mathbb E_{ij}[F_{j\infty}(q)\lambda_j(p)/(2p_j)]
           =\tfrac12 G_{ij}\mathbb E_{ij}\lambda_j(p)^2
           \le C A(i-j).
$$
最后一步用 $\lambda_j\le1$，再将 $\lambda_j(p)$ 补上 $p_j$，借助[逐点损失 (5)–(6)](three-loss.md#同图内再放两枚荷)以一条额外 $j\to b$ 腿融合。$w=i$ 的前段可用带两枚同址反向标签的根闭迹，单纯形和定荷重数仍然适用。因 $A(i-j)=a_{2j-i}$，(1) 第一式成立。

为证第二式，比较
$$
           c(3w-i-j-b)G_{wi}\quad\text{与}\quad
           H_{ij}(w)c(2w-i-b).
$$
双方和向同为 $4w-2i-j-b$。差向依次为 $2w-j-b$ 和 $b-j$，故左边不大于右边，仍用[一次访问的定向比较](../../infrared/sharpness/flow.md#通行点及其矩)。除以 $G(b)$ 再送远，交换 $i,j$ 得含 $\min$ 的一式。为得到最后一式，使用[交换三角不等式 (3)](../../large-charge/collisionlimit.md#两条格点比较)，第三枚腿送远，给
$$
    |t(w-i)-t(w-j)|\le
       \frac{H_{ij}(w)}{G(w-i)G(w-j)}
                    \le t(w-i)+t(w-j) .                                  \tag{3}
$$

## 无正则性假设的壳估计

对每个 $L\ge64$，有
$$
 \boxed{\quad
    1\le C A_{\lfloor L/16\rfloor}\sum_{Q_{4L}} A
       +\frac C{\tau_L}
            \sum_{|w|>2L}t(w)\big(K(w)+A(w)^2\big).
 \quad}                                                                 \tag{4}
$$
尾项允许无穷。第一项是两处一访的尺度内代价，第二项多出了相对于当前壳的融合系数。

取 $i=0$，令 $j$ 均匀分布于 $S=\{L/8\le |j|\le L/4\}$。在求和 (1) 时，若 $\min(|w|,|w-j|)\le2L$，则二者都至多 $4L$，且至少一个不小于 $L/16$。由[同侧反射与位置比较](relative.md#以访问概率抽点)，$A_{|v|_1}\le A(v)\le A_{|v|}$。故这一部至多为 (4) 的第一项。

对余下部分，因 $(w,j)\mapsto(w-j,-j)$ 保持总和，只须计 $G(w-j)\le G(w)$ 的点对，再乘二。若 $t(w)\ge c_0\tau_L$，采用 (1) 最后一式。$A(w-j)\le A(w)$ 时至多付 $2A(w)^2t(w)/(c_0\tau_L)$；反之 $t(w-j)\ge t(w)$，至多付 $2A(w-j)^2t(w-j)/(c_0\tau_L)$。重编号后已计入 (4) 的尾项。

以下固定 $|w|>2L$ 且 $t(w)<c_0\tau_L$。令
$$
      S_w=\{j\in S:\ |w-j|>2L,\ G(w-j)\le G(w)\},\qquad
      U_j=H_{0j}(w),\qquad W_j=H_{wj}(0).
$$
对 $j\in S$ 有 $A(j)\ge A_L,\ G(j)\le C X_L/L^3$。固定 $c_0$ 足够小，(3) 在中心零给 $W_j\ge G(w) A(j)/2$。用[带荷开迹的二访 (4)](../../large-charge/collisionlimit.md#两条格点比较)，背景 $w-0$，在 $S_w$ 的各点赋权 $1/W_j$，得到
$$
       \left(\sum_{S_w} U_j\right)^2
        \le 4K(w)\sum_{j\in S_w}\frac{U_j}{W_j}
                    \sum_{l\in S_w} c(w-0+j-l).
$$
赋权版本直接对加权访问和用 Cauchy–Schwarz，二访上界不变。按 Wick 上界和 $G(w-l)\le G(w)$，
$$
       \sum_{l\in S_w}c(w-0+j-l)
       \le G(w)\sum_{l\in S_w}(G(j-l)+G(j))
       \le C G(w) X_L.
$$
因此 $|S|^{-1}\sum_{S_w} U_j\le C K(w)/\tau_L$。这里用的是整壳的 $|S|$，无需任何 $|S_w|$ 下界。乘 $t(w)$，用 (1) 的中间式求和，证得 (4)。

(4) 尤其适合比较 $A$ 的突降与普通二点的增长。对比直接用 $\sum A(w)A(w-j)$，它在远处融合系数小的部分保留额外的 $t(w)/\tau_L$。此处尚未证明该尾项在所有候选的高斯尺度上一致趋零。
