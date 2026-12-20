# 折叠单轴符号后的角流方差

沿用[中段球面输运](../hodge.md)的场 (4)，只需 $X,T,U,Y$ 四根正交轴。$T$ 轴只受左端场 $bL$，$U$ 轴只受右端场 $bR$，$Y$ 轴无场。记
$$
 F=L\cdot Y,\quad G=R\cdot Y,\quad
 \gamma=\mathbb E FG,\quad b u_i=\mathbb E T_i,\quad b v_i=\mathbb E U_i .
$$
只用有限图。约定 $ij$ 同时计入两个方向，$J_{ij}=J_{ji}\ge0$。取 $f$ 在 $L$ 上为零、在 $R$ 上为一，$g$ 在 $R$ 上为零、在 $L$ 上为一。记
$$
 J_f^T=\sum_{ij}J_{ij}(f_i-f_j)T_i Y_j,\qquad
 J_g^U=\sum_{ij}J_{ij}(g_i-g_j)U_i Y_j.
$$
在 $T,Y$ 面同时按速度 $f$ 旋转，生成元记 $D_f^T$，即 $D_f^T Y_i=f_iT_i$。由分部积分
$$
 \mathbb E J_f^T H=-\mathbb E D_f^T H,\qquad
 \mathbb E D_1^T H=b\mathbb E FH .                                     \tag{1}
$$
$U$ 对应公式相同。允许中段任意额外正交于 $T,U,Y$ 的场。

## 折叠和交量

令 $r_i=|T_i|$，固定除 $T$ 符号外的一切，余下符号的条件律是耦合 $J_{ij}r_i r_j$、场 $bL_i r_i$ 的 Ising。记
$$
 m_i=m_i(r)=\mathbb E[\operatorname{sgn} T_i\mid r],\qquad
 M_i=r_i m_i,\qquad
 j_f^T=\sum_{ij} J_{ij}(f_i-f_j) M_i Y_j .
$$
于是 $j_f^T$ 是 $J_f^T$ 的相应条件均值。换 $T$ 为 $U$ 定义 $j_g^U$。给定两组振幅以及其它坐标后这两组符号相互独立，所以
$$
                 \mathbb E j_f^T j_g^U=\mathbb E J_f^T J_g^U .
$$
若 $f$ 的变化支撑在中段左部，$g$ 的变化支撑在中段右部，$f$ 在 $g$ 的变化边端点均为一，则
$$
             \boxed{\quad \mathbb E j_f^T j_g^U=b^2\gamma .\quad}    \tag{2}
$$
事实上先用 (1) 把 $D_f^T$ 换成 $D_1^T$ 作用在 $J_g^U$，得 $-b\mathbb E F J_g^U$。再用 $U$ 轴的 (1)，$\mathbb E F J_g^U=-\sum L_i\mathbb E U_i=-b\gamma$。

## 非负的响应分解

置
$$
 B_{ij}=\mathbb E M_iM_j,\qquad
 C_{ij;k}=\mathbb E\left[m_k Y_kY_j\,
                       \frac{\partial M_i}{\partial r_k}\right],
 \qquad
 P_{ij}=b\mathbb E[F M_iY_j] .
$$
这些数逐项非负。$m_i$ 和 $\partial_{r_k}M_i$ 的非负性由 Ising 两条 Griffiths 不等式给出，$Y_kY_j$ 的条件均值非负由只留下 $Y$ 的符号看出。$M_i$ 作为带符号 $T_k$ 的函数在零点没有微分问题。翻转该点的 $T$ 符号使带符号振幅表达式中 $M_i$ 对该变量为偶函数，有限体积下实解析。

对 $M_iY_j$ 作整体转动，$D_1^T r_k=-\operatorname{sgn}(T_k)Y_k$。代入 (1) 得逐点恒等式
$$
                     \sum_k C_{ij;k}+P_{ij}=B_{ij}.                  \tag{3}
