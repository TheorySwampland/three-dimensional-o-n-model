# 一枚磁迹端点差与外来磁词

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY，$\beta_\chi$。取[全格距非零磁极限 W](../normalization.md)，使用其[柱曲率和正场推论](entry.md)。对[外来磁词](../membrane/mixed.md)的整面预测 $f,g\in\mathcal V_+$ 及一枚光滑紧支的平面磁迹 $A$，有
$$
  \boxed{\quad
       |C^{(1)}_{2s}(f,g;A)|
             \le C_\epsilon s^{1-3\Delta/5-\epsilon},
                          \qquad 0<s\le1/2 .                       \quad} \tag{1}
$$
常数允许[二阶交换子](../membrane/double.md)中的各项依赖。因 $1/2<\Delta<3/4$，这是一个严格超过 $1/2$ 的幂。特别有 $s^{2-2\Delta} C^{(1)}_{2s}=o(s)$，可用于三枚端点差中一对取均值后的剩余项。这里并未得出单差本身是 $o(s)$。

## 局部增读

用[三板和磁迹分胞](../membrane/tile.md)的 $h=s^{2/5}$、$t=h/(1+\log(1/s))^4$、$P_0=(2s)^{-\eta}$、厚度 $r$ 与自然长度 $\lambda$。$\eta>0$ 可以任意小。给出共同计划。将切向边长 $h$ 的胞按两个指标模 $8$ 分色，$I$ 为任一颜色中与支撑相交的胞。记
$$
       Z_i=(A_{i,s}-A_{i,-s})/s^{1-\Delta},\quad
       Z_J=\sum_{i\in J}Z_i,\qquad J\subset I .
$$
由该文 (1)，$\|Z_i\|_p\lesssim_p h$，$\|Z_J\|_p\lesssim_p1$，任意 $p<\infty$。令 $F_0=f_0g_0$ 为两份完整中面预测的积。$B$ 是外框和 $0,\pm t$ 三板，$A'_i$ 是第 $i$ 胞在 $\pm s$ 的两份局部白表，切向多留 $h/16$。记
$$
          S_J=S(B\cup\bigcup_{i\in J} A'_i),\qquad
                T_i=S_{\{i\}}-S_\varnothing .
$$
按该文 (3)，只须对每色估计 $E[S_I Z_I F_0]$，相加后给 (1) 左侧除以 $s^{1-\Delta}$，误差 $O_\epsilon(s^{1/2-\epsilon})$。若先用全部颜色的两板，分色后再撤去其余白表，也可保留本色各胞扩大 $h/16$ 的部分，直接用该文补真角的比较。分色只切窗的系数，外来词没有切开。

对任意 $J\subset I$，有
$$
         S_J=S_\varnothing+\sum_{i\in J}\widetilde T_i
                              +O_{L^p}(s^\infty),\qquad
         \|\widetilde T_i\|_p\lesssim_{p,\epsilon} h\,s^{-\epsilon},
         \qquad
         \|S_J\|_p\lesssim_{p,\epsilon} P_0 s^{-\epsilon}.          \tag{2}
$$
$\widetilde T_i$ 只读第 $i$ 胞中心附近半径 $2h$ 的真磁场、公共计划及相应独立噪声。它在真场及噪声同时反号下不变。

确实逐胞加读，用[夹层裁剪 (1)](../membrane/slab.md#两张有限板)，以 $\pm t$ 为保护板，中央 $0$ 板保留在共同资料内。每胞可留半径 $3h/2$ 的切向方形，边沿余量远大于 $t\log^2(P_0/\lambda)$。这一方形内没有另一枚本色胞的读数。保护板可在各自厚度内移动边缘，使其所需的内条完整。这样每次加读都换成只读局部三板及 $A'_i$ 的同一个得分增量，取此为 $\widetilde T_i$，对 $J$ 及加读次序均一致。累加多项式项仍任意快降。反号性来自各参数下的磁律和噪声律同时反号不变。按[薄壁估计](../membrane/area.md)分别对半径 $O(h)$ 及 $O(P_0)$ 使用，相似变换移心不改得分。$r/\lambda$ 及薄壁估计中的小幂均可在固定 $\eta$、固定厚度指数后调到所需损失，得 (2)。

## 同胞与异胞

令 $D_i=\widetilde T_i Z_i$。它关于反号为奇，故给定计划后均值为零。对相距 $\gtrsim h$ 的两胞，用[双白环 (1)](../mask/buffer.md#两个结论)的无公共真角版本，按 $h$ 归一化。给任意 $q_0<2\Delta$，
$$
         |E D_iD_j|
             \lesssim_{q_0,\epsilon}
                 h^4 s^{-2\epsilon}(1+|i-j|_\infty)^{-q_0}.        \tag{3}
$$
这里 $i,j$ 为整数格指标。对有限个邻档用 Cauchy 即可。说明原格转移。先对局部白表得分作有界报告柱逼近，取关于同时反号的偶部，再把 $Z_i$ 以同一局部真盒中的单层磁窗逼近。共同计划保留，各胞噪声私有。固定 $s$ 后，柱函数、原格磁窗、白噪声联合收敛，按固定高阶逼近后用 Hölder 撤柱，(3) 的常数只用极限高矩。允许把盒半径增至 $3h$，改变固定个邻档的计费。由 $q_0<2$，
$$
          \left\|\sum_{i\in I}D_i\right\|_2
              \lesssim h^{q_0/2}s^{-\epsilon}.
$$
用 $\|F_0\|_2\lesssim1$ 及 $q_0$ 任意接近 $2\Delta$，同胞部分至多 $C_\epsilon h^\Delta s^{-\epsilon}$。

为处理异胞，对任意 $J\subset I$ 用[整组预测 (2)](../membrane/tile.md)。$S_J$ 只读三张保护板、远框及离 $I\setminus J$ 至少 $h/4$ 的局部报告。$F_0$ 可用整个零面。因此
$$
       |E[S_J Z_{I\setminus J} F_0]|
               \lesssim_\epsilon P_0 s^{-\epsilon}\sqrt{s/h}.       \tag{4}
$$
同一上界对 $S_\varnothing$ 和任意子和成立。保留各报告私有噪声不改变真角预测，最后由 (2)、预测界及 Hölder 得 (4)。特别已控制整张基表的贡献。

现在用独立公平硬币决定每个 $i$ 是否进入 $J$。逐项有
$$
       \sum_{i\ne j\in I}\widetilde T_i Z_j
             =4 E_J\left[\left(\sum_{i\in J}\widetilde T_i\right)
                                   Z_{I\setminus J}\right].
$$
将括号用 (2) 换成 $S_J-S_\varnothing$，以 (4) 整组支付。这里若先对每胞用一次整组预测，就会多付 $h^{-1}$。综上，
$$
      |E[S_I Z_I F_0]|
          \lesssim_\epsilon s^{-\epsilon}
                (h^\Delta+P_0\sqrt{s/h}).
$$
$h^\Delta=s^{2\Delta/5}$，$\sqrt{s/h}=s^{3/10}$，且 $2\Delta/5<3/10$。取足够小的 $\eta$ 和各处损失，乘回 $s^{1-\Delta}$ 即得 (1)。
