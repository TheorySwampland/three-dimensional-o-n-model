# 中面投影乘积在每单位面积上的热估计

**研究推导，待复核。** 三维最近邻临界自由 XY 的任一磁聚点，不假设 W。用[开区分隔](../aperture/local.md#开集分隔)、[完整外部预测](../aperture/kernel.md#完整外部预测)和[反射投影](cover.md#传递)。在切向平移中先作有限区域平均，再求极限。所有上界对区域大小一致。这样可以在不控制应力迹的高阶真球面矩除以其反射范数的情况下，取得高度一次权的相对上界。

## 每单位面积

设 $Y$ 是支在固定有界盒中的内部同时反号偶测量，$E Y=0$，有各固定高矩。记切向平移为 $\sigma_x$，法向平移为 $\tau_s$。需要高频结论时另假设 $\tau_s Y$ 在各固定阶矩中可微。用
$$
        P_s^-,P_s^+,\Pi_s
$$
分别表示给定高度 $s$ 下开半空间、上开半空间及整面芽的条件投影。记 $B=\Pi_0Y$。令 $H$ 为整面上的非负热生成元。对紧支 $a\in L^2(\mathbb R^2)$，$\|a\|_2\le1$，写
$$
                   Y_a=\int a(x)\sigma_xY\,d^2x,\qquad B_a=\Pi_0Y_a.
$$
则存在固定 $\beta>0$ 使
$$
 \boxed{\begin{aligned}
       \|Y_a\|_2+\|B_a\|_2&\le C_Y,\\
       \|e^{-sH} B_a\|_2&\le C_Y(1+s)^{-\beta}\qquad(s\ge0),\\
       \|H^{1/2}B_a\|_2&\le C_Y\qquad\text{在上述可微条件下}.
 \end{aligned}}                                                     \tag{1}
$$
常数对支撑有界、所用固定高矩一致的族可统一选取。最后一式也用导数的支撑和高矩。特别可用 $Y=F\,\vartheta G-E[F\,\vartheta G]$，其中 $F,G$ 为固定正侧光滑体窗多项式。此时
$$
                   B=f g-E[f g],\quad f=\Pi_0 F,\quad g=\Pi_0 G .
$$
若 $Y$ 有内部奇部，只在配对反号偶的应力迹时将它去掉。结论本身对普通奇部未作断言。

## 真测量的平移

对某个 $0<\gamma<1$ 有
$$
        |E[Y\,\sigma_x\tau_s Y]|
                        \le C_Y(1+|x|+|s|)^{-2-\gamma}.             \tag{2}
$$
这是[双端完整外部的推导](distance.md#近面和远环)。对 $u=|x|+|s|\gg1$，沿用其中 $q_0>1$，先将 $Y$ 截在 $u^\epsilon$ 并中心化。每端投到以自身为中心的半径 $c u$ 盒外，各自的二阶范数至多 $C u^{-q_0+\epsilon}$。两盒互离，先在原格按分隔和[外部预测 (3)](../aperture/kernel.md#完整外部预测)使用，再逼近真测量即可。选 $\epsilon$ 充分小，截断尾用高矩，得到 (2)。$Y$ 的导数同理。切向卷积算子范数遂给
$$
       |E[Y_a\,\tau_sY_a]|\le C_Y(1+|s|)^{-\gamma}.
                                                                    \tag{3}
$$
复测量改用共轭。此即 (1) 第一行。逐个 $s$ 估计，不要求预先存在无限平面上的单位向量。

## 时间平均中的两列鞅差

取固定 $b>0$ 足够大，$Y_a$ 的全部真记录都在 $|z|<b/4$。$a$ 的支撑大小没有改变这一厚度。对 $j\in\mathbb Z$ 令
$$
          Y_j=\tau_{jb}Y_a,\qquad B_j=\tau_{jb}B_a .
$$
将
$$
          Y_j-B_j
             =(Y_j-P^-_{jb}Y_j)+(P^-_{jb}Y_j-\Pi_{jb}Y_j)
$$
分成两列。第一列是向前的鞅差，确实每项在 $(j+1)b$ 下侧可读，给定 $jb$ 下侧均值为零。第二列是向后的鞅差。按上下分隔，$P^+_{jb}P^-_{jb}=\Pi_{jb}$。并且 $P^-_{jb}Y_j$ 可由 $(j-1)b$ 上侧读取。对上下两侧柱函数的乘积，把上侧因子投回 $jb$ 时刻，把下侧因子留在原处，就有此性质。一般 $Y_j$ 用切窗和稠密性。故每列的不同项在二阶空间中正交。对 $N\ge2$，
$$
    \left\|\sum_{j=1}^N B_j\right\|_2
       \le \left\|\sum_{j=1}^N Y_j\right\|_2+2\sqrt N\,\|Y_a\|_2
       \le C_Y N^{1-\gamma/2} ,
$$
最后用 (3)。另一方面，$E[B_jB_k]=\langle B_a,e^{-|j-k|bH}B_a\rangle$ 非负且随距离不增，所以左边至少为 $N\|e^{-NbH/2}B_a\|_2$。由此得 (1) 第二行，$\beta=\gamma/2$。

## 移动中面

令 $s>0$ 小，暂保持 $Y_a$ 不动。由[两侧的分隔](board.md#有限预测)，有
$$
  \Pi_s-\Pi_0
     =P_0^+(P_s^--P_0^-)+P_s^-(P_s^+-P_0^+).                      \tag{4}
$$
确实 $P_0^+P_s^-=P_s^-P_0^+$ 都是开带 $0<z<s$ 的投影，两侧外部给定该开带后独立。这用开带两端有正宽余量时的分隔，靠边的记录以内部紧支逼近即可。式 (4) 不需要 $P_s^-$ 与任意上半空间投影可交换。

嵌套投影给
$$
 \begin{aligned}
    \|(P_s^--P_0^-)Y_a\|_2^2
        &=\|P_0^-\tau_{-s}Y_a\|_2^2-\|P_0^-Y_a\|_2^2
          \le 2\|Y_a\|_2\|\tau_{-s}Y_a-Y_a\|_2,\\
    \|(P_s^+-P_0^+)Y_a\|_2^2
        &\le 2\|Y_a\|_2\|\tau_{-s}Y_a-Y_a\|_2 .
 \end{aligned}
$$
对导数使用 (3) 的 $s=0$ 版，$\|\tau_{-s}Y_a-Y_a\|_2\le C_Y s$。因此
$$
       \|\tau_sB_a-B_a\|_2
          \le\|\Pi_s(\tau_s Y_a-Y_a)\|_2+\|(\Pi_s-\Pi_0)Y_a\|_2
          \le C_Y\sqrt s .
$$
左边平方为 $2\langle B_a,(1-e^{-sH})B_a\rangle$。用谱定理得 (1) 最后一行。若只知测量的平移在每单位面积范数下为 $O(s^\kappa)$，同式给出 $H^{\kappa'/2}$ 的界，对每个 $0<\kappa'<\kappa\le1$ 成立。

## 高度权的迹配对

用[轨道导数](../pulse/response.md#结论)的 $\theta=\operatorname{tr}T$、$A(\Phi)=\langle\theta(e_1)\theta(0)\rangle$ 及
$$
              d(v)=\sup_{r>0}\min(r/v,v/r)^\nu
                                   \sqrt{A(S_{\log r}\Phi)},\qquad
                  d_\Phi=d(1),
$$
$0<\nu<\min(\beta,1/2)$。令 $u_z(x)$ 为高度 $z>0$ 上的 $\theta(x,z)$ 对中面真芽的预测，$U_z(a)=\int a(x)u_z(x)\,d^2x$。对每个紧支的二阶归一 $a$，
$$
         \|U_z(a)\|_2\le C z^{-2}d(z),\qquad
         \|H^{-1/2}U_z(a)\|_2\le C z^{-3/2}d(z).
                                                                    \tag{5}
$$
第一式由[迹向量的 Gram](../pairsector/dissipation.md#精确到有界误差的正量)和切向卷积，
$$
   \int_{\mathbb R^2}
       (4z^2+|x|^2)^{-3} A(S_{\log\sqrt{4z^2+|x|^2}}\Phi)\,d^2x
                                           \le C z^{-4} d(z)^2.
$$
第二式用 $e^{-tH}U_z(a)=U_{z+t}(a)$，对 $t>0$ 积分第一式的平方即可。积分收敛也给出无零频分量。

因此在可微情形，任取 $\|a\|_2,\|b\|_2\le1$，
$$
  \boxed{\quad
      |\langle U_z(a),B_b\rangle|
            \le C_Y z^{-2} d(z)\min(z^{1/2},z^{-\beta}).
       \quad}                                                       \tag{6}
$$
小高度用 $H^{-1/2}$ 与 $H^{1/2}$ 配对，大高度在两端分配 $z/2$。尤其该绝对值乘 $z$ 在全正半轴可积，积分至多 $C_Y d_\Phi$。这对所有切向二阶测试一致，既允许固定频率也允许频率随尺度改变。

对 $B=fg-E[fg]$ 的反号偶部，取 $a=b$ 为边长 $R$ 正方形的指标除以 $R$。两测试的相关权逐点趋一，且不超过一。由[近面和远环 (2)](distance.md#近面和远环)、[真能量式的两项](edge.md#边界与尾部)及[守恒应力在大球外的界](../pulse/contact.md#光滑删球和无穷远)，
$$
            \int_{z>0} z |E[u_z(x) f g]|\,d^2x\,dz<\infty.
$$
具体地，近面处与远环处将其写作 $F\vartheta G$ 单应力减去 $Dg$ 的差，第一项分别有固定间隙或 $O_F(|y|^{-4-\epsilon})$ 远端界；剩下紧区内 $u_z$ 自身有固定高矩，不遇磁腿。于是 (6) 给
$$
  \boxed{\quad
      \int_0^\infty z\left|\int_{\mathbb R^2}
                          E[u_z(x) f g]\,d^2x\right|dz
                                \le C_{F,G}d_\Phi .
       \quad}                                                       \tag{7}
$$
此处绝对值置于空间积分外。没有把球面真记录的高阶矩上界改成与 $d_\Phi$ 成正比。
