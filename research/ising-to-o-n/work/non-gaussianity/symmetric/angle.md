# 随标记密度调整的复零向量

**研究推导，待复核。** 以下只是有限点集的估计。它用于[独立相遇的平方根指数矩](exponential.md)。给 $m$ 个互异的三维点 $x_i$，最大范数直径至多一，写 $d_{ij}=|x_i-x_j|_\infty$，$1<\rho<s<2$。令 $n_i(r)$ 为闭球内的点数，计自身，定义
$$
       H_{ij}=1+\sup_{r\ge d_{ij}}
                    \frac{n_i(r)}{m r^s}.
$$
不要求 $H_{ij}=H_{ji}$。在任意固定实二维平面上，可以取随机单位向量 $u_i$，$p_{ij}=1-u_i\cdot u_j$，使
$$
 \boxed{\qquad
      \mathbb E\sum_{i\ne j} p_{ij}d_{ij}^{-\rho}\lesssim m^2,
         \qquad \mathbb E\log p_{ij}\ge -C-\log H_{ij}.
         \qquad}                                                     \tag{1}
$$
另有下列逐表估计，$\mathcal P$ 是每个顶点只经过一次的任意有向路径，
$$
 \boxed{\qquad
     \prod_{ij\in\mathcal P} H_{ij}
        \le C^m\,\mathbb E_\pi\prod_{k=1}^m
           \left(1+\frac1m\sum_{a<k}
                        d_{\pi(a)\pi(k)}^{-s}\right) .
          \qquad}                                                   \tag{2}
$$
这里 $\pi$ 是独立的均匀随机排列。常数只依赖固定指数。两式合用时，不能将 (1) 的一次期望当作 $m$ 次矩上界。

## 密度与局部半径

对 $\lambda\ge1$ 置
$$
       r_i(\lambda)=\sup_{a\ge0}
                  \left\{\left(\frac{n_i(a)}{m\lambda}\right)^{1/s}
                                      -a\right\}.
$$
半径正且至多一。由 $n_i(a)\le n_j(a+d_{ij})$ 得 $|r_i-r_j|\le d_{ij}$。取非零光滑函数 $\phi$，支于单位盒，二阶范数为一。将
$$
          f_i(\lambda,y)=r_i(\lambda)^{-3/2}
                 \phi\big((y-x_i)/r_i(\lambda)\big)
$$
看作 $L^2(\lambda^{-2}d\lambda\,dy)$ 中的单位向量，写 $\sigma_{ij}^2=\|f_i-f_j\|_2^2$。有
$$
   c/H_{ij}\le\sigma_{ij}^2\le
            C\min\left\{1,\frac{m d_{ij}^s}{n_i(d_{ij})}\right\}.   \tag{3}
$$

记 $d=d_{ij}$。若 $r_i\ge d/4$，有某个 $a$ 使 $n_i(a)/(m\lambda)\ge (a+d/8)^s$，按半径 $a\vee d$ 得 $\lambda\le C H_{ij}$。若 $r_j\ge d/4$，用 $n_i(a+d)\ge n_j(a)$ 也得相同结论。故 $\lambda>C H_{ij}$ 时两支撑分离，积分得下界。

上界中记 $A=n_i(d)/(m d^s)$。若 $A$ 有界，直接用范数。$\lambda\le cA$ 时有 $r_i\ge d[(A/\lambda)^{1/s}-1]$，取 $c$ 充分小，$r_i\ge2d$。两半径相差至多 $d$，故平移和缩放的一阶导数给此层的平方距离至多 $C(d/r_i)^2\le C(\lambda/A)^{2/s}$。对较大的 $\lambda$ 用常数，按 $\lambda^{-2}$ 积分，$2/s>1$ 即得 $C/A$。这证明 (3)。

取实中心高斯向量 $\theta$，协方差为 $f_i$ 的 Gram 矩阵，令 $u_i=(\cos\theta_i,\sin\theta_i)$。则 $\mathbb E p_{ij}\le \sigma_{ij}^2/2$，并有
$\mathbb E\log p_{ij}\ge\log \sigma_{ij}^2-C$。确实对 $0<\sigma\le2$，$Z$ 标准正态，事件 $1-\cos(\sigma Z)\le t\sigma^2$ 包含在各 $2\pi k/\sigma$ 附近半径 $C\sqrt t$ 的并中，$t$ 充分小时总概率至多 $C'\sqrt t$，对负对数积分即可。最后每行按二进壳 $\ell/2<d\le\ell$ 求和，按距 $i$ 的距离排序时，不能径直将 $n_i(d)$ 换成 $n_i(\ell)$。可在半径定义中取 $a=\ell$，较小 $\lambda$ 时同样有 $r_i\gtrsim \ell[n_i(\ell)/(m\ell^s\lambda)]^{1/s}$。于是**整个壳**都有 $\mathbb E p_{ij}\lesssim m\ell^s/n_i(\ell)$，乘壳内个数及 $\ell^{-\rho}$ 后可和。得 (1)。

