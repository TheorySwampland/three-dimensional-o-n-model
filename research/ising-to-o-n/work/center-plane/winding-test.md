# 普通自由盒中心的单个周期绕数检验

固定 $N\ge5$、$\beta>0$ 且 $m_*(\beta)=0$，特别可取 $\beta_{\rm ord}$ 或 $\beta_*$。用 $g$ 记[单平面的体化学势增压](../continuity/density-energy.md)，$g_L,E_L$ 为周期边长 $L$ 的正方截面、时间无限时的增压和相对首能量。$W$ 为[零场周期立方体](../continuity/heat-cost.md#二立方体中单个绕数事件)上同一平面沿时间的净绕数。这里的试验图取周期，待识别的极限取普通自由立方盒固定原点。以下为研究证明，待复核。

## 一　等价的速率

取 $L$ 为二次幂，所有对数均为自然对数。记
$$
       q_L=\lceil L\sqrt{\log L}\rceil,\qquad
       u_L=\frac{(\log L)^{3/2}}{L},\qquad
       \Delta E_L(j)=E_L(j)-E_L(j-1).
$$
下列五项等价，
$$
 \boxed{\begin{aligned}
  &\frac{2g(\mu)}{\mu^2}\log(1/\mu)\longrightarrow0
                                                  &&(\mu\downarrow0),\\
  &\Delta E_L(q_L)/u_L\longrightarrow\infty,\\
  &E_L(q_L)/\log^2 L\longrightarrow\infty,\\
  &-\log\Pr(W=q_L)/(L\log^2 L)\longrightarrow\infty,\\
  &-\log\Pr(|W|\ge q_L)/(L\log^2 L)\longrightarrow\infty .
 \end{aligned}}                                                       \tag{1}
$$
若有任一项，则[普通自由立方盒](tilt-cost.md#结论) $[-n,n]^3$ 在固定原点沿**所有整数半径**局部收敛到唯一平移不变 Gibbs 态。没有断言自由盒收敛反推 (1)。这里要求的绕数概率衰减弱于[非高斯性的三次压强条件](../continuity/charge-test.md#一全尺度检验的额外结论)。实际临界点的 (1) 仍未证明。

### 从体增压到有限荷

令 $f_L(u)=2g_L(u)/u^2$，$f(u)=2g(u)/u^2$。有限时间先按[条件圆周的倍增](../continuity/charge-ordered.md#一同时放大角偏移和单点扰动)取零单点扰动，再送时间趋于无穷，得 $f_L(u)\le f_L(2u)$。设 (1) 第一行成立。把任意 $0<u\le L^{-1/3}$ 倍增到 $v\in[L^{-1/3},2L^{-1/3}]$。由[直接切边](../continuity/charge-band.md#一从体压强到整段边际能量)，
$$
      f_L(u)\le f(v)+C/(L v^2)=o(1/\log L)
$$
对全部这些 $u$ 一致。取任意固定 $B>0$，对偶式给
$$
     E_L(q_L)\ge B u_L q_L-L^2 g_L(Bu_L)
                             \ge (B-o(1))\log^2 L .
$$
故有第三行。由荷凸性，$\Delta E_L(q_L)\ge E_L(q_L)/q_L$ 又给第二行。

### 从最后一荷回到体增压

反过来只假设第二行。对每个固定 $B\ge1$，充分大 $L$ 时 $g_L(Bu_L)$ 的最优荷小于 $q_L$，故
$$
                   g_L(B u_L)\le B u_L q_L/L^2 .
$$
用[平滑反射 (1)](../continuity/charge-reflect.md#结论)，取 $v_L=3B u_L/4$，得
$$
      g(v_L)\le (B+C+o(1))\log^2 L/L^2,\qquad
     \limsup_L f(v_L)\log(1/v_L)\le C'(1/B+1/B^2) .
$$
$C,C'$ 与 $B$ 无关。相邻 $v_L$ 的比趋于 $1/2$，用 $g$ 不减填满间隙，再送 $B\to\infty$ 即证第一行。此处若直接切边，余项为 $O(1/L)$，大于所需量级。

### 从能量到单个事件

对上述两种概率中的任一种 $p$，有
$$
          \tfrac12 L E_L(q_L)-C L\log^2 L
           \le-\log p\le L E_L(q_L)+C L\log^2 L .
$$
由[热迹与首能量比较 (3)](../continuity/heat-cost.md#二立方体中单个绕数事件)取 $b=L/2$。故最后三行等价，完成 (1)。

## 二　有空缺尺度的充分条件

可以只检验一列递增的偶数 $L_j\to\infty$。令
$$
                 D=\limsup_j\frac{\log L_{j+1}}{\log L_j}<\infty .
$$
只要 (1) 后四行之一沿这列成立，仍有普通自由立方体固定中心的全列收敛。此处不主张第一行仍与稀疏检验等价。

另有带明确常数的版本。将试验荷数改为
$\widetilde q_L=\lceil L\log L\rceil$，取 $p_L$ 为 $W=\widetilde q_L$ 的概率，或 $|W|\ge\widetilde q_L$ 的概率。下述任一条件都足够，
$$
   \boxed{\qquad
         \liminf_j\frac{-\log p_{L_j}}{L_j\log^3 L_j}>32D
          \qquad\text{或}\qquad
         \liminf_j\frac{L_j\Delta E_{L_j}(\widetilde q_{L_j})}
                            {\log^2 L_j}>32D .
         \qquad}                                                     \tag{2}
$$

**证明。** 反设有原点异常的半径列 $n$。由[端面与体增压 (3)](tilt-cost.md#结论)，可抽列使任意固定 $0<b'<1/2$ 均有
$$
         f(\mu)\ge (1/8-o(1))/\log n
                      \quad(n^{-b'}\le\mu\le1).
$$
固定 $0<\alpha<b<b'<1/2$ 且 $b/\alpha>D$。对所有充分大的 $n$，区间 $[n^\alpha,n^b]$ 必含某个 $L_j$，取其中最小者即可。在整个区间的全部偶数 $L$ 上，用平滑反射得
$$
         g_L(u)\ge
           \frac{(1-\epsilon)^2(1-o(1))u^2}{16\log n}
             -C_{\epsilon,\beta,N}\frac{\log^2 L}{L^2} ,               \tag{3}
$$
其中要求 $n^{-b'}\le(1-\epsilon)u\le1$，$\epsilon>0$ 充分小且固定。

先取 $u=B u_L$，则 (3) 的第一项至少为 $c\alpha B^2\log^2 L/L^2$。选固定 $B$ 充分大，得 $g_L(u)>u q_L/L^2$。故 $\Delta E_L(q_L)\le B u_L$。再由 $E_L(q_L)\le q_L\Delta E_L(q_L)$ 和概率下界，(1) 后四行都不可能沿已给序列成立。

对 (2)，任取 $K>32D$。可选上面各常数使 $\alpha>16/K$，再取 $\epsilon$ 足够小使 $(1-\epsilon)^2\alpha K>16$。取 $u=K\log^2 L/L$。这次 (3) 的余项是 $o(\log^3 L/L^2)$，故 $g_L(u)>u\widetilde q_L/L^2$。于是
$$
      \Delta E_L(\widetilde q_L)\le K\log^2 L/L,\qquad
      -\log p_L\le L\widetilde q_L\Delta E_L(\widetilde q_L)
                        +C L\log^2 L\le (K+o(1))L\log^3 L .
$$
在每个这样的区间都成立。让 $K\downarrow32D$，两个下极限均至多 $32D$，证毕。

因此若固定中心出问题，连续的一整段横截面都会有异常便宜的绕数。这一推论仅使用固定原点收敛失败所给的压强下界，没有在原自由盒上移动根或平均半径。
