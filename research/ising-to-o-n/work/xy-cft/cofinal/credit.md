# 扣去交叉行成本后的三方信息

**原格定理，研究推导待复核。** 取三维零场自由 XY 在 $\beta_\chi$ 的平面量子态，用[相切盘](board.md)的平均熵、$a=\sqrt2R$、$D(R),D_*(R),J(R)$。所有组共用同一平移和转角。设 $B_{ij}=B+(2ai,2aj)$，$B=B_{00}$。每盘的总相关记为
$$
 \mathcal T(R)=\lim_{n\to\infty}\frac1{n^2}
 \left[n^2 D(R)-S\left(\bigcup_{i,j=1}^n B_{ij}\right)\right].
$$
两条射线 $L,U$ 分别由 $B_{-j,0}$ 和 $B_{0,j}$、$j\ge1$ 组成。记
$$
 I_3(B:L:U)=I(B:L)+I(B:U)-I(B:L\cup U)
$$
为有号三方信息，每一项按有限前缀取上确界，均不超过 $2D(R)$。则
$$
 \boxed{\quad
      D_*(R)\le 2J(R)-\mathcal T(R)\le I_3(B:L:U).
       \quad}                                                       \tag{1}
$$
这把共终上界的目标缩到了三块间的**冗余**。例如若相离块的熵只有逐对切口的贡献，则右端为零。尚未证实际 XY 的右端有共终上界。这里 $\mathcal T$ 只表示总相关，与标准柱曲率无关。

## 波带隔开的两侧

先用[交替凸凹的条带](strip.md)中一般的 $a,f,d$，写 $s_f(\infty)=\lim_{w\to\infty}s_f(w)$。取水平投影 $(0,\ell)$，$\ell$ 是 $2a$ 的倍数。将宽度参数 $d$、轮廓 $f$ 的条带 $X$ 置中，上下分别贴宽度参数 $w$、轮廓 $-f$ 的条带 $A,C$。上面再贴同宽 $w$、轮廓 $f$ 的 $A'$。例如 $X$ 的上沿是 $d/2+f(x)$，$A$ 的上沿是 $d/2+w-f(x)$。取 $w>2\|f\|_\infty$。则
$$
 \boxed{\quad
  \lim_{w\to\infty}\lim_{\ell\to\infty}
             \frac{I(A:C)}{\ell}=s_f(\infty)-s_f(d).
       \quad}                                                       \tag{2}
$$
固定宽度时涉及的熵率均由沿周期拼接的次可加性存在。$f$ 与 $-f$ 平移半周期后相同，熵率相等。下界由 $S(A\cup C)\le S(A\cup X\cup C)+S(X)$，除以 $\ell$ 后两次取极限即可。

上界用弱单调性 $S(A\mid C)+S(A\mid X\cup A')\ge0$，得
$$
 \begin{aligned}
 I(A:C)&\le S(A)+S(A\cup X\cup A')-S(X)-S(A')+I(X:A'),\\
 \lim_{\ell\to\infty}\frac{I(A:C)}{\ell}
   &\le s_f(d+2w)-s_f(d)+\lim_{\ell\to\infty}\frac{I(X:A')}{\ell}.
 \end{aligned}
$$
最后一项随 $w\to\infty$ 趋零，可直接用[任意斜矩形的整个外部上界](../modular/mean.md#共同的尺度代价)。具体取 $0<\epsilon<1/4$，将 $X$ 沿水平方向分成投影长 $w$、间隙 $\epsilon w$ 的各段 $X_i$，两端余量至多 $O(w)$。去掉间隙和余量至多损失被去掉区域的两倍熵，按单点熵及平移平均至多为 $C_{d,f}(\epsilon\ell+w)$。对余下的并用链式公式，
$$
 I\left(\bigcup_i X_i:A'\right)
      \le\sum_i I\left(X_i:A'\cup\bigcup_{j<i}X_j\right)
      \lesssim_\epsilon (1+\ell/w)w^\gamma,\qquad 0<\gamma<1.
$$
每个 $X_i$ 可放进边长 $w$ 的同向方形，$w$ 足够大时其余所用区域都在方形正比例距离外。这里用该页的 $V_j\lesssim 2^{j\gamma}$，由 $\sum_{l\le j}V_l\lesssim P_j$ 得到。除以 $\ell$ 后依次令 $\ell,w$ 趋于无穷，最后令 $\epsilon\downarrow0$，得 (2)。这一步只需严格次一次幂，未用二进压强均值。

## 每行内部和行间

回到[黑白相切圆盘的轮廓](board.md#相邻圆弧)，即 $d=a$。以 $H_m$ 记连续 $m$ 行黑盘、每行连续 $n$ 盘的熵除以 $n$ 后在 $n\to\infty$ 的极限。矩形格数方向上的次可加性给
$$
 H_1=D(R)-J(R),\qquad
 \lim_{m\to\infty}H_m/m=D(R)-\mathcal T(R).
$$
第一式也直接由一行从左往右添加圆盘和互信息的递增极限得到。第二式中，任意 $m\times n$ 的矩形每盘熵的下确界与正方形的极限相等，只需用矩形平铺大正方形，对余下的边条逐盘次可加。

把一行黑盘与紧邻的前 $m$ 行作互信息。其间的一条白行波带正好隔开两组黑盘，在 (2) 中取作 $X$。固定 $m$ 可使 $w$ 足够大，将两组都置于 $A,C$，长度取 $\ell=2an$，按黑盘中心选择水平端点。由数据处理和 (2)，
$$
          H_1+H_m-H_{m+1}
                \le 2a[s_f(\infty)-s_f(a)].
$$
对 $m$ 从一开始作算术平均，得
$$
          \mathcal T(R)-J(R)\le 2a[s_f(\infty)-s_f(a)].             \tag{3}
$$
另一方面，[每行支付一次的上界](board.md#只付一行的互信息)给 $D(R)\le 2a s_f(a)+J(R)$，而[条带长度上界](strip.md#从半平面回到条带)给 $2a s_f(\infty)\le\pi R s_*$。三者相加即为 (1) 左侧不等式。

最后将黑盘逐行从上至下、每行从左至右读入。对任意固定 $k$，除去最上和最左各 $k$ 行或列，每盘的前驱包含其左、上两条射线各自前 $k$ 盘。链式公式与数据处理给 $\mathcal T(R)\ge I(B:L\cup U)$，其中先送方形边长趋无穷，再送 $k\to\infty$。因 $I(B:L)=I(B:U)=J(R)$，得到 (1) 右侧不等式。
