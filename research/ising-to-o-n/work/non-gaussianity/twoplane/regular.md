# 任意有限分量的二荷纪录给出普通增长

**研究推导，待复核。** 用[优化辅助偶极](envelope.md)及[远端平均](average.md)的三维临界球面模型。$N\ge2$ 固定有限，选态为 $\beta_*$ 的平移不变态。$G(x)=\langle z_0\bar z_x\rangle$，$g_r=G(re_1)$，$K(x)=\langle z_0^2\bar z_x^2\rangle$，$b_r=\sqrt{K(re_1)}$，$q_r=b_r/g_r$，$X_r=\sum_{Q_r}G$。固定 $3/2<\rho<3$ 与 $C_0<\infty$，写 $B(r)=\max_{1\le l\le r}(l/r)^\rho b_l$。只在当前二进半径 $R$ 要求 $B(R)\le C_0 b_R$。

## 结论

不假设磁场 Wick 性或一般球面模型的增边单调性。对所有 $1\le r\le R$，
$$
 \boxed{\qquad
    q_R\lesssim \frac{B(r)}{g_r},\qquad
    g_r\lesssim (R/r)^\rho g_R,\qquad
    X_R\asymp R^3g_R,\qquad
           \frac{X_r}{X_R}\lesssim (r/R)^{3-\rho}.
 \qquad}                                                            \tag{1}
$$
特别地，两个二荷合格端点之间有 $q_R\lesssim q_r$。证明先保留普通轴值自身，不使用盒和作归一。关键是一根普通远腿在固定倍率壳上平均时可按**轴值**计费。

另有固定 $0<\epsilon<C$，设 $S_R=\{u:\epsilon R\le |u|_\infty\le C R\}$，则
$$
 \boxed{\qquad
      \sum_{u,v\in S_R}H_{uv}(0)\asymp R^6 g_R b_R,
                    \qquad H_{uv}(x)=C(2x-u-v).
 \qquad}                                                            \tag{2}