$$
它还给出 $B_{ij}\le b\min(u_i,u_j)$，此上界直接由 $0\le M_i\le1$ 得出。对变速转动有
$$
              \mathbb E[J_f^T M_iY_j]=\sum_k f_k C_{ij;k}-f_j B_{ij}.
$$
记 $\Delta_{ij} f=f_i-f_j$。由于 $j_f^T$ 是正交投影，
$$
 \mathbb E(j_f^T)^2
   =\sum_{ij}J_{ij}\Delta_{ij}f
        \left(\sum_k(f_k-f_j) C_{ij;k}- f_j P_{ij}\right).             \tag{4}
$$

现在专取柱上的逐层函数 $f$。每道中间截面 $S$ 都有
$$
             \sum_{ij\in S}^{\rightarrow} J_{ij}(P_{ij}-P_{ji})=0,
$$
这里箭头只计从左到右。这由 (1) 对该截面右方转动、测试 $F$ 得出，因为 $M_iY_j$ 可在 $F$ 乘权下换回 $T_iY_j$。故 (4) 中 $P$ 的贡献化成 $\frac12\sum_{ij}J_{ij}(\Delta_{ij}f)^2 P_{ij}$。若 $f$ 是仅在一道截面上从零跳至一的阶跃，(3) 和 (4) 立即给
$$
 \boxed{\qquad
  \mathbb E (j_f^T)^2\le\sum_{ij}J_{ij}(\Delta_{ij}f)^2 B_{ij}
       \le b\sum_{ij}J_{ij}(\Delta_{ij}f)^2\min(u_i,u_j).
 \qquad}                                                            \tag{5}
$$
这个式子也适用于只在中段变化且取值为零或一的任意逐层函数。对 $U$ 轴使用右端转动的镜像论证即可。

## 多截面的精确剩余项

对一般逐层 $f$，将 (4) 中 $f_k-f_j$ 拆成 $f_k-f_i+\Delta_{ij}f$，得
$$
 \begin{aligned}
 \mathbb E (j_f^T)^2
 &=\sum_{ij}J_{ij}(\Delta_{ij}f)^2(B_{ij}-P_{ij}/2)+{\cal R}_T(f),\\
 {\cal R}_T(f)
 &=\sum_{ijk}J_{ij}(f_i-f_j)(f_k-f_i) C_{ij;k}.                       \tag{6}
 \end{aligned}
$$
取单调递增 $f$，剩余项中只有 $k,j$ 位于 $i$ 的严格相反两侧才有正贡献。对逐层 $1/n$ 量级的斜率，(3) 只控制零阶矩，(6) 直接取绝对值需要一阶矩。

例如在[显著传输样本](../hodge.md)上，取相隔开的两段线性过渡，单步至多 $C/n$。若两组剩余项之和的正部为 $o(\gamma)$，则 (6) 的局域项由总响应界为 $o(\gamma)$，与 (2) 及 Cauchy 矛盾。实际只需有符号和的控制。相反，若有异常序列，则对每一对上述过渡都有
$$
               {\cal R}_T(f)+{\cal R}_U(g)\ge (2 b^2-o(1))\gamma .
$$
单截面界 (5) 尚未控制这个低频剩余项。

完整同轴截面流的正交性也不自动传给投影。在 $f,h$ 均在左端为零时，
$$
 \mathbb E J_f^T J_h^T
   =\tfrac12\sum_{ij}J_{ij}\Delta_{ij}f\,\Delta_{ij}h\,
                             \mathbb E[T_iT_j+Y_iY_j].
$$
它来自 (1)，特别是不同截面的完整流两两正交。若只在若干互不邻接的层块中折叠 $T$ 符号，保留块外的这些符号，给定保留资料后各块的符号条件独立。因此完全落在不同块内的两个截面，其部分投影仍正交。此时点态条件磁化受块外任意已知符号影响，(5) 的非负场论证不直接适用。
