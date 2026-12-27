# 一只缩盘引起的正相位转移

**研究推导，待复核。** 在[稀疏片逼近代价](../fixed/sparse.md)的几何中，$Q\Subset V$ 是严格含在时零单位盘内的同心开方片，中心取为原点。取物理特征标 $\chi\ne1$ 及 $g\in G$，$\chi(g)\ne1$，令 $d=d_\chi>2$。用 $u\in\mathcal D(V)$ 表[在 $Q$ 实施 $g$ 的模一局部乘子](../screening/local.md)。记 $p$ 为 $V$ 上的磁角律。下述两份记录皆取值于同一个标准 Borel 空间。

## 改动的位置

存在 $a,c,C,r_0>0$，使 $B_{2a}\Subset Q$。对 $x\in B_a,\ 0<r<r_0$，存在两份 $V$ 上记录 $(l_+,l_-)$ 的联合概率 $\lambda_{r,x}$，有
$$
 \boxed{\qquad
   l_+=l_-\ \text{于 }V\setminus\overline B_r(x),\qquad
                u(l_+)=\chi(g)u(l_-)
                          \quad\lambda_{r,x}\text{ 几乎处处}.
        \qquad}                                                      \tag{1}
$$
两边缘均绝对连续于 $p$。在 $x$ 均匀选取下的平均律 $\lambda_r$ 满足
$$
           \left\|\frac{d\lambda_r^\pm}{dp}\right\|_2
                                     \le C r^{1-d}.                 \tag{2}
$$
相反，若只看改动处附近，在每个固定 $K>1$ 及相应充分小的 $r$ 上有
$$
  \boxed{\qquad
    \lambda_{r,x}^\pm(E)\le C_K p(E)^{1/4}
       \qquad
         \big(E\in\mathcal J(B_{Kr}(x))\big).
     \qquad}                                                         \tag{3}
$$
常数与 $x$ 无关。局部记录相同指开集内全部磁角坐标相同。特别给出的两份局部角样本虽可能在联合律中整体很稀有，变动处一圈的每份单边样本都不能过分集中到该圈的稀有事件。


## 正制备的两边各读一次