$$
这里式中作为函数的 $C$ 是[带号标签矩](../../large-charge/labelexchange.md)。对任何近端 $u$、远端 $v$ 满足 $s=|u|\vee1\le R,\ cR\le |v|\le C'R$，有
$$
              H_{uv}(0)\lesssim_{c,C'} g_R B(s).                   \tag{3}
$$
空间距离除另注外都用最大范数。

## 只用带标签交换取得四盒差

由[二荷纪录处的普通轴值 (6)](envelope.md#二荷纪录处的普通轴值)，$g,b$ 在 $R$ 的每个固定倍率可比。因而 (2) 上界由[相近两腿的逐点估计](average.md#从近端换到一座可平均的盒)得到。以下在[有序二访的四盒论证](../../large-charge/orderhit.md#一个局部的四点判据)中把 Wick 近似换成一个有限图不等式。

取四盒中心
$$
      x_0=0,\qquad y_0=Re_1,\qquad
      u_0=\alpha R e_1,\qquad v_0=(1+\alpha)R e_1 ,
$$
$\alpha>0$ 为小固定二进比例，各盒半径 $\delta R$，$\delta\ll\alpha$。按各盒独立均匀取 $x,y,u,v$，平均记作横线。记
$$
       F_{uv}=C(x-y+u-v),\qquad
       J_{uv}=C(2x-2y+u-v).
$$
与 $G_{xy},K_{xy}$ 相同，表中各位置是标签，带异号的同点也不约去。由轴向倍增和[轴点邻域反射差](../../large-charge/endpointspread.md)取 $\delta$ 足够小，有
$$
       G_{xy}\asymp g_R,\quad K_{xy}\asymp b_R^2,\quad
            G_{xu},G_{yv}\ge c\,g_{\alpha R}\ge c' g_R/\alpha .
$$
末步用[逐点尺度比较 (6)](../../continuity/prediction.md#逐点的尺度比较)。这里 $c,c'$ 与 $\alpha$ 无关，选完 $\alpha$ 后可再缩小 $\delta$。所有距离至少 $R/2$ 的普通配对至多为 $g_{R/2}\le C g_R$，$C$ 亦与 $\alpha$ 无关。

用[空背景四标签式 (1)](../../large-charge/labelexchange.md#三角不等式)，
$$
  \sqrt{F_{vu}}\ge
           \sqrt{G_{xu}G_{vy}}-\sqrt{G_{xy}G_{vu}},\qquad
  \sqrt{F_{uv}}\le
           \sqrt{G_{xy}G_{uv}}+\sqrt{G_{xv}G_{uy}} .
$$
取 $\alpha$ 充分小便得 $F_{vu}-F_{uv}\ge c g_R^2$。无需将 $K_{xy}/G_{xy}$ 换成常数。下文常数可依赖已经固定的 $\alpha,\delta$。

取 $S_R$ 包含上述各盒之间所有位移且离开零，令
$$
                   I=\frac{\sum_{u,v\in S_R} H_{uv}(0)}
                                 {R^6 g_R b_R}.
$$
从不同的三盒中指定一个双荷端及另两个普通端，将双荷端平移至零后，每个位移对至多有 $C R^3$ 个原像。因此这种三点的平均至多 $C I g_R b_R$。由[带背景六点式 (2)](../../large-charge/labelexchange.md#三角不等式)，
$$
    \left|\sqrt{G_{xy}J_{uv}}-\sqrt{K_{xy}F_{uv}}\right|
                        \le\sqrt{H_{yv}(x)H_{xu}(y)}.
$$
在四盒上 $H\lesssim b_R g_R$、$F\lesssim g_R^2$、$J\lesssim b_R^2 g_R$，由[分离多点 (1)](envelope.md#分离多点)。乘两平方根之和，除以 $G_{xy}$，平均并用 Cauchy–Schwarz，得
$$
 \begin{aligned}
       \overline{|J_{uv}-(K_{xy}/G_{xy})F_{uv}|}
                        &\lesssim g_R b_R^2 I,\\
       \overline{J_{vu}-J_{uv}}
                        &\ge g_R b_R^2(c-C I).
 \end{aligned}                                                      \tag{4}
$$
第二式也对交换后的两个普通端用了首式。

## 在同一条普通桥上读两处

取[单链次序恒等式 (3)](../../large-charge/orderhit.md#单链的次序恒等式)的 $\mu_{uv},P_p$。以 $d\nu=g_R^{-1}\overline{d\mu_{uv}}$ 表只对两个普通端平均的测度，极限质量有界。$T$ 为 $x,y$ 两盒内的 $P_p$ 总和，$m_R=R^3 b_R$。取奇数 $m\ge3$ 满足 $m(3-\rho)>3$。有
$$
      \limsup_{\rm vol}\int T\,d\nu\lesssim I m_R,\qquad
      \limsup_{\rm vol}\int T^m\,d\nu\lesssim_m m_R^m .
$$
第一项由一访及前面的三盒平均上界。对第二项，在任一标记盒取彼此距离至少 $l$ 的 $m$ 个点。用[交替颜色 (4)](../../large-charge/orderhit.md#单链的次序恒等式)并展开平面标签，由[分离多点 (1)](envelope.md#分离多点)，两普通腿各付 $C\sqrt{g_R}$，每个标记付 $C B(l)\lesssim (R/l)^\rho b_R$。随后用[普通桥分格](average.md#普通桥分格)的同一递推，取最外层格胞边长不超过 $\delta R$，两个盒分别处理即可。底层只需 $b_R\gtrsim R^{-\rho}$，由假设保证。

由有序二访恒等式和 Hölder，
$$
   \overline{|J_{vu}-J_{uv}|}
     \lesssim \frac{g_R}{R^6}\limsup_{\rm vol}\int T^2\,d\nu
     \lesssim g_R b_R^2 I^{(m-2)/(m-1)} .
$$
代回 (4) 得 $I\gtrsim1$，即 (2)。所有有限图读数均在固定各点以后取热力学极限。

## 由一根较短的普通腿得出尺度关系

取 $r\le c_0R$，$c_0$ 是远小于 $\epsilon$ 的固定常数，置 $p=r e_1$。由[同号三角](../../large-charge/tensorhardy.md#一个双荷与两个普通端)，
$$
         g_r H_{uv}(0)
          \le 2G(u)H_{pv}(0)+2G(v)H_{pu}(0).
$$
在 $u,v\in S_R$ 求和。由[远端壳平均 (1)](average.md#结论)覆盖固定多个相邻壳，利用当前 $R$ 的 $g$ 固定倍率比较，得
$$
        g_r R^6 g_R b_R
                      \lesssim R^6 g_R^2 B(r).
$$
$r>c_0R$ 时直接用固定倍率比较。这证明 (1) 第一式。因 $B(r)\le(R/r)^\rho B(R)$，得 (1) 第二式。用 $G(x)\le g_{|x|}$ 在 $Q_r$ 中求和，$3-\rho>0$ 使
$$
               X_r\lesssim R^\rho r^{3-\rho}g_R .
$$
另有 $R^3g_R\lesssim X_R$，由[轴值和与盒内和 (6)](../../large-charge/tensorhardy.md#轴值和与盒内和)。这给 (1) 余下结论。

最后证 (3)。若 $s$ 与 $R$ 可比，直接用相近两腿的估计。否则取 $y$ 在 $Re_1$ 附近一个半径为小固定倍数 $R$ 的盒，$G(y)\gtrsim g_R$。同一三角给
$$
             H_{uv}(0)
                \lesssim H_{uy}(0)+\frac{G(u)}{g_R} H_{vy}(0).
$$
在 $y$ 上平均。第一项由远端壳平均至多 $C g_R B(s)$，第二项由相近两腿上界及 (1) 至多 $C g_s b_R\lesssim g_R B(s)$。$u=0$ 时可直接用普通配对上界。这就完成 (3)。
