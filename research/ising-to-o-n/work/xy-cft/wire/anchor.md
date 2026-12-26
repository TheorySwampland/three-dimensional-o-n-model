# 一端有近腿比较时的相对低阶时间

**研究推导，待复核。** 取[两枚弱端](pair.md)的三维 $\beta_\chi$、W、有限图和记号。令 $Q$ 为边长 $s$ 的立方体，$d_s=b_s/g_s$，要求[两枚弱端](pair.md)的假设在 $Q$ 成立。$\nu_{xy}$ 是当前图的复单位普通桥，允许是完整的增广桥。对格块 $B$ 写
$$
    H_i=C(2i-x-y),\quad M(i,u)=C(i+u-x-y),\qquad
    D_B=\sum_{i\in B} T_i,\qquad N_B=\#\{i\in B:T_i>0\} .
$$
沿用[两枚弱端](pair.md)的局部原格要求，普通边不得在所用完整邻域内减弱。$x$ 可以是任一弱端。对另一端 $y$ 加以下条件。按每轴二分把 $Q$ 分成八座格块。对每座 $Q_0$ 取一座边长至少 $s/8$ 的立方格块 $V\subset Q$，距 $Q_0$ 至少 $s/8$。对 $i,u\in Q_0$，$l=1\vee|i-u|_\infty$，要求 $G(i,y)>0$ 及
$$
 \begin{aligned}
    \operatorname{Av}_{v\in V} C(2i-y-v)&\le C_* b_s G(i,y),\\
    \operatorname{Av}_{v\in V} C(i+u-y-v)
                 &\le C_* g_s (d_s/d_l) G(i,y).
 \end{aligned}                                                     \tag{A}
$$
不要求 $G(i,x)$ 或 $G(x,y)$ 在某一尺度上有下界。两端都可以离所研究的窗很远，条件只检验 $y$ 的局部混合响应。

## 结论与例子

记 $Z=D_Q/\Gamma_s$，$Z'=N_Q/\Gamma_s$。可任取 $0<\alpha<D_2-2\Delta$，令 $\kappa=\alpha/(3+\alpha)$。则
$$
 \boxed{\begin{aligned}
  \int [Z\mathbf1_{\{Z\le t\}}+Z'\mathbf1_{\{Z'\le t\}}]\,d\nu_{xy}
         &\lesssim t^\kappa \int Z\,d\nu_{xy} &&(0<t\le1),\\
  \int Z^p\,d\nu_{xy}&\lesssim_p \int Z\,d\nu_{xy}
                                  &&(1-\kappa<p<\infty).
 \end{aligned}}                                                     \tag{1}
