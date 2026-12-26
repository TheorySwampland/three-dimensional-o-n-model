# 四倍观测距离的立方周期

研究推导，待复核。使用[有限周期薄壳函数](../response/finite.md)及[两盒位移](../response/offset.md)。取 $n=4R$，$R$ 为足够大的二次幂。取
$$
             u=K R^{-2}\log^2(2R)
$$
其中 $K$ 充分大固定，在每个温度上仍取该周期增压等于 $u$ 时的 $h$，写 $M_n$ 为真实磁化。沿用不带温度权的
$$
             I_R(a,b)=\int_a^b\mathbb E_z V_R(\beta;z,u)\,d\beta .
$$
在整个正紧温区，所有半径充分大时都可以在这张同尺度的有限图上做下述两个检验。

## 两端检验

固定有限 $N\ge2$，$a<b$。

* 若 $a\in\mathcal D_N$、$b\notin\mathcal D_N$，则
  $$
            \liminf_R I_R(a,b)/\log(1/u)\ge3/16 .
  $$
* 若 $m_*(a)>0$、$m_*(b)=0$ 且 $N\ge3$，则
  $$
            \liminf_R I_R(a,b)/\log(1/u)\ge7/142 .
  $$

其中任一项都没有对中间温度作假设。第一项特别包含[阈值间遇到可和点](../response/alternative.md#遇到可和点)，第二项是[有序退去](../response/offset.md#结论)。这里用 $4R$ 周期代替 $C R^2$，增压略增。

由[周期压强绝对误差 (2)](../rootwave/strip.md#实场中两张相隔的整层与周期压强的绝对误差)，$K$ 足够大时 $b_{\beta,n}(u)\asymp b_\beta(u)$，确实两份增压在同一个场下相差至多 $u/2$，再用凸性。两对端点的对数差按上述两文所用估计，分别至少为 $(3/16)\log(1/u)-O(1)$、$(\alpha/(1+\alpha))\log(1/u)-O_\alpha(1)$，$0<\alpha<7/135$。因此[有限式 (3)](../response/finite.md#有限体积导数)只须再估长键项的负部。

在两只反射盒的零场比较中，照[棋盘的球面网 (2)](slope.md#只用有限周期的格点下界)，这次取网距 $R^{-1}$，网的大小至多 $C_N R^N$。于是设 $B=Q_{R/8}$、$A=u/h$，
$$
   \Pr\{|\bar s_B|>A(1+2/R)t\}
      \le\min(1,C_N R^N e^{-(t-1)|B|u}),\qquad t>1 .
$$
在 $t-1=(N+2)\log R/(|B|u)$ 处分开积分，得 $\langle|\bar s_B|^2\rangle_0\le A^2(1+C/R)$，因为 $|B|u\gtrsim R\log^2 R$。有场项由镜面反射正性至少为 $M_n^2\ge A^2$。所以
$$
        \mathbb E_z D_{z,n}\ge-C/R,\qquad
                \frac{3\mathbb E_z D_{z,n}}{R hM_n}
                             \ge-C/\log^2 R .
$$
这里两盒均留在周期的反射半侧，装置半径 $\lfloor R/5\rfloor$ 的两处支撑也无跨边。积分并令 $\alpha\uparrow7/135$ 即证。上式使用格内两只有限小盒的总自旋尾，没有要求对三维周期的零模方向给出密度渐近。
