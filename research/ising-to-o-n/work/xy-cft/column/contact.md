# 只需检验一枚有孔盒的接触权

**原格推导，待复核。** 沿用[簇合并](merge.md)的 W、单侧齐次磁化输入和假想无界纪录。先把逐壳的平均改为两处的乘积，再将所需的接合下界转移到一个确定点集挖去后的横向 FK 表。没有假设标准柱曲率界。

## 只保留递增的补开

给定已抽贯穿及余振幅 $(\gamma,p)$。用 $S$ 表整条真实路径的顶点集，$r_i'=p_i q_i$ 表余表横色绝对值，$q_i$ 为单位圆上的横色绝对值。令 $\mathcal G$ 保留余表全部开边和路径的所有边。对每一对相邻点 $j\notin S,x\in S$，若 $p_x<1/4$ 且 $q_j\ge1/2$，再以固定小概率独立打开 $jx$。原图取最近邻 $\beta_\chi$，只在实有边上补开。由[独立补开概率](../arm/tunnel.md#余图到原图的独立补开)可使 $\mathcal G$ 的全部开边都在原表内。记
$$
      \widehat M_f=\sum_i f_i
            \sqrt{1-p_i^2+p_i^2q_i^2}\,
                         \mathbf1_{\{i\leftrightarrow S\ \text{于 }\mathcal G\}},
              \qquad m^*_f=E_*\widehat M_f .