$$
低阶 $1-\kappa<p\le1$ 也可将左侧的 $Z^p$ 改成 $(Z')^p$。特别有
$$
                   \nu_{xy}\{Z\ge c\}\asymp\int Z\,d\nu_{xy} .       \tag{2}
$$
这里 $c>0$ 是充分小的固定数。

以下两种图及端点满足 (A)。

* $y$ 是一枚与 $Q$ 的距离在 $[s,3s]$ 内的普通点。此时 $G(i,y)\gtrsim g_s$，第一项见[分离三点](pair.md#两枚端点可在窗内或取场点)。第二项用[增广图的一近一远 (4)](../pressure/ghost.md#增广图内的输入)，把 $v$ 当作远点并由三点上界保留另一根远腿 $y$。
* $y=\star$，且在 $Q$ 内有 $m_i\ge c_0 w$。这里 $w$ 是外部同向场情形的 $W_{\lfloor N/8\rfloor}$ 或齐次场上界情形的 $M(h_0)$，取 $w>0$。第一项用[局部读数 (2)](../pressure/net.md#同一尺度的输入)，第二项用[一根外腿的裂腿 (5)](../pressure/holder.md#保留一根外腿的裂腿界)。

说明这些引用在两种场下都可以使用。用 Ginibre 将普通图补满，在齐次场上界情形还增至齐次场。在 $l\ll s$ 时以 $v$ 作[共同锚点](../pressure/holder.md#保留一根外腿的裂腿界)。只用到 $a=i,u$ 时的 $C(2a-y-v)\lesssim b_s G(i,y)$ 以及距 $a$ 在 $l$ 量级的辅助普通点 $z,z'$ 上的
$$
    C(2a-v-z)\gtrsim g_s b_l,\qquad
    C(v+z-a-z')\lesssim g_s(G_\infty(z,z')+g_l) .
$$
这两式分别用撤场及[两枚近腿 (1)](../pole/lattice.md#结论)、普通 Wick，故与场是否齐次无关。$l\asymp s$ 直接用普通 Wick。上述比较中普通近端和场端下界都在原图使用。

## 弱端只出现一次

沿[普通桥低阶时间 (2)、(3)](../pressure/mass.md#在原测度保留一条配对)，令 $q=1-T$，$G^q$ 为普通桥抽完后的增广图点积，含实际振幅。有
$$
 \begin{aligned}
       0\le\int(G(u,v)-G^q(u,v))\,d\nu_{xy}&\le M(u,v)/2,\\
          \int T_i G^q(u,v)\,d\nu_{xy}
                      &\le C(2i+u-x-y-v)/2 .
 \end{aligned}                                                      \tag{3}
$$
证明只用有限图切口及 Ginibre。所有标签分别保留，$u=i$ 也允许。对第二项，不把 $x,y$ 同时放入一枚非负源后估计。取
$$
             P=2i+u-x-y-v,\qquad D=i-y .
$$
在 $P-D=i+u-x-v$ 中从 $v$ 读[差向开迹](../../large-charge/dipole.md#输入和交换)，终点只可能是 $i$ 或 $u$，因此
$$
     C(P)G(i,y)
           \le M(i,u) C(2i-y-v)+H_i C(i+u-y-v).
$$
共轭或同点时仍逐枚计。按 $V$ 平均并用 (A)，得
$$
    \int T_i\operatorname{Av}_{v\in V}G^q(u,v)\,d\nu_{xy}
          \lesssim b_s M(i,u)+g_s (d_s/d_l) H_i .                   \tag{4}
$$
特别右边两项中，任意弱端 $x$ 始终只与原来的 $y$ 一起出现。这允许在之后的所有平均中用[双窗到一访 (4)](pair.md#两枚端点可在窗内或取场点)。

## 小格内平均

取 $1\le r\le s/16$，每座 $Q_0$ 由边长 $r$ 的立方格块 $B$ 有界重叠覆盖，贴边用平移。以 $v$ 所属的格块 $V$ 与 $B$ 所在的 $Q_0$ 对应，记
$$
                 L_B(q)=\operatorname{Av}_{u\in B,v\in V}G^q(u,v).
$$
由未削弱的完整邻域及撤场，$L_B(1)\ge c g_s$。称路为低响应，若至少一座 $B$ 有 $L_B(q)<c g_s/2$。按 (3) 第一式，
$$
 \begin{aligned}
  \nu_{xy}\{\text{低响应}\}
   &\lesssim g_s^{-1}\sum_B
               \operatorname{Av}_{u\in B,v\in V}M(u,v)\\
   &\lesssim (s/r)^3\,g_s^{-1}
                      \operatorname{Av}_{u,v\in Q} M(u,v)
     \lesssim (s/r)^3 \int Z\,d\nu_{xy}.
 \end{aligned}                                                      \tag{5}
$$
第二行先用 $B$ 的有界重叠和 $|V|\gtrsim|Q|$，再在整个 $Q$ 上用双窗合并。

对于其余的路，先将 (4) 在 $i\in B$ 求和并对 $u\in B$ 平均。因为
$$
          \sum_{i\in B}\operatorname{Av}_{u\in B}M(i,u)
                 \lesssim d_r^{-1}\sum_{i\in B}H_i ,
$$
这时用的是同一张图、同两枚端点在**小格块**上的双窗合并。故由 (4)，
$$
    \int D_B\mathbf1_{\{L_B(q)\ge c g_s/2\}}\,d\nu_{xy}
      \lesssim \frac{d_s}{d_r}\sum_{i\in B}H_i .
$$
这里对 $l\le r$ 用 $d_s/d_l\lesssim d_s/d_r$。因 $\sum_{i\in Q}H_i=2\Gamma_s\int Z\,d\nu_{xy}$，加回低响应及各格块，得到
$$
 \int Z\mathbf1_{\{Z\le t\}}\,d\nu_{xy}
   \lesssim [t(s/r)^3+(r/s)^\alpha]\int Z\,d\nu_{xy}.
$$
取 $r=\lceil s t^{1/(3+\alpha)}\rceil$，若其大于 $s/16$ 先用总量。比 (1) 多出的仅是取整时的 $s^{-\alpha}$ 项。

逐步消去此项同[低阶尾界](../pressure/fractional.md#按目标的覆盖数计费)。给定步列，访问到的每一点都有平均时间至少一个固定正数。窗内总邻强有统一上界，第二种场中 $h_0$ 由单点磁化下界也有统一上界。故同一估计适用于 $Z'$ 的下尾，且 $t\Gamma_s\ge1$ 时 $s^{-\alpha}\lesssim t^\kappa$，反之左边算 $Z'$ 时为零。在 $Z'\le1$ 分档即有低阶矩上界，$Z'\ge1$ 直接用一阶。再由
$$
       \nu_{xy}\{Z'>t\}\lesssim
                  t^{\kappa-1}\int Z\,d\nu_{xy}
                 \qquad(0<t\le1)
$$
将 $Z\le t$ 分成 $Z'\le t$ 和 $Z'>t$ 两部分，得到 (1) 第一式。高阶用[相对上矩 (1)](pair.md#结论)。去掉时间低于小固定阈值的部分后保留一半以上的一次积分，再用二次矩和 Cauchy 即得 (2)。

上面若 $y=\star$，则 (1) 中的低阶矩和时间下尾读的是完整普通桥。在 $\star$ 首次到达即停时，低阶矩的上界当然保留，但右端仍是完整桥的一次矩。若两端在完整区域外都可任意弱，现有的[一访平均](pair.md#结论)足以给 (A) 第一式在 $i$ 平均后的版本，尚未得到此处需用的逐点比值。
