# 单极行列式在软钉处停止

## 结论

**研究推导，待复核。** 取[紧支的确定场](pole.md#紧支的确定场)和[软钉标量核](magnetic.md#跨层极小化)。每步的有限维复标量行列式之差记为
$$
            d_{j,n}=\log\det_{\mathbb C}T_{j,A}
                         -\log\det_{\mathbb C}T_{j,0},\qquad j>h .
$$
固定停止高度 $h$，先在每个 $N>h$ 送周期。则
$$
   \boxed{\quad
        \limsup_{n\to\infty}
          \left|\sum_{j=h+1}^N d_{j,n}-\mathcal D(q)\right|
                             \le C_h .
   \quad}                                                          \tag{1}
$$
$\mathcal D$ 是[无限格无质量行列式 (1)](../lattice/determinant.md#结论)，允许多荷和重合。常数对 $N$ 和给定紧物理盒中的位置一致。证明中不把软钉矩阵本身当作有正游走展开的磁 Laplace。

## 以齐次小质量代替末端软钉

令 $s=s_h$。消去全部中间变量，有
$$
 \sum_{j=h+1}^N d_{j,n}
       =\log\det_{\mathbb C}(\mathcal L_A+\alpha_s s^{-2}P_s)
        -\log\det_{\mathbb C}(\mathcal L_0+\alpha_s s^{-2}P_s).
$$
确实在[跨层极小化 (1)](magnetic.md#跨层极小化)中给定终点为零，细到粗逐次积分给左边，先积分中间软钉给右边，软钉本身的常数相同。树规范下的最细联络在给定物理盒加固定余量之外为一。

定义 $U=s^{-2}(\alpha_sP_s-I)$，$G_{\tau,A}=(\mathcal L_A+s^{-2}I+\tau U)^{-1}$，$0\le\tau\le1$，平坦版本记下标零。上述对数差与 $\tau=0$ 处的差相差至多 $C_h$。分别证明一阶项与二次余项的界。令 $E$ 是 $s$ 块的并，包含联络支撑，在停止层只用 $O_h(1)$ 个块。$d_E(x)$ 按 $s$ 块距离计。

按[加权逆 (5)](magnetic.md#跨层极小化)，两逆的每列二阶范数均至多 $C\sqrt s$。还对所有 $\tau$ 有
$$
          \|(G_{\tau,A}-G_{\tau,0})\delta_x\|_2
                     \le C\sqrt s\, e^{-c d_E(x)} .                 \tag{2}
$$
只需证 $d_E(x)\ge10$。令 $v=G_{\tau,0}\delta_x$，在 $x$ 附近以 $\chi=1$ 截断，在接近 $E$ 以前使 $\chi$ 已降为零。取过渡带离 $x$ 及 $E$ 都有 $c d_E(x)$ 个块的余地，差分至多 $C/s$。在过渡带及其一块扩大有
$$
       \|v\|_2+s\|\nabla v\|_2
                          \le C\sqrt s\, e^{-c'd_E(x)} .
$$
第一项由加权列界，第二项在齐次方程上乘 $\eta^2\bar v$ 求和，$\eta$ 在所读区域为一并向外再扩两块，$|\nabla\eta|\le C/s$。差分乘积式后截断导数成本至多 $C s^{-2}$ 乘扩大区的平方和，软钉项也可直接取同一绝对值界。于是 $G_{\tau,A}^{-1}\chi v-\delta_x$ 只有截断交换子，与测试 $w$ 配对至多
$$
       C s^{-1/2} e^{-c'd_E(x)}
                     (\|\nabla_A w\|_2+s^{-1}\|w\|_2) .
$$
这是一次差分乘 $1/s$ 或块投影项乘 $1/s^2$ 的直接估计。用[磁隙 (3)](magnetic.md#跨层极小化)，再补回 $(1-\chi)v$，得 (2)。

一阶项的投影部分是 $s^{-2}\alpha_s\operatorname{Tr}[(G_{0,A}-G_{0,0})P_s]$。每块只有一个归一常向量，按 (2) 及三角不等式，每项连系数至多 $C e^{-c d_E}$，故总和有界。恒等部分的迹差按下一节的有质量回路界处理。二阶余项只须对所有 $\tau$ 控制
$$
          \operatorname{Tr}(G_{\tau,A}U G_{\tau,A}U
                              -G_{\tau,0}U G_{\tau,0}U).
$$
逐站取迹，分别在两份 $G$ 上作差。$U$ 的行列绝对和和算子范数至多 $C/s^2$，只在同块取值。故每项用两列二阶范数及 (2)，至多 $C s^{-3}e^{-c d_E(x)}$。求和得 $C_h$。

## 有质量回路界

固定 $N$ 后在齐次格质量 $1/s$ 下先取热力学极限。$A_N$ 仍指[截断的原始实角](pole.md#紧支的确定场)，本节可直接从树规范改回。令 $A_{\rm C}$ 为未截断势，$A_1=A_{\rm C}-A_N$。记
$$
   B_l(v)=\sum_x E_x\Big[\mathbf1_{S_l=x}
               (1-\cos\textstyle\oint_{S[0,l]} v)\Big],
                    \qquad p=6/(6+s^{-2}).
$$
则对数差和一阶项的恒等部分绝对值分别为
$$
       \sum_{l\ge1}\frac{p^l}l B_l(A_N),\qquad
             \frac{s^{-2}}{6+s^{-2}}\sum_{l\ge1}p^l B_l(A_N).       \tag{3}
$$
这是按磁邻接矩阵的几何级数和对数级数展开。有限环面先固定 $l$ 即局部一致，根点只在紧支的 $l$ 邻域。含 $p^l$ 的阶数尾对固定层可用这个邻域的多项式体积，故不受绕圈影响。

由[每回路长度的相位损失](../lattice/string.md#每一回路长度的相位损失)及[外部差分与面积界](../lattice/trial.md#磁高斯对角的变化)，
$$
   B_l(A_{\rm C})\le C,\qquad B_l(A_1)\le C\sqrt l\,\|DA_1\|^2
                                   \le C_h\sqrt l/s .
$$
两个相位因子的差用二阶范数三角不等式，故
$$
       |B_l(A_N)-B_l(A_{\rm C})|
                   \le C_h\big((\sqrt l/s)^{1/2}+\sqrt l/s\big).
$$
这一误差在 (3) 的两个权重下都只花 $C_h$。于是第二式有界，第一式可改用 $A_{\rm C}$。在 $l\le s^2$ 去掉 $p^l$ 只付 $C$。在 $l>s^2$，用[桥比较](../lattice/holonomy.md#定量的桥比较)和[多荷的移动界](../lattice/fusion.md#布朗回路的有限部分)，因总荷为零且直径至多 $C_h s$，有
$$
      B_l(A_{\rm C})\le C_h\big((s/\sqrt l)^{1/2}+l^{-\sigma}\big).
$$
这个尾乘 $1/l$ 可和，总和有界。故第一式与 $\mathcal D(q)$ 仅差 $C_h$，证明 (1)。
