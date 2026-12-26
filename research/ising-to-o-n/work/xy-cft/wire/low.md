# 任意两枚弱端的普通桥有低于一次的相对时间矩

**研究推导，待复核。** 三维最近邻自由 XY 取 $\beta_\chi$，假设[非零全格距磁极限 W](../normalization.md)。取[两枚弱端](pair.md)中完整内区的立方格块 $Q$ 和任意两枚普通端 $x,y$。包括文中两种增广图，不要求 $x,y$ 有任何响应下界。普通桥 $\nu_{xy}$ 的质量为 $G(x,y)$。写
$$
 \begin{aligned}
    Z&=\frac1{\Gamma_s}\sum_{i\in Q}T_i,\qquad
    Z'=\frac1{\Gamma_s}\sum_{i\in Q}\mathbf1_{\{T_i>0\}},\\
    h_i&=C(2i-x-y),\qquad M(i,u)=C(i+u-x-y),\qquad
    H=\int Z\,d\nu_{xy}=\frac1{2\Gamma_s}\sum_{i\in Q}h_i .
 \end{aligned}
$$
用[两路共同标记](root.md)去掉[有近腿时的低阶矩](anchor.md)中对另一端的要求。取
$$
 0<\alpha<D_2-2\Delta,\qquad 0<\zeta<(3-2D_2)/3,\qquad
 \kappa=\frac{\alpha\zeta}{3(1+\zeta)+\alpha\zeta}.
$$
则有
$$
 \boxed{\begin{aligned}
       \int [Z\mathbf1_{\{Z\le t\}}+Z'\mathbf1_{\{Z'\le t\}}]\,d\nu_{xy}
               &\lesssim t^\kappa H &&(0<t\le1),\\
       \int Z^p\,d\nu_{xy}
               &\lesssim_p H &&(1-\kappa<p<\infty).
 \end{aligned}}                                                      \tag{1}
$$
同样可在第二式中用 $(Z')^p$，$1-\kappa<p\le1$。特别存在固定 $c>0$ 使
$$
            c H\le\nu_{xy}\{Z\ge c\}\le c^{-1}H .                   \tag{2}
$$
各式均可对两端的非负混合权逐项相加。令 $c$ 趋零时，(2) 的上界未保证一致。

## 辅助端只需平均控制

证明只须固定两枚点端。取 $H>0$。如[一端有近腿比较时](anchor.md#小格内平均)，把 $Q$ 每轴二分，对每个分块 $Q_0$ 取距它至少 $s/8$ 的边长至少 $s/8$ 的格块 $V\subset Q$。记
$$
       A=G(y,Q),\quad
       F_i=\operatorname{Av}_{v\in V} C(2i-y-v),\quad
       B_{iu}=\operatorname{Av}_{v\in V} C(i+u-y-v),
$$
$G(y,Q)$ 按概率平均。由[弱窗下界](pair.md#两枚端点可在窗内或取场点)，$G(i,y)\gtrsim A$，且 $G(y,V)\lesssim A$。此处 $A>0$，否则普通 Wick 给 $H=0$。在 $Q$ 对 $y,v$ 两端用[一访上界 (1)](pair.md#结论)并对 $V$ 平均，得
$$
                        \sum_{i\in Q}F_i\lesssim n b_s A,
                          \qquad n=|Q| .                            \tag{3}
$$

取 $1\le r\le s/16$，以有界重叠的边长 $r$ 的小格块 $U$ 覆盖每个 $Q_0$，保持 $U\subset Q_0$，写 $d_r=b_r/g_r$。每座小格块使用[双窗合并 (4)](pair.md#两枚端点可在窗内或取场点)两次，弱端分别为 $y,v$ 和 $x,y$，有
$$
 \begin{aligned}
  d_r\sum_{i\in U}\operatorname{Av}_{u\in U}B_{iu}
                                &\lesssim\sum_{i\in U}F_i ,\\
  d_r\sum_{i\in U}\operatorname{Av}_{u\in U}M(i,u)
                                &\lesssim\sum_{i\in U}h_i .
 \end{aligned}                                                       \tag{4}
$$
给 $K\ge1$，把在任一所属 $U$ 内有
$$
            F_i+d_r\operatorname{Av}_{u\in U}B_{iu}>K b_s A
$$
的点记为集合 $E$。由 (3)、(4)，$|E|\lesssim n/K$，即使对八种 $V$ 合取亦然。因此[任意两弱端的一访在小集上 (1)](root.md#结论)给
$$
           \Gamma_s^{-1}\sum_{i\in E} h_i\lesssim K^{-\zeta} H .    \tag{5}
$$
这是 $y$ 在该点响应很不均匀时使用的费用。

## 回到整桥的标记

$q=1-T$ 是读完桥后留下的平方振幅，$L_U(q)=\operatorname{Av}_{u\in U,v\in V}G^q(u,v)$。称至少一座小格块有 $L_U(q)<c g_s$ 的路为低响应，取固定充分小的 $c$。如[低响应总计 (5)](anchor.md#小格内平均)，只用未动的局部二点下界、普通桥删路及大格块 $Q$ 的双窗合并，就得
$$
            \nu_{xy}\{\text{低响应}\}\lesssim (s/r)^3 H .           \tag{6}
$$
对其余的路，在 $i\in U\setminus E$ 使用[差向换腿 (4) 以前的有限图式](anchor.md#弱端只出现一次)，
$$
 \begin{aligned}
   \int T_i L_U(q)\,d\nu_{xy}
     &\lesssim \frac{F_i\operatorname{Av}_{u\in U}M(i,u)
                      +h_i\operatorname{Av}_{u\in U}B_{iu}}{G(i,y)}\\
     &\lesssim K b_s\left(\operatorname{Av}_{u\in U}M(i,u)
                                                   +h_i/d_r\right).
 \end{aligned}
$$
在 $U\setminus E$ 上对 $i$ 求和用 (4)，除以 $c g_s$ 并对格块求和得
$$
       \Gamma_s^{-1}\int\mathbf1_{\{\text{非低响应}\}}
                      \sum_{i\in Q\setminus E}T_i\,d\nu_{xy}
           \lesssim K(d_s/d_r) H
           \lesssim K(r/s)^\alpha H .                              \tag{7}
$$

合并 (5)–(7)，
$$
 \int Z\mathbf1_{\{Z\le t\}}\,d\nu_{xy}
    \lesssim [t(s/r)^3+K(r/s)^\alpha+K^{-\zeta}]H .
$$
置 $\gamma=\alpha\zeta/(1+\zeta)$，取 $K=(s/r)^{\alpha/(1+\zeta)}$ 和 $r=\lceil s t^{1/(3+\gamma)}\rceil$。$r>s/16$ 而 $s$ 充分大时用总量即可。这就得到低阶界，暂时多出 $s^{-\gamma}H$。有界 $s$ 时先用总量也有同一式。按[时间与访问点数的分档](../pressure/fractional.md#按目标的覆盖数计费)，先换到 $Z'$ 使 $t\Gamma_s\ge1$，吸收 $s^{-\gamma}$，再分档回到 $Z$，即得 (1)。高阶和 (2) 仍用[高阶矩 (1)](pair.md#结论)。

(1) 对增广图读完整桥。当外端本身为 $\star$ 时，不能据此直接把低于一次的相对估计用于在 $\star$ 首次停下的横向路。对完整桥，此处已经排除了以极短时间承载大部分一访的情况，仍须另外处理命中总质量可能远大于 $H$ 的情形。
