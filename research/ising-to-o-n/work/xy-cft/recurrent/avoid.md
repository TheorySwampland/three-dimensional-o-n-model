# 已访点保留下来的普通桥及其平方和

**研究推导，待复核。** 采用[双副本开迹的已访点公式](palm.md)，令 $\gamma$ 为 $a\to b$ 的开迹，固定 $x\in\gamma$。保留 $x$，删除 $\gamma$ 上其它所有顶点，所得诱导图记作 $D_x$。未删除的边保留原耦合。以下以 $G^{D_x}$ 表该图的**零荷**普通二点，$C_{D_x}$ 表其带荷矩；若指定腿有点不在图上，读数为零。

## 给定已用时间时的界

设 $\sum_{y}J_{xy}\le 2B$。任取 $n$ 枚标签 $U=(u_1,\ldots,u_n)$，有
$$
  \boxed{\quad
   \mathbb E_l\left[C_{D_x}(n x-\textstyle\sum_j u_j)^2\right]
     \le e^{2 B^2}
            \frac{H_{aU}(x)H_{bU}(x)}{G_{ax}G_{xb}} .
          \quad}                                                    \tag{1}
$$
期望是在 $x$ 已访且给定 $\ell_x=l$ 的条件下取，对几乎处处的 $0<l<1$ 成立。也可只给定已访。两原端各自允许按非负权混合，(1) 分子和分母分别按相同权作和。特别地，若两端均取 $f$，
$$
       \big\| G^{D_x}(x,y)\big\|_{L^2(\gamma\mid x\in\gamma)}
                    \le e^{2 B^2} H_{fy}(x)/G_{fx}.                 \tag{2}
$$
给定一条开迹后另取普通单流 $x\to y$ 桥。该桥完全避开 $\gamma\setminus\{x\}$ 的未归一质量也满足 (2)。事实上在 $D_x$ 内的每条指定步列，在删图后的质量不减，由[步列权 (3)](../../large-charge/twotrail.md#一条和两条开迹的权)及真空配分比的 Ginibre 比较。此处允许普通桥反复回到 $x$。

**根上的一次缩放。** 先在任一图上将 $x$ 的所有边乘 $0<r\le1$，用 $C_r$ 表改图后的归一化矩。对于 $P=n x-\sum_j u_j$，
$$
             C_r(P)\ge r^n e^{-B^2} C_1(P).                    \tag{3}
$$
可先消去同处 $x$ 的标签，实际次数只会变小。令 $W=\sum_{y\ne x}(J_{xy}/2) z_y$，$A=\prod_j z_{u_j}$，在移去 $x$ 后的图上记期望为 $E$。积掉 $x$，分子的级数为
$$
           r^n \sum_{k\ge0}\frac{r^{2k}}{k!}\,
                    \frac{E[A\bar W^n |W|^{2k}]}{(k+n)!}.
$$
各项非负。第 $k+1$ 项中末个分式至多为第 $k$ 项相应分式的 $B^2$ 倍。确实在一份真空上用[抽开一条带标签链](../../switch/visit/mixed.md#证明)，指定的一个正 $W$ 必接 $(k+n+1)$ 个负 $W$ 之一。反向这条链后去掉连接条件，付 $E|W|^2\le B^2$，除去阶乘得相应比值至多 $B^2$。这里正 $W$ 只有 $k+1$ 枚，其余正端属于 $A$，它们不改变负端计数。保留零次项作下界，$r$ 时的归一化分母又不超过 $r=1$ 时的值，即得 (3)。

在[带荷余图矩 (2)](palm.md#入端与出端的混合矩)中取 $V=U$。当 $U$ 中每枚腿均在 $D_x$ 且均不在 $x$ 时，由[两份带荷矩的乘积比较](../../infrared/charged.md#证明)，
$$
  T_{xU}T_{Ux}\ge p_x^{2n} C_K(P)^2
      \ge e^{-2B^2}p_x^{4n} C_{D_x}(P)^2 .
$$
第二步先删去其余已访点用 Ginibre，再用 (3)，因为 $p_i=1$ 于未访点。条件期望后两边的 $p_x^{4n}$ 同时消去即为 (1)。若某腿不在图内，点态右边为零，若某腿在 $x$，则先消去该标签再证明即可。

## 三维自由格点的壳和

取三维零场最近邻铁磁 XY，$\beta_\chi$。令
$$
  G(x)=G_{0x},\quad K(x)=C_J(2x-2\cdot0),\quad
  X_s=\sum_{Q_s}G,\quad Y_s=\sum_{Q_s}K,\qquad
  a_s=X_s/s^3,\quad b_s=\sqrt{K(se_1)} ,
$$
此处 $K(x)$ 是全格二荷二点。取 $3/2<\rho<3$，对整数 $s\ge1$ 置
$$
     A_s=\max_{j\le s}(j/s)^\rho a_j,\qquad
     B_s=\max_{j\le s}(j/s)^\rho b_j .
$$
设 $R$ 满足 $A_R\le C_0 a_R$，例如有某个 $\eta>0$ 的超一次普通过去界时可取 $\rho>\max(3/2,3-\eta)$。原两端都用 $Q_R$ 的均匀概率 $f$，$x\in Q_R$。先固定 $R$，让有限自由盒趋于全格，用 $E_*$ 表示给定 $x$ 已访后的期望再取盒上极限。则有
$$
  \boxed{\qquad
   E_*\big[G^{D_x}(x,y)^2\big]\lesssim B_s^2,\qquad
   E_*\sum_{y\in Q_r(x)}G^{D_x}(x,y)^2\lesssim Y_r
          \quad(1\le r\le R).
    \qquad}                                                        \tag{4}
$$
第一式 $s=1\vee |y-x|_\infty\le R$。还可先限制 $\ell_x$ 落在任一指定的正长度子区间，代价不变。

事实上 $G_{fx}\asymp a_R$，用[位置比较](../../infrared/scale.md)和盒内的一个八分体即可。由[一访分解 (2)–(3)](../virial/charge.md#所有尺度)有
$$
           H_{fy}(x)/G_{fx}\lesssim B_s+(B_R/a_R)G(x-y)
                                  \lesssim B_s .
$$
最后一步用 $G(x-y)\lesssim a_s\le A_s$ 及[平滑荷比](../drift/ratio.md#任意前两尺度的单向界) $B_R/A_R\lesssim B_s/A_s$。代入 (2) 即得第一式。对二进的 $l\le r$ 有
$$
 \sum_l l^3 B_l^2\lesssim
      \sum_{j\le r,\ j\text{ 二进}}j^3 b_j^2
          \sum_{l\ge j,\ l\text{ 二进}} (j/l)^{2\rho-3}
                                  \lesssim Y_r .
$$
这是因为轴值不增，可向下取整，且 $K$ 也有位置比较；用一范数不超过 $j$ 的立方壳即可控制 $j^3 b_j^2$ 的和。故得 (4)。

特别在 $Y_R=R^{o(1)}$ 的分支，(4) 的全盒平方和为次幂级，而未删图的全盒平方和至少为 $c R^{2\tau}$，见[全半径增长 (3)](../growth.md#分离点与平面)。亦即，给定该点已访，独立普通桥从该点出发并回避开迹的未归一质量，按终点作平方和后只需二荷盒和的费用。这里只要求回避另一条**双副本**开迹。两条独立普通桥的相遇与共同访问的尺度分布仍需另行控制。
