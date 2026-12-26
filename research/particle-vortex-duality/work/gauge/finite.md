# 扣除无质量行列式后的有限停止项

**研究推导，待复核。** 取[确定性规范](chart.md)及[软钉磁核](anchor.md)。固定 $h$，本页一律在 $a_h$ 单位读空间，$s=5^{N-h}$。$d_{j,n}$ 为[逐步的复行列式差](../convex/pinned.md#结论)，$n$ 为最细环面边长。$\mathcal D(q_N)$ 是[未截断 Coulomb 联络的无限格无质量行列式](../lattice/determinant.md#结论)，保留原格整个值，包括所有合并中的点。证明对固定标签的任意极限位置成立，允许重合。若要比较已先合并的荷，仍保留全部标签并允许多个标签取同一格点。

## 结论与公式

取 [连续紧支弦势](chart.md#紧支弦的极限) $A^{(h)}(x)=a_h A(a_hx)$，位置 $y_i'=y_i/a_h$。以单位扩散的时长 $u$ 闭桥记
$$
 \begin{aligned}
  J_A(u)&=(2\pi u)^{-3/2}\int dx\,
           \mathbb E_{x,u}^{\rm br}
             \left[1-\cos\int_\gamma A^{(h)}\circ d\gamma\right],\\
  J_C(u)&=J_{\boldsymbol d}(y'/\sqrt u)
 \end{aligned}
$$
其中 $J_{\boldsymbol d}$ 用[全表回路积分 (1)](../lattice/fusion.md#布朗回路的有限部分)。重合的连续点在同一相位中加荷。$J_A$ 在弦外用普通 Stratonovich 积分，几乎所有与根点 Lebesgue 测度配对的桥都避开弦，见下文。令 $Q_\tau^A,Q_\tau^0$ 为[连续软钉逆 (2)](anchor.md#极限算子)，$P$ 为单位立方常量投影，$U=\alpha P-I$，$\alpha=2(1-5^{-2})$。则存在下列有限极限，
$$
 \boxed{\begin{aligned}
   \lim_{N\to\infty}\lim_{n\to\infty}
          \left[\sum_{j=h+1}^N d_{j,n}-\mathcal D(q_N)\right]
     =\ &\int_0^\infty
         [(1+u/2)e^{-u/2}J_A(u)-J_C(u)]\,\frac{du}{u}\\
      &+\alpha\operatorname{Tr}_{\rm loc}\big[(Q_0^A-Q_0^0)P\big]\\
      &-\int_0^1(1-\tau)
           \operatorname{Tr}_{\rm loc}
            [Q_\tau^A U Q_\tau^A U-Q_\tau^0 U Q_\tau^0 U]\,d\tau .
 \end{aligned}}                                                     \tag{1}
$$
记号 $\operatorname{Tr}_{\rm loc}$ 指对每一单位立方两端压缩后取迹，再按这些**整项之差**求和。该和绝对收敛。主积分在零及无穷均绝对收敛。右边依赖停止高度、弦截断和辅助规范。对所选共同约定，它与趋近的格点序列和合并速度无关。

## 带钉积分的一次和二次项

在有限环面上设
$$
    L_s(\tau)=
       \log\det_{\mathbb C}\big[s^2\mathcal L_{A,N}+I+\tau U_s\big]
          -\log\det_{\mathbb C}\big[s^2\mathcal L_0+I+\tau U_s\big],
               \qquad U_s=\alpha_s P_s-I .
$$
按[精确合并软钉](../convex/pinned.md#以齐次小质量代替末端软钉)，$L_s(1)=\sum_{j>h}d_{j,n}$。记有限格两逆为 $Q_{s,\tau}^A,Q_{s,\tau}^0$，同一记号也用于按小胞嵌入后的算子。于是
$$
 \begin{aligned}
      L_s(1)&=L_s(0)+L_s'(0)+\int_0^1(1-\tau)L_s''(\tau)\,d\tau,\\
      L_s'(0)&=\alpha_s\operatorname{Tr}[(Q_{s,0}^A-Q_{s,0}^0)P_s]
                                      -\operatorname{Tr}(Q_{s,0}^A-Q_{s,0}^0),\\
      L_s''(\tau)&=-\operatorname{Tr}
          [Q_{s,\tau}^A U_s Q_{s,\tau}^A U_s-
                                      Q_{s,\tau}^0 U_s Q_{s,\tau}^0 U_s].
 \end{aligned}                                                       \tag{2}
$$
按[列估计 (2)](../convex/pinned.md#以齐次小质量代替末端软钉)及其前面的单列界，对每个单位立方 $D$ 有
$$
      \|Q_{s,\tau}^\sigma\mathbf1_D\|_{\mathfrak S_2}\le C,\qquad
    \|(Q_{s,\tau}^A-Q_{s,\tau}^0)\mathbf1_D\|_{\mathfrak S_2}
                                         \le C e^{-c d(D,E)} ,
$$
$E$ 为包含全部非平坦数据的固定有限立方并。确实每列的范数从 $C\sqrt s$ 除以 $s^2$ 后为 $Cs^{-3/2}$，每块 $s^3$ 列。注意在嵌入后可将 $U_s$ 写成 $\alpha_sP-I$，因为两侧格逆和每一整块压缩都保持小胞常量子空间及其正交补。

因此 (2) 中含 $P_s$ 的一阶项按每块只有一枚归一常向量，可用指数和支配。二阶项以 Hilbert–Schmidt 范数作两因子配对，利用 $U_s$ 不混合各块；按两份逆分别作差亦以 $C e^{-c d(D,E)}$ 支配。先送体积，块外尾在两极限中均可统一截断。再由[局部平方迹收敛](anchor.md#局部平方迹)按每个块和每个 $\tau$ 取极限，支配收敛即给 (1) 的后两项。

## 两种回路之差

记 $B_l(A_N^0),B_l(A_{C,N})$ 分别为长度 $l$ 的无限格根点和，按[齐次质量回路式 (3)](../convex/pinned.md#有质量回路界)读取，实势在调树前分别有截断和无截断。先取热力学极限，(2) 剩余两项扣 $\mathcal D(q_N)$ 后正是
$$
     \sum_{l\ge1}\frac1l
         \left[(1+\lambda_s l)p_s^l B_l(A_N^0)-B_l(A_{C,N})\right],
      \qquad p_s=\frac{6}{6+s^{-2}},\qquad \lambda_s=1-p_s .        \tag{3}
$$
第一导数的符号为正，因为 $Q_{s,0}^A-Q_{s,0}^0$ 的迹是负的磁相位损失。奇长度为零。偶长度下令 $u_l=l/(3s^2)$。若 $u_l\to u>0$，则
$$
          B_l(A_N^0)\to 2J_A(u),\qquad B_l(A_{C,N})\to 2J_C(u).
                                                                    \tag{4}
$$
第二式直接用[每长度的全表比较](../lattice/fusion.md#逐点常数和全表公式)及位置连续性，误差对点表一致。下面证明第一式。

游走按 $1/s$ 重标，在时长正紧段内，先限制根点在固定球内。远根必须大位移方能碰到截断势支撑。用[半桥估计](loop.md#由有限格求积分)和足够高阶最大位移矩，舍去的根点积分一致趋零。格桥的分段线性插值趋于单位扩散的连续闭桥，因 $u_l=l/(3s^2)$。具体地，有限个严格内部时刻用[偶格局部极限定理及分段比较](../lattice/holonomy.md#定量的桥比较)，两半的模连续性用自由游走高阶位移矩与半桥密度界即可。

连续桥几乎处处不碰 $\Gamma_h$。每一段在某两个横向坐标的投影为点，平面布朗运动从异点起不碰指定点，由在内外圆之间停止 $\log|x|$ 并让内圆半径降到零得到。再以半桥密度界处理两半，根的例外投影为零测。因路径在有限时间连续，它与这有限段并的最小距离几乎处处为正。对格桥可用闭管事件的上极限，故删去靠近固定极限弦 $\delta$ 内的桥，误差在取格极限后随 $\delta\downarrow0$ 消失。实际有限格弦也终于包含在该管中。

在管外将势都用相同光滑切口延过奇集，切口在 $\delta$ 外为一。由[紧支弦的差分极限](chart.md#紧支弦的极限)，各格键积分与连续延拓势的精确线积分之差为 $o(1/s)$，相邻差为 $o(1/s^2)$，对固定 $\delta$ 一致。在自由游走中，一步读此差的条件均值为 $o(1/s^2)$，因两反向步相抵后只剩相邻差，条件二次矩亦为 $o(1/s^2)$。故两半桥分别用鞅差及漂移求和，可换成连续延拓势的精确格线积分。再按[光滑联络的闭桥逼近](loop.md#由有限格求积分)取极限，回到连续的 Stratonovich 积分。格偶长返回概率乘 $s^3$ 趋于 $2(2\pi u)^{-3/2}$，故撤去管和根点限制后得 (4)。

## 求和的两个端点

所引[齐次质量估计](../convex/pinned.md#有质量回路界)给
$$
 \begin{aligned}
       &B_l(A_{C,N})\le C,\qquad
       |B_l(A_N^0)-B_l(A_{C,N})|
                    \le C_h(u_l^{1/4}+u_l^{1/2}),\\
       &B_l(A_{C,N})\le
               C_h(u_l^{-1/4}+l^{-\sigma})\qquad(u_l\ge1).
 \end{aligned}
$$
这只用总荷零及物理直径上界。在 $u_l\le1$，(3) 方括号由 $C_h u_l^{1/4}$ 支配，在 $u_l\ge1$ 则由
$C_h[(1+u_l)^2 e^{-c u_l}+u_l^{-1/4}+l^{-\sigma}]$
支配。故两个端点均可一致截尾。中间时长 $p_s^l\to e^{-u/2}$，$\lambda_s l\to u/2$，偶长度的网格宽度 $2/(3s^2)$ 与 (4) 的二恰相配。可按阶梯函数支配收敛，得到 (1) 第一项。这一步将原格全部短回路留在 $\mathcal D(q_N)$，没有先分别对两份发散的对数取极限。