$$
$\widehat M_f\le M_f$，且 $\widehat M_f$ 沿 $q$、余表开边及独立补开位递增。这个联合律[正关联](../arm/cluster.md#单窗与任意远端)，所以对任意两窗，由[合并不等式 (1)](merge.md#余簇和原簇之差)，
$$
      m_f^*m_g^*\le E_*[\widehat M_f\widehat M_g]
            \le K_{p,h}(f,g)+D_{fg}.                               \tag{1}
$$
使用较小的图可避免假设完整补开概率对每个余振幅递增。

记 $J=T^{1/3}$、$s=\lfloor c_*\lfloor R/J\rfloor\rfloor$，$x$ 为中面首点。取整数 $10\le L\le R/(100s)$。$y$ 为从 $x$ 以后第一次到达 $x+\partial Q_{Ls}$ 的点，$f,g$ 分别是含 $x,y$ 的两个 $s$ 格盒的均匀概率，划分事先给定，柱外权仍丢弃。用 $\mathbb E_{\rm path}$ 表归一化后只对 $(\gamma,p)$ 的期望。有
$$
 \boxed{\quad
   \mathbb E_{\rm path}\frac{m_f^*m_g^*}{a_s^2}
       \le C_\delta\big[L^{-2\delta}+L^2/J\big],
                          \qquad 0<\delta<\Delta .
 \quad}                                                             \tag{2}
$$
第一项只须把 $K_{p,h}$ 上盖为全格自由核，第二项与[逐壳求和](merge.md#任意逐壳选择)相同，但每个中面片对应首点固定一座窗或有界多座窗，对应远壳的可能窗只有 $O(L^2)$ 座。取
$$
       L=\lfloor J^{1/(2+2\Delta)}\rfloor,\qquad
       \kappa=\frac{\Delta}{2+2\Delta}.
$$
对任意 $\epsilon>0$，(2) 的右边至多为 $C_\epsilon J^{-2\kappa+\epsilon}$。

## 硬孔

取 $z=x$ 或 $y$，$F$ 为相应的 $f$ 或 $g$。取 $n=\lfloor R/32\rfloor$，要求 $z+Q_n$ 及其邻边在柱内完整，且其上没有纵场。横截面先送 $r\to\infty$ 时两处同时符合要求的概率趋一，如[首点侧壁例外](merge.md#对局部稀疏支撑的排除)所述。以下只看符合要求的路径。

从 $z+Q_n$ 中挖去 $S$ 内的点，剩余顶点集为 $\Omega$。挖去的点全部固定为第一轴正向，诱导场记为 $u'$。盒外固定同向，诱导场记为 $v'$。两者按边拆分，$0\le u'_i+v'_i\le6\beta_\chi$。在 $\Omega$ 中的这个普通图上取横色 FK 表，期望记作 $E_\circ$，簇权定义为
$$
           U_C=\sum_{i\in C}u'_i|Y_i|,\qquad
           F_C=\sum_{i\in C}F_i|Y_i|,\qquad
           q_F=E_\circ\sum_C F_C U_C .
$$
均只在 $\Omega$ 上计算。则
$$
 \begin{aligned}
   q_F &\ge c a_s[1-F(S)],\\
   m_F^*&\ge c\left[F(S)+
                   E_\circ\sum_C F_C\mathbf1_{\{U_C>0\}}\right].
 \end{aligned}                                                       \tag{3}
$$

第一式因 $q_F=K_{u'+v'}(F,u')$，权 $F$ 先限制到 $\Omega$。从 $z$ 起路径走出其周围的 $s$ 盒，故盒内支撑在某一坐标投影跨 $s$ 层。对 $F$ 内的每个剩余点用[确定线到孔的 Ward 下界 (5)](../channel/filament.md#内端有线段时的-ward-下界)和[非中心的版本](../channel/ward.md#内外两组场)，误差至多 $W_{\lfloor n/2\rfloor}\lesssim a_{\lfloor R/J\rfloor}$。只要固定 $c_*$ 足够小，依正规变化即可吸收。

第二式在 $S$ 内用 $E_*\sqrt{1-p_i^2+p_i^2q_i^2}\ge c$。因 $p_i$ 小时第一项够用，其余情形由有界邻强和有界场的一点条件密度。对 $\Omega$，先只用余表内两端均在 $\Omega$ 的边。其开闭和横振幅从上支配硬孔图，由[孔的局部比较](../channel/ward.md#余图的局部条件)，先给出外点绝对值，再撤横色外接、把纵色外接提高到全钉。特别每个 $i\in\Omega$ 发出的簇接到内孔邻点的加权概率至少为硬孔图值。

对已经接到内孔邻点的情形，按 $\Omega$ 内开边的固定次序选取一枚这样的点 $j$ 和一枚相邻孔点 $w$，不读绝对值。若 $p_w<1/4$，要求 $q_j\ge1/2$ 后用独立补开位，否则要求 $q_j,q_w\ge1/2$ 后用余表边 $jw$。均只损失固定倍数。具体地，条件于所读开闭和其余绝对值，纵色配分比因两点总邻强及场有界而有一致上下界，已知开边的 $2\sinh$ 因子递增，闭边指数有正下界，未读横边的符号配分亦递增。故可将这两点的单位绝对值限制到 $[1/2,1]$，包括 $i=j$ 时的附加权 $q_i$。未读末边在可用时有统一开率。参见[从孔外沿接回](../smoothing/touch.md#给定一条已抽路径后的接通)的最后一段，这一步不使用该文的柱曲率假设。对 $i$ 加权求和即为第二式。

## 可容许正幂增长

用 $B\ge1$ 截断，定义
$$
           Z_F(B)=F(S)+a_s^{-1}E_\circ
                         \sum_C F_C U_C\mathbf1_{\{U_C\le B\}} .
$$
由 (3) 有 $Z_F(B)\le C B m_F^*/a_s$。取 $0<\nu<\kappa$ 及 $B=J^\nu$，则 (2) 给出
$$
 \boxed{\quad
    \mathbb E_{\rm path}
       [\mathbf1_{\rm 完整}\, Z_f(B) Z_g(B)]
                   \le C_{\nu} J^{-(\kappa-\nu)} .
 \quad}                                                             \tag{4}
$$
两个 $Z$ 用各自的硬孔图。在 (2) 取 $\epsilon=\kappa-\nu$ 即可。

因此 H 若失效，先送横截面宽度到无穷再沿纪录，依概率至少有一处同时满足
$$
 F(S)=o(1),\qquad q_F\ge c'a_s,\qquad
             q_F^{-1}E_\circ\sum_C F_C U_C\mathbf1_{\{U_C\le J^\nu\}}
                    =o(1).                                         \tag{5}
$$
严格说可按较小的 $Z$ 选这处，平局按固定顺序，$o(1)$ 指依概率趋零。按 $F_CU_C$ 取样后，几乎全部权都必须来自 $U_C>J^\nu$ 的簇。

反之，只需在有界比例的给定路径上同时排除这两个孔中的 (5) 就得 H。一个纯确定集合的充分条件是在这种挖孔盒中，只要 $F(S)\le1/2$ 且 $S$ 有以上局部投影，就有
$$
                    E_\circ\sum_C F_C U_C^2\le C J^\nu q_F
                        \qquad(\nu<\kappa).
$$
用稍大但仍小于 $\kappa$ 的指数作截断即可。这里的 $J$ 必须从无界柱纪录给出。现有[逐次接触估计](../arm/ordered.md#结论)对一般场还要付曲率纪录乘对数，不能推出这个充分条件。