## 移动分格

取边长一的随机平移格，平移量在单位盒上均匀，向下逐层二分。加一个共同根，把所有非空顶盒都接到它。各胞 $B$ 有边长 $\ell_B$、点数 $n_B$，令
$$
              h_B=1+\frac{n_B}{m\ell_B^s},
        \qquad \bar h_B=\max_{D\supseteq B} h_D ,
$$
根取 $h=1$。只保留非空胞，分到每点独居为止。令 $B(i,j)$ 为两点最后一个共同胞，允许为根。则
$$
                \log H_{ij}\le C+
                     \mathbb E_{\rm grid}\log\bar h_{B(i,j)}.       \tag{4}
$$
确实取逼近上确界的一个半径 $r\ge d_{ij}$，远大于一时只付常数。若 $r$ 很小，固定球 $B(x_i,r)$ 在边长 $2^k r$ 量级的一层被格线切开的概率至多 $C 2^{-k}$。因此包含该球全部点的最细共同胞与 $r$ 的对数尺度差的正部期望有界，球在边长一时仍被切开的情形按根收费，其损失期望为 $O(r\log(1/r))$ 加常数。该胞含 $i,j$ 且点数至少 $n_i(r)$，所以 (4) 成立。

## 路径换成一份任意次序的加入

固定分格。若 $B$ 有 $k_B$ 个非空子胞，则
$$
       \prod_{ij\in\mathcal P}\bar h_{B(i,j)}
                    \le \prod_{B\ \text{非叶}}\bar h_B^{k_B-1}.
$$
对每个对数阈值，最大超阈值胞互斥。每胞内至多有 $n_B-1$ 条路径边，而右侧在该胞及子树上的重数和恰为 $n_B-1$，对阈值积分即得。

现在按随机排列加入位置。每个非最早点 $i$ 唯一对应到一个分叉胞 $B$，它是 $i$ 首次遇到更早点的最小祖胞。恰有 $k_B-1$ 个点对应到 $B$，即每个子胞的最早点中除去全胞最早者。对 $i$，取所对应 $B$ 的祖先 $D$ 使 $h_D=\bar h_B$。若取根则无损失。其余情形记 $a_D(i)$ 为 $D$ 内比 $i$ 早的点数，至少一。由于胞内距离不超过 $\ell_D$，
$$
      h_D\le\frac{n_D}{a_D(i)}
            \left(1+\frac1m\sum_{j\ \text{比}\ i\ \text{早}}
                                                    d_{ij}^{-s}\right).
$$

证明全部对数损失的期望至多 $C m$。给定 $B$ 内的相对次序，$i$ 在 $B$ 内的排名是 $r\ge2$。$D$ 由分格和 $B$ 唯一预定。则
$$
      \mathbb E\left[\frac1{a_D(i)}
           \ \middle|\ B\ \text{内的次序}\right]
                        =\frac{n_B}{(r-1)n_D}.
$$
这是从 $n_D$ 个位置中均匀无放回选 $n_B$ 个位置，第 $r$ 个序位为 $u$ 时用
$\binom{u-1}{r-1}/(u-1)=\binom{u-2}{r-2}/(r-1)$ 求和即得。故 Jensen 后只需支付 $\log(n_B/(r-1))$。

对一个大小为 $a$ 的子胞，其首位在 $B$ 中排名至多 $k$ 的概率至多 $ak/n_B$。故仅在该排名大于一时支付上述对数，期望至多 $\log a+C$，由尾积分即得。对最大的子胞可改用粗界 $(1-a/n_B)\log n_B$，因为须有别的子胞先出现。此项至多 $C\sum_{B'\text{ 其余子胞}}\log(1+n_{B'})$，用 $(b/n)\log n\le C\log(1+b)$。可把其余每个子胞的费用均摊到它的点上，每点分得 $C\log(1+b)/b$。沿该点向根走，每当再被收费，子胞大小至少翻倍，因为上一次不是最大子胞。故每点总费用至多常数。

于是路径的对数和至多 $C m$ 加上 (2) 右侧乘积的对数的期望。合用 (4)，再用 Jensen，即得 (2)。
