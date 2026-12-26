# 两枚相近的腿只需三分之一次本地亏损

**研究推导，待复核。** 采用[不同磁窗的乘积界](four.md)的三维最近邻自由 XY、$\beta_\chi$，沿用其 $S,a,d,A_r,D_r,\widehat G,\mathcal D$。另取一项历史量
$$
             B'_r=r^{-3}X_r^2 D_r\asymp r^3 d(f_r).
$$
这里 $f_r$ 是 $Q_r$ 的概率窗。$d$ 是未按方差除的四阶亏损，$D$ 已除。特别 $d(f_r)$ 具有四次齐次性。

## 有一对测试窗相同

对任意有限铁磁 XY 图的非负窗 $f,g$，
$$
   S(f,f;g,g)
       \le 4^{2/3}\,d(f)^{1/3} S(f,g;g,g)^{2/3}.                    \tag{1}
$$
事实上写 $c=S(f,f;g,g)$。由[两对内的 Cauchy](four.md#不同方向可以各自付费)，
$$
        c^2\le4 S(f,f;f,g)S(f,g;g,g)
             \le 4 \sqrt{d(f)c}\,S(f,g;g,g).
$$
除去 $\sqrt c$ 即得，包括零值。对 $S(f,g;f,g)$ 亦然，因它的平方至多为 $S(f,f;f,g)S(f,g;g,g)$。

现在取 $g=f_R$，$f$ 可以是 $Q_{2R}$ 上任意概率窗。平移不变性及逐项非负性给
$$
                       S(f,g;g,g)\lesssim d(f_R).                    \tag{2}
$$
确实固定 $f$ 的位置，所有腿共同平移 $Q_R$ 中的均匀向量。后三枚概率权各由 $C f_{3R}$ 支配，第一枚再作平移平均，同样付 $C f_{3R}$。最后用 $d(f_{3R})\lesssim d(f_R)$。不必要求第一枚腿有密度上界。

## 按原亏损除的近对角尾

若 $1\le r\le R$，用四个独立均匀位置，有
$$
 \boxed{\quad
      \frac{\mathbb E_{\rm pos}
          [\mathbf1_{\{|i-j|\le r\}}\mathcal D(i,j,k,l)]}{D_R}
       \ \lesssim\ (r/R)^2
                    \left(\frac{B'_r}{B'_R}\right)^{1/3}.
 \quad}                                                            \tag{3}
$$
事实上将 $i,j$ 放到同一 $O(r)$ 格胞，两个小窗各付体积比 $(r/R)^3$，格胞数至多 $C(R/r)^3$。余下两枚用 $g$。同色亏损是一个 $S(f,f;g,g)$ 和两个 $S(f,g;f,g)$ 的和。合用 (1)、(2)，左侧至多
$$
        C (r/R)^3\,\big(d(f_r)/d(f_R)\big)^{1/3},
$$
与 (3) 一致。$r$ 接近 $R$ 时直接用固定倍率比较。仍可把实际颜色任意指定后取绝对值。

更强地，$1\le r,s\le R$ 时有
$$
 \boxed{\quad
      \frac{\mathbb E_{\rm pos}
       [\mathbf1_{\{|i-j|\le r,\ |k-l|\le s\}}
            \mathcal D(i,j,k,l)]}{D_R}
       \ \lesssim\ (rs/R^2)^2
                    \left(\frac{B'_r B'_s}{(B'_R)^2}\right)^{1/3}.
 \quad}                                                            \tag{4}
$$
用 $r,s$ 两套格胞，$f,h$ 分别为从各套中均匀选出的胞的概率窗，二者独立。每个胞的位置和固定倍数扩张均位于 $Q_{CR}$ 内，且 $\mathbb E f,\mathbb E h\le C f_{CR}$。三种 $S$ 先在这两个随机窗上统一付
$$
     2\sqrt{S(f,f;f,h) S(h,h;h,f)}.
$$
对胞选择再用 Cauchy。第一项平均只须把 $h$ 换成 $C f_{CR}$。对固定 $f$，
$$
  S(f,f;f,f_{CR})^2
      \le d(f) S(f,f;f_{CR},f_{CR})
      \lesssim d(f_r)^{4/3} d(f_R)^{2/3},
$$
末步为 (1)、(2)。第二项同理。故两对相近所收的体积比为 $(rs/R^2)^3$，其余至多付
$C(d(f_r)d(f_s)/d(f_R)^2)^{1/3}$，即 (4)。

由[加权纪录的计数](four.md#此类纪录有正下密度)，存在固定 $\epsilon>0$ 及下密度严格为正的二进尺度，使
$$
                 B'_l/B'_R\lesssim(l/R)^\epsilon\qquad(1\le l\le R).
$$
该证明原样适用，因为所用的正比例尺度上 $D_R$ 有正常数下界。设 $0<\eta<\epsilon/3$，这批纪录上有
$$
 \mathbb E_{\rm pos}
   \left[\Big(\frac{R^2}{(1+|i-j|)(1+|k-l|)}\Big)^{2+\eta}
        \mathcal D(i,j,k,l)\right]\lesssim_\eta D_R .
$$
将两组距离独立分壳后直接用 (4) 即得。特别，对 $0<\delta\le1$ 且 $\delta R\ge1$，即使在每一对 $\delta R$ 近距事件上乘以 $X_R/X_{\lfloor\delta R\rfloor}$，仍各有 $O(\delta^{\epsilon/3})$ 的增益，因为[滑动红外](../../infrared/scale.md)只需一次 $\delta^{-2}$。
