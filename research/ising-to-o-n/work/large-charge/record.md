# 只在临界纪录长度上检测中性压强损失

采用[平板证明](slab.md)的记号和[临界无剩余刚度研究稿](../continuity/onset.md)的结论 $\rho(\beta_\chi)=0$。后一个输入依赖[双流解耦](../continuity/decouple.md)和[镜像质量层](../infrared/barrier.md)，按仓库研究稿引用。下文的推导也适用于任何固定的 $\rho=0$ 的逆温度。

在自由方横截面 $B_R$ 上取两端全固定的柱，端层横向边各计半权，长度为 $n$。$M=|B_R|$，$Z_n(\varphi)=K^n(\mathbf0,\boldsymbol\varphi)$，$\lambda_0,\psi_0$ 为零荷首值和正单位首向量。固定 $n$ 再送 $R\to\infty$，令
$$
 s_n=\lim_R -M^{-1}(\log Z_n)''(0),\quad
 a_n=n s_n,\quad x_n=n^2s_n,\quad
 d_n=\lim_R M^{-1}\log\frac{Z_n(0)}{\lambda_0^n\psi_0(\mathbf0)^2},
 \quad \Pi_n=d_n-d_{n+1}.
$$
这里 $d_n$ 也可只用零荷投影算出，$\Pi_n$ 非负递减。由[平板与自由柱的双向比较](force.md)，$\sup_R\mathcal T_R<\infty$ 等价于 $\sup_n x_n<\infty$。由于 $s_n$ 递减，这等价于只对二进长度取上确界。

## 判据

在 $n=2^j\ge32$ 中只取严格纪录，即 $x_n>\max_{1\le i<j}x_{2^i}$。写
$$
 e_n=\frac{d_{n/16}-d_n}{s_n},\qquad
 \phi(v)=v(1+\log_+(1/v))^2\ (v>0),\quad\phi(0)=0.
$$
如果刚度无界，那么
$$
 \boxed{\quad\sum_{n\ {\rm 为严格纪录}}\phi(e_n)=\infty.\quad}           \tag{1}
$$
更具体地，若纪录无界且 $e_n\to0$ 沿纪录成立，则从某一纪录起**所有**二进长度都是纪录，$x_{2n}/x_n\to2$，且 (1) 仍然成立。

因此只要对某个 $\epsilon>0$ 和所有足够大的纪录值 $x_n$ 证明
$$
 \boxed{\displaystyle
 n^3\Pi_{n/16}\le
 \frac{C x_n}{\log x_n\,(\log\log x_n)^{3+\epsilon}},}                 \tag{2}
$$
就足以推出原题，左端也可换成较小的 $n^2(d_{n/16}-d_n)$。这里允许绝对损失随纪录发散。特别地，若刚度无界，则每个 $\epsilon>0$ 对应的 (2) 左右之比在纪录上无界。以前[单温度等价条件](slab.md)要求在所有长度上给出 $n^3\Pi_n=O(1)$。

## 从一项小损失传到下一项

写 $F_n(A)=\lim_R M^{-1}\log[Z_n(-\mathrm i A)/Z_n(0)]$。引用[平板证明 (4)–(6)](slab.md)中在真实格点传递谱上证明的比较，
$$
 \tfrac12 s_n A^2\le F_n(A)\le s_n(\cosh A-1),\qquad
 F_n(A)\le d_k-d_n+\frac{n-k}{2n}F_{2n}\left(\frac{2n A}{n-k}\right)
 \quad(2\le k<n).
$$
第二式经过热力学化学势压强，未在固定有限截面上交换极限。令 $k=n/16$，取 $0<A\le1/4$，得到
$$
 a_n\le 2 e_n a_n/A^2+\frac{16}{15}(1+C A^2)a_{2n}.                  \tag{3}
$$
先把 $A$ 固定得充分小，再取绝对常数 $\delta>0$ 充分小。只要 $e_n\le\delta$ 就有 $a_{2n}\ge(4/5)a_n$，故 $x_{2n}\ge(8/5)x_n$。若纪录无界而沿纪录 $e_n\to0$，从充分大的纪录出发可以一直迭代。这里未要求任何非纪录点的假设。

## 解析比较只损失相对量的对数

令
$$
 H_n(z)=2n F_n(z)/z^2,\qquad B_n(z)=n[H_n(z)-H_{2n}(2z)] .
