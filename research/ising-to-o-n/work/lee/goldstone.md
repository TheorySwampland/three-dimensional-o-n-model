# 纵向响应的二阶矩长度下界

以下在三维自由穷竭的齐次正场 $XY$ 模型。记号见[两个配对终点](partner.md)及[正场二阶矩长度](volume.md)。令
$$
 a(h)=\frac{hM'(h)}{M(h)}
     =\frac{\chi_L(h)}{\chi_T(h)},\qquad
 \chi_L(h)=\sum_x C_h(x),\qquad
 Q(h)=hM(h)\xi(h)^3 .
$$
$C_h$ 为纵向中心化协方差，$K_h$ 为横向核。下面的估计包括临界区和有序区。它与 [Patashinskiĭ–Pokrovskiĭ 的纵横关联关系](https://jetp.ras.ru/cgi-bin/dn/e_037_04_0733.pdf)有关，给出的只是下界，不使用自旋波近似或假定磁化模长在粗尺度固定。

## 结论

在 $h\downarrow0$ 的任意序列上有
$$
 a(h)\gtrsim \frac1{1+Q(h)},\qquad 0\le a(h)\le1.                        \tag{1}
$$
更精确地，
$$
 Q(h)\to0\quad\Longrightarrow\quad a(h)\to1,
 \qquad
 Q(h)\to\infty\quad\Longrightarrow\quad
 \boxed{\displaystyle\liminf Q(h)a(h)\ge\frac1{16\pi}.}                  \tag{2}
$$
常数来自三维连续极限的旋转和坐标谱，不在格点上假设完全旋转不变。

若 $M_0=M(0+)>0$，写 $\rho_0=\lim_{h\downarrow0}\rho(h)$，极限由[单调性](stiffness.md#正场刚度)存在且不超过 $\beta$。此时
$$
 \boxed{\displaystyle
 \liminf_{h\downarrow0}\sqrt h\,M'(h)\ \ge\
 \frac1{16\pi}\left(\frac{M_0}{\rho_0}\right)^{3/2},\qquad
 \liminf_{h\downarrow0}\frac{M(h)-M_0}{\sqrt h}\ \ge\
 \frac1{8\pi}\left(\frac{M_0}{\rho_0}\right)^{3/2}.}                     \tag{3}
$$
这是纵向易感度的 Goldstone 型下界。第二个结论由第一个积分得到，未断言首项等价。

## 基本估计

由[终点 Cauchy–Schwarz](partner.md#两次独立配对) $K_h(x)^2\le C_h(x)(C_h(x)+2 M(h)^2)$。对任意有限支撑实函数 $f$，再用一次 Cauchy–Schwarz，有
$$
 \left(\frac1{\chi_T}\sum_x f_x K_h(x)\right)^2
 \le a(h)\left[
        a(h)\|f\|_\infty^2+2 hM(h)\sum_x f_x^2\right].                     \tag{4}
$$
取 $f$ 为半径 $A\max(1,\xi)$ 的球指标，$A\ge4$。左侧至少 $(1-6/A^2)^2$，右边方括号至多 $a+C A^3(Q+hM)$。这给出 (1)，且 $Q\to0$ 时先固定 $A$ 再令其趋于无穷得 (2) 第一项。

## 横向核的旋转和轴谱

现设 $Q\to\infty$，则 $\xi\to\infty$。令
$$
 \nu_h=\sum_{x\in\mathbb Z^3}\frac{K_h(x)}{\chi_T(h)}
            \delta_{x/\xi(h)} .
$$
这些是概率测度，二阶矩为 $6$，可任取弱收敛子列 $\nu_h\Rightarrow\nu$。极限的协方差型
$$
 B(f,g)=\int_{\mathbb R^3}du\int d\nu(v)\,f(u)g(u+v)
$$
平移和立方对称不变，正半定，且对坐标面和面对角面反射正。确实将 $du$ 换成 $\xi^{-3}\sum_x\delta_{x/\xi}$，$d\nu$ 换成 $d\nu_h$，每个有限尺度的相应性质来自正场的自旋两点。沿经过原点的格点面，包括面对角面，给定面内角之后两半条件独立且同分布。固定光滑紧支撑测试时，关于第一变量的 Riemann 和误差对位移一致趋零，故可传至极限。

**只在这里用一个辅助高斯场。** $|B(f,g)|\le\|f\|_2\|g\|_2$，故 $B$ 定义实中心高斯随机分布。其完整反射正性由协方差的反射正性推出，例如有限个指数测试的反射 Gram 矩阵是协方差反射矩阵的逐项指数，再乘左右对角因子。用幂级数和 Schur 乘积即可。平移及立方对称性同样传给完整律，且紧集 $D$ 上有 $\|X(f)\|_p\lesssim\sqrt{p\,|D|}\|f\|_\infty$。由 [Qiu, Theorem 1.1](https://arxiv.org/pdf/2612.26587v1#page=3)，辅助场的律空间旋转不变。因此 $B$ 从而 $\nu$ 旋转不变。全过程没有假设原自旋场的极限为高斯。

由[横向平面谱](screen.md#屏蔽判据)，第一坐标的归一化边缘是双侧几何分布的混合，即
$$
 \frac1{\chi_T}\sum_y K_h(n,y)
 =\int_{[0,1)}\frac{1-r}{1+r}r^{|n|}\,d\pi_h(r),\qquad
 \int \frac{r}{(1-r)^2}\,d\pi_h(r)=\xi(h)^2 .
$$
于是对任意实 $t$，Jensen 给
$$
 \widehat\nu_h(te_1)
 =\int\frac{d\pi_h(r)}
   {1+4\sin^2(t/(2\xi))r/(1-r)^2}
 \ge \frac1{1+4\xi^2\sin^2(t/(2\xi))}
 \ge \frac1{1+t^2}.
$$
这里 Fourier 变换用指数 $e^{i p\cdot x}$。取极限再利用刚证的旋转性，得
$$
 \widehat\nu(p)\ge (1+|p|^2)^{-1},\qquad p\in\mathbb R^3 .                 \tag{5}
$$

## 纵向下界的系数

沿着 $Q a$ 取下极限的序列，若下极限无穷则已证。否则记其为 $L$，再取上面的弱收敛子列。于 (4) 中取 $f_x=\phi(x/\xi)$，$\phi$ 为任意实光滑紧支撑函数。因 $Q\to\infty$ 及 $Qa\to L$，有
$$
 |\nu(\phi)|^2\le 2 L\int_{\mathbb R^3}\phi^2 .
$$
所以 $\nu$ 有平方可积密度，其范数平方不超过 $2L$。Plancherel 与 (5) 给
$$
 2L\ge (2\pi)^{-3}\int_{\mathbb R^3}
                \frac{d^3p}{(1+|p|^2)^2}=\frac1{8\pi}.
$$
这就证明 (2) 第二项。

最后，当 $M_0>0$，$\chi_T=M/h\to\infty$。横向核在正场下有[坐标反射和谱比较](../infrared/sharpness/extension.md#去掉绝对可和性条件)，同样给 $\sum_{Q_r}K_h\lesssim r^2$，常数与 $h$ 无关。具体地，$K_h$ 本来可和，所以 $\widehat K_h$ 连续。各坐标的平面传递谱使 $\widehat K_h$ 关于各坐标绝对值递减，在轴上 $t^2\widehat K_h(te_1)$ 递增。面对角线的偶子格限制与该文相同，给 $\widehat K_h(te_1)\le4\widehat K_h(t/3,t/3,t/3)$ 对小正 $t$ 成立。结合总谱质量 $K_h(0)\le1$ 即得 $\widehat K_h(p)\lesssim |p|_\infty^{-2}$，再以立方体平均得到所需估计。故 $\xi\gtrsim\sqrt{\chi_T}$，$\rho\gtrsim M^2$，特别地 $\rho_0>0$ 且 $Q=\rho^{3/2}/\sqrt{h M}\to\infty$。将
$$
 Q a=\sqrt h\, M'(h) \left(\frac{\rho(h)}{M(h)}\right)^{3/2}
$$
代入 (2) 即得 (3)。

## 临界点的限制

在磁化率发散区，由 $M(h)^3\gtrsim h$，不可能在整个 $h\downarrow0$ 的极限中 $Q(h)\to0$。否则 (2) 使 $a(h)>1/2$ 对一切充分小 $h$ 成立，积分会给 $M(h)\lesssim h^{1/2}$。但本页没有证明 $Q$ 具有一致上界，因而尚未闭合[非高斯判据](volume.md)。