取[非负底层制备](../fixed/fusion.md#可选保正的制备) $X$，它在单位盘代数中保正，有荷 $\chi$，盘模四分之一次幂向量在底层的投影为 $v_\chi$。记 $X_{r,x}$ 为其缩小到 $r$、移至 $x$ 的像，$Y=J_1XJ_1$ 为盘模共轭。两者均保正。前者用[平移伸缩保持正锥](../fixed/cone.md#结论)。对后者，$J_1$ 为[时零圆反演与复共轭的乘积](../fixed/inversion.md#磁层与完整模共轭)，正规化全部角乘子，圆反演对小片的作用见[保正实现](../fixed/cone.md#先取保正的实现)。对每个出现的特征标 $\alpha$，有 $J_1v_\alpha=v_{\bar\alpha}>0$ 于对应支撑，故 $J_1$ 把 $h v_\alpha$ 送成非负函数，只要 $h\ge0$ 是有界角乘子。逐荷截幅及正交求和即得 $J_1$ 保正。

对 $V$ 中的有界角读数 $A,B$，设置
$$
 \begin{aligned}
      Z_{r,x}&=\omega(YX_{r,x}),\\
      \int A(l_+) B(l_-)\,d\lambda_{r,x}
                   &=Z_{r,x}^{-1}\,\omega(Y A X_{r,x} B).
 \end{aligned}                                                       \tag{4}
$$
由[两份制备 (2)–(4)](../fixed/sparse.md#一枚固定的外试验)，$Z_{r,x}\ge c r^d$。由保正性，右端对非负 $A,B$ 为非负。分别对两侧的有限分割用原子对赋值，沿可数生成分割细化作相容极限即给 (4) 的联合律。边缘是正规正泛函，$Y$ 与 $A$ 对易，故
$$
  \begin{aligned}
      Z_{r,x}\lambda_{r,x}^+(A)&=\omega(A YX_{r,x}),\\
      Z_{r,x}\lambda_{r,x}^-(A)&=\omega(Y X_{r,x} A).
  \end{aligned}
$$
由 Cauchy 各有相对 $p$ 的二阶密度。$x$ 的连续性先在分割原子上用强连续平移，得联合律的可测性。若 $A$ 在变动盘之外，与 $X_{r,x}$ 对易，两侧取值几乎必然相同。在 $u$ 上改为 $u X_{r,x}=\chi(g) X_{r,x}u$，即为 (1)。


平均律的密度界由两端向量
$$
               \int_{B_a} Z_{r,x}^{-1}\,(YX_{r,x})^{\#}
                                     \Omega\,d^2x
$$
的范数控制，$\#$ 指本身或伴随。因 $X_{r,x}$ 与 $Y$ 对易，可把 $Y$ 或 $Y^*$ 置于最外侧。用上引 (3) 的相关界
$C\min(1,(r/|x-x'|)^{2d})$ 估计余下的范数平方，得 $C r^{2-2d}$，即 (2)。

验证 (3)。以 $A$ 为事件 $E$ 的指标，取 $L=AX_{r,x}$ 或 $X_{r,x} A$。两者均在半径 $Kr$ 的盘中，且仍有荷 $\chi$。在固定同心盘半径 $b$ 内作模配对，取 $b$ 使该盘在单位盘内且 $b>Kr$。记 $\mathcal J_{s,x}$ 为相应盘模四分之一次幂。由[盘模缩放](../screening/low.md#全部荷上的四分之一模幂)及 Tomita 图，
$$
        |\omega(YL)|\le\|Y\|\|\mathcal J_{b,x} L\Omega\|
             \le\|Y\|(Kr/b)^d \|\mathcal J_{Kr,x} L\Omega\|
             \le\|Y\|(Kr/b)^d
                           \sqrt{\|L\Omega\|\|L^*\Omega\|}.
$$
最后两个向量中一个有 $C\sqrt{p(E)}$ 界，另一个有常数界。除以 $Z_{r,x}$ 即得 (3)。

## 线性磁迹的一次改变量

记 $\Phi(f)$ 为任一实色的时零线性磁迹。由 (1)、(3) 得
$$
  \boxed{\quad
     \left(E_{\lambda_r}
       |\Phi(f)(l_+)-\Phi(f)(l_-)|^2\right)^{1/2}
                   \le C r^{\,2-\Delta}\|f\|_{L^2(V)} .
         \quad}                                                      \tag{5}
$$
确实先固定 $x$。取光滑函数 $\psi_x$，在 $\overline B_r(x)$ 的邻域为一，模至多一且支在 $B_{2r}(x)$ 内。差只用 $f\psi_x$。由[平面磁迹的高阶矩](../clock/trace.md#谱带的包含)及配对上盖，该小窗真空律下的每个固定阶范数至多
$$
       C_k\left(\int\!\!\int
              |f(y)\psi_x(y) f(z)\psi_x(z)|\,|y-z|^{-2\Delta}\,
                                                  d^2y\,d^2z\right)^{1/2}
                \le C'_k r^{1-\Delta}
                              \|f\|_{L^2(B_{2r}(x))}.
$$

取 $k>8$，按 (3) 传递尾概率并积分，得到该上界也控制 $\lambda_{r,x}^\pm$ 下的二阶范数。在 $x$ 上对平方平均，每一点只落入面积 $O(r^2)$ 的中心集合，给出 (5)。从光滑窗到 $L^2$ 窗可先在真律收敛，再由边缘绝对连续及 Fatou 传递。

## 局部相位的逼近下界

固定 $V$ 中与 $B_{2a}$ 正离的一圈 $J$，记其全部记录为 $z_J$。给定任意有限张或平方可和的可数张两色窗表，令
$$
                h(l)=H\big(z_J(l),(\Phi(f_i)(l))_i\big),
                 \qquad L=\left(\sum_i \|f_i\|_2^2\right)^{1/2}.
$$
只要求 $H$ 的第二变量有统一 Lipschitz 常数一，第一变量只需可测，$|h|\le1$。对任意 $L$ 有同一个 $c>0$，使
$$
     \boxed{\qquad
       \|u-h\|_{L^2(p)}
                \ge c(1+L)^{-(d-1)/(2-\Delta)} .
        \qquad}                                                      \tag{6}
$$
由 (1) 的两份记录在 $J$ 上相同，对 (5) 作平方求和，再用 (2) 及 Cauchy 得
$$
        |1-\chi(g)|
          \le C r^{2-\Delta} L+C r^{1-d}\|u-h\|_{L^2(p)} .
$$
取 $r=c'(1+L)^{-1/(2-\Delta)}$，$c'$ 充分小即得 (6)。

特别，若报告为各 $\Phi(f_i)$ 加独立标准白噪声，任何只读报告与 $J$ 的估计对 $u$ 的均方根误差也有 (6) 的下界。只须先投到复单位闭盘，再对噪声平均并用高斯平移的总变差界。可数张时先用有限表，再取条件期望的二阶极限。

按[局部磁迹与一圈的生成 (3)](../clock/trace.md#整面以及有外环的开框)，选 $J$ 为 $V$ 的任一足够窄的正宽外环，容许 $L\to\infty$ 能把左边降到零。此处只限制它的速度。没有证明真磁律存在比 (6) 快的逼近，故仍未排除非平凡物理荷。