$$
在原点作可去延拓，$B_n(0)=n(a_n-a_{2n})$。由[平板证明 (7) 及其解析延拓](slab.md)，$B_n$ 偶，在 $|z|\le1/2$ 上解析且 $|B_n|\le C x_n$。最后这个相对界由 $|F_n(z)|\le C s_n|z|^2$ 及 $2s_{2n}\le s_n$ 给出。对于实 $A\ne0$，
$$
 0\le B_n(A)\le B_{n/2}(A/2)
             + C n^2(d_{n/2}-d_n)/A^2
 \le B_{n/2}(A/2)+C x_n e_n/A^2.                                     \tag{4}
$$
具体地，下界来自锁定中层的 $F_{2n}(2A)\le2F_n(A)$。在固定 $\mu=A/n$ 下，$d_l+F_l(l\mu)$ 是非负谱矩取对数后减去仿射函数再取面积极限，因而对整数 $l$ 凸。把 $n$ 写成 $n/2$ 与 $2n$ 的凸组合，得到 (4) 的余项实际为 $2 n^2[d_{n/2}-3d_n/2+d_{2n}/2]/A^2$，可用 $d_n$ 递减放大。

固定 $r=1/8$，写 $U_n=\sup_{|A|\le r,\ A\in\mathbb R}B_n(A)$。对 $0<e_n<1$，令 $L_n=1+\log(1/e_n)$，有
$$
 \sup_{|A|\le r/2}|B_n''(A)|\le C L_n^2(U_n+x_n e_n).                \tag{5}
$$
确实，取 Taylor 多项式次数 $l=\lceil C_0 L_n\rceil$。由复盘上界，余项及前两阶导数在实区间 $[-r,r]$ 上至多 $C x_n(l+1)^2 4^{-l}\le C x_n e_n$。若多项式为 $P$，则 $P(r\cos t)$ 在实轴上至多 $U_n+C x_n e_n$，在复平面可再乘 $e^{l|\Im t|}$，这是把三角多项式乘适当的指数后在上下半平面应用最大模原理。在半径 $1/l$ 的圆上作 Cauchy 估计，换回 $|A|\le r/2$ 即得 (5)。

在 $\eta/L_n\le|A|\le r$ 用 (4)，更小的区间用偶性和 (5) 比较到 $\eta/L_n$，得到
$$
 U_n\le U_{n/2}+ C\eta^{-2} x_n e_n L_n^2+
             C\eta^2(U_n+x_n e_n).
$$
取固定 $\eta>0$ 足够小，使吸收后首项系数至多 $6/5$。当 $e_n=0$ 直接用 (4) 与连续性。于是对于上述连续纪录的尾段，
$$
 \frac{U_n}{x_n}\le\frac34\,\frac{U_{n/2}}{x_{n/2}}+C\phi(e_n).        \tag{6}
$$
收缩因子来自 $x_n/x_{n/2}\ge8/5$。这里的对数取决于损失比例，与格点长度无直接关系。

## 结论

若 $\phi(e_n)$ 在无界纪录上可和，则 $e_n\to0$，由 (3) 可使用 (6)。几何求和得
$$
 \sum_{n\ {\rm 二进尾段}}\left(1-\frac{a_{2n}}{a_n}\right)
 =\sum_{n\ {\rm 二进尾段}} B_n(0)/x_n
 \le\sum_{n\ {\rm 二进尾段}} U_n/x_n<\infty .
$$
$a_n$ 严格正，故 $\prod(a_{2n}/a_n)>0$，与 $\lim_n a_n=\rho=0$ 矛盾。这证明 (1)。若只有 $e_n\to0$，则 (6) 仍推出 $U_n/x_n\to0$，即 $x_{2n}/x_n\to2$。

最后，若有 (2) 而纪录无界，由 $d_{n/16}-d_n\le n\Pi_{n/16}$ 得 $e_n\to0$。连续纪录上 $\log x_{2^j}\asymp j$，因为每步比例在 $8/5$ 和 $2$ 之间。故 $e_{2^j}\le C/[j(\log j)^{3+\epsilon}]$，而 $\phi$ 在充分靠近零处递增，推出 $\phi(e_{2^j})\le C'/[j(\log j)^{1+\epsilon}]$。这与 (1) 矛盾。

这一推导把临界性集中到 $\rho=0$ 的研究稿输入。若允许 $\rho>0$，上面的无穷乘积完全可能为正。现在缺的是在临界纪录上证明足够的相对损失衰减，(2) 本身尚未得到。
