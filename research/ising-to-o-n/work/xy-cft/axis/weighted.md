# 沿一份稀疏点表控制两条同图桥真正离盒

**研究推导，待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$。用[截断远墙](slab.md)的 $Q_{xy}$、$K$、$\preceq$，假设 $Y_R=R^{o(1)}$。固定 $M\ge1$，取 $1\le r\le t\le R^M$。在 $r\le|y-x|_\infty\le 2r$ 取一张允许重复的点表 $L$，长度不超过 $1\le n\le R^M$。假定每条沿格坐标轴或面对角方向、任意长度、半径 $1\le l\le 8r$ 的管道内至多 $B l^{3/2}$ 个表点，$B\ge1$，按重数计。置
$$
    F_L(t)=\sum_{y\in L} Q_{xy}\{\text{至少一条路离开 }x+Q_t\}.
$$
则
$$
  \boxed{\qquad F_L(t)\preceq B^2\, t^{-3/2}\frac{n^{2/3}}r .\qquad}
                                                                    \tag{1}
$$
因而[三段成圈](../drift/triangle.md)的质量满足
$$
   \boxed{\qquad
        \sum_{y\in L}\ \sum_{z\in x+Q_{R^M}} U_{xyz}
             \preceq B^2\,\frac{n^{2/3}}r .
       \qquad}                                                       \tag{2}
$$
这允许取 $n\le r^{3/2-\epsilon}$ 而在右侧节省严格幂次。点表可给定以后再用，界在满足条件的表上一致。

## 对六面各取一根柱

按 $y-x$ 绝对坐标的次序及符号将点表分成有界多批，只须对其中一批证明。作同一个带号坐标置换使各 $y-x$ 的三个坐标依次非增且非负。写
$$
    (m,u)=(e_2,e_1),\quad(e_3,e_1),\quad (e_1-e_3,e_1+e_3).
$$
有 $m\cdot u=0$ 及 $u\cdot(y-x)\ge r$。取 $16r\le s\le c_0t$，$c_0>0$ 足够小。作两张截断格点面
$$
        S_\pm=\{v\in x+Q_t : m\cdot(v-x)=\pm\lfloor t/4\rfloor\}.
$$
六面合在一起能截住每条离开 $x+Q_t$ 的路。对一对面取[单向平滑的柱差 (4)](../drift/fiber.md)所用过 $x$、平行 $u$、横宽 $4s$ 的柱 $D_s$。它含 $x+Q_s$ 且在 $|m\cdot(v-x)|\le C s$ 内。因此同文给
$$
 \sum_{y\in L}\big[K(x-y)-K^{D_s}(x,y)\big]
                       \preceq s^{-3/2} A,\qquad A=B^2 n^{2/3}/r.
                                                                    \tag{3}
$$
下文每一批都仍用 $L,F_L$，$n,B$ 沿用原来的上界。又有直接界
$$
    F_L(t)\le\tfrac12\sum_{y\in L}K(x-y)
        \preceq |L|r^{-3}\lesssim A r^{-3/2}                        \tag{4}
$$
因为 $|L|\le n$ 且 $|L|^{1/3}\lesssim B^{1/3}r^{1/2}$。

## 递推

对 $S=S_+$ 或 $S_-$ 应用[先删远墙再缩图 (3)–(5)](slab.md#截断远墙且先缩图)。这里对每个 $v\in D_s$ 仍有 $\operatorname{dist}(v,S)\gtrsim t+|v-x|$。于是
$$
  \sum_{y\in L}Q_{xy}\{\text{触及 }S\}
       \preceq A s^{-3/2}
           +\sum_{v\in D_s\cap(x+Q_{R^{M'}})}
                  (t+|v-x|)^{-3/2}
                     \sum_{y\in L}\int N_v\,dQ^{D_s}_{xy}.
                                                                    \tag{5}
$$
$N$ 为两路合计出现次数；固定 $M'$ 充分大，已将该文 (4) 后的尾项乘 $|L|\le R^M$ 后吸入首项。对二进尺度 $d=2^jr$，$j\ge 1$，取 $E_d=\{v:d\le |v-x|<2d\}$。由[三维管道矩 (1)](../drift/tube.md#长矩形和细管道的占据)及该文之后的 Hölder 用法，
$$
 \sum_{y\in L}\int N_{E_d}\,dQ^{D_s}_{xy}
        \preceq h^{3/2}\big[F_L(h/2)+R^{-20M}\big],
                       \qquad h=\min(d,s).                          \tag{6}
$$

确实 $E_d\cap D_s$ 是宽 $O(h)$、长 $O(d)$ 的管道的一部分，每条臂的边缘至多为该图的普通桥。出现须有路离开 $x+Q_{h/2}$，该事件在小柱上质量不增，因为留在小盒的每条步列质量不减且总质量不增。逐 $y$ 在 Hölder 中允许加 $R^{-21M}$，代价 $R^{21M/p}$ 可取 $p$ 任意大。对 $|v-x|<2r$ 的部分改用 (4)，得到次数积分的和 $\preceq A$。

在 (5) 代入并对各面作并界，$d>s$ 时用
$\sum_{d>s}s^{3/2}(t+d)^{-3/2}\lesssim (s/t)^{3/2}\log(2R^{M'})$，得到
$$
 F_L(t)\preceq A s^{-3/2}
       +\sum_{2r\le d\le s}(d/t)^{3/2}F_L(d/2)
       +(s/t)^{3/2}F_L(s/2).                                      \tag{7}
$$
仍取二进尺度。任意固定 $\delta>0$，取 $s=\lfloor t R^{-\delta}\rfloor$。在 $t<32rR^\delta$ 时由 (4)，$t^{3/2}F_L(t)/A\preceq R^{3\delta/2}$。否则在 (7) 乘 $t^{3/2}/A$，首项同阶，其余项皆是相同归一化下更小尺度量乘 $R^{o(1)}$。至多 $1+M/\delta$ 层递推，分支总数 $R^{o(1)}$，故最终付 $R^{3\delta/2+o(1)}$。让 $\delta\downarrow0$ 即得 (1)。

最后用[两臂时间切口 (1)](../drift/triangle.md#两处时间切口)，将 $2U_{xyz}$ 写成 $Q_{xy}$ 下两路在 $z$ 的总实际时间积分，至多为该处出现数的积分。在全格上重复 (6)，改取 $h=d$。由 (1) 每个 $E_d$ 的费用至多 $R^{o(1)}A$，而 $|z-x|<2r$ 的费用由 (4) 及盒内次数高矩直接给出。求和得 (2)。
