# 正场二阶矩体积与自由柱刚度的有限尺度反向估计

在 $\beta=\beta_\chi$ 的三维最近邻 XY 模型取[正场层估计](layer.md)的记号。特别地 $T=\mathcal T_R$ 是题设的自由侧壁双固定端曲率。写 $X_s,Y_s$ 为半径 $s$ 全格自由零场点积的体和、平面和，$B_R'=1+\sum_{j=1}^R G(je_1)\lesssim\log(2R)$。对正场全格自由态记
$$
 M=M(h),\quad \chi=M/h,\quad A(h)=hM(h),\quad
 \xi^2=\frac{\sum_x x_1^2\langle\sin\theta_0\sin\theta_x\rangle_h}{2\chi},
 \quad \rho=A\xi^2,\quad Q=A\xi^3 .
$$
$Q$ 采用二阶矩长度，未要求指数质量乘 $\xi$ 有正下界。

## 结论

在任一纪录半径 $R$，即 $T\ge\mathcal T_j$ 对 $1\le j\le R$，置
$$
 N=\max\{1,\ \sup\{Q(h):1\le R^3 A(h)\le\max(1,T^3)\}\},
 \qquad D=1+\log_+^2(T/N) .
$$
有只依赖临界模型的 $C$ 使
$$
 \boxed{\quad T^{11} D\le C R^3 (B_R')^3 N^{14} .\quad}                 \tag{1}
$$
上式是无条件的。它只读取一段有限正场区间。若有附加条件
$$
 \sup_{0<h\le1} Q(h)<\infty,                                         \tag{2}
$$
则对**全部** $R\ge1$、充分小的 $|\mu|>0$ 分别有
$$
 \boxed{\begin{aligned}
 \mathcal T_R&\le C R^{3/11}\log^{1/11}(2R),\\
 g_{\beta_\chi}(\mu)&\le C|\mu|^{30/11}\log^{1/11}(2/|\mu|).
 \end{aligned}}                                                       \tag{3}
$$
这里 $C$ 还可依赖 (2) 中的上界。对原截面 $B_R=[-4R,4R]^2$ 和真实转移算子，令 $n_R=|B_R|$。同一条件下
$$
 \boxed{\quad E_q(R)\ge c\,|q|
 \left(\frac{|q|}{n_R}\right)^{11/19}
 \log^{-1/19}\!\left(\frac{2n_R}{|q|}\right)
 \qquad(1\le |q|\le n_R).\quad}                                      \tag{4}
$$
固定荷时尺寸分母的幂次是 $22/19$。这仍大于目标所需的 $1$。

[从三次压强到相关体积](../continuity/pressure.md)已经给出原题上界蕴含 (2)，[正场二阶矩判据](../lee/volume.md)证明 (2) 足以排除非接触高斯子列。本页证明的是从该条件返回自由柱刚度与固定荷能量的一组定量界。没有证明 (2)，也没有把 (3) 的压强幂次提高到三。

## 两个场的不同用途

先说明临界输入。由[临界零剩余刚度研究稿](../continuity/onset.md)与[主文 (7)](proof.md)，$T/R\to0$。全格自由态[滑动红外估计](../infrared/scale.md)给 $X_s\lesssim s^2$、$X_a/a^2\lesssim X_s/s^2$ 对 $a\ge s\ge1$ 成立，且 $Y_s\gtrsim X_s/s$。由 $K_h(x)\le G(x)/2$ 及 $\sum K_h=\chi$ 有
$$
 M(h)^2\le C\rho(h)\qquad(h\ \text{充分小}).
$$
确实 $\chi\to\infty$，取足够小的固定常数乘 $\sqrt\chi$ 为半径，盒外仍有至少一半行和，故由立方对称 $\xi^2\gtrsim\chi$。这些步骤用到了临界性。在一般有序相不能采用上述红外上界和零剩余刚度。

只须处理 $R$ 足够大且 $T/N$ 超过某个固定大数的情形，否则 (1) 调整常数即成立。取[正场层估计 (3)](layer.md)的常数 $c_0$，固定 $0<\delta<\min(1,c_0)$。选两个场
$$
 A(h_*)=\frac{T}{D R^3},\qquad
 A(h)=\frac{\delta^3 T^3}{N^2 R^3},\qquad
 b=\frac{R N}{\delta T}.                                              \tag{5}
$$
$A$ 连续严格递增。由 $T/R\to0$、$N\ge1$，两场一致趋零。提高 $T/N$ 的固定阈值后，两场都在 (1) 所查区间，$h\ge h_*$，$b/R$ 可任意小，$b/N=R/(\delta T)\to\infty$。因此
$$
 R\rho(h_*)\le N^{2/3}(T/D)^{1/3},\qquad
 R\rho(h)\le\delta T,\qquad
 \xi(h)\le b,\qquad A(h)b^3=N .                                      \tag{6}
$$

令 $r=\lfloor R/16\rfloor$，$W=W_{\lfloor r/8\rfloor}$ 是半径 $\lfloor r/8\rfloor$ 盒外全固定时的原点纵向磁化。先用较小的场限制 $W$。取 $d=\lfloor r/40\rfloor$，有 $W\le W_{5d}$。按[混合扭角 (2)](arm.md)，利用 $z/(1+\log_+^2 z)$ 不减及 $\mathcal T_d\le T$，
$$
 W\le M(h_*)+\frac{C T}{R^3 h_*[1+\log_+^2(T/(R\rho(h_*)))]}
    \le C M(h_*).
$$
末步由 (6)，因为 $T/(R\rho(h_*))\ge (T/N)^{2/3}D^{1/3}$。于是
$$
 W\le C M(h),\qquad
 W^2\le C R^{-1} N^{2/3}(T/D)^{1/3}.                                \tag{7}
$$

## 在较大场下读取平面和

由 (6) 和 Markov 不等式，$K_h$ 行和至少一半落在半径 $\lceil 4b\rceil$ 盒内，因 $\sum_x |x|_2^2 K_h(x)=6\chi\xi^2$。因而 $X_{\lceil4b\rceil}\ge\chi$。再用滑动红外比较，得到
$$
 Y_s\ge c\,s\chi/b^2\qquad(1\le s\le b).
$$
取 $s=\lfloor\epsilon b/N\rfloor$，其中 $\epsilon$ 为足够小的正常数。$s\asymp\epsilon b/N$ 且 $s\le r/8$。由 (7)，
$$
 s^2(W+M(h))^2\le C\frac{s\chi}{b^2}\,\frac{s}{b} A(h)b^3
      \le C\epsilon\,\frac{s\chi}{b^2}.
$$
故在[正场层估计 (3)](layer.md)中可以吸收这项，得到
$$
 \frac{\chi}{N b}\le C B_R'\frac{W^2}{R^2h^2}.
$$
乘 $h^2$ 后，左侧是 $A(h)/(N b)=b^{-4}$。这就是选取长度 $b$ 的原因。因此
$$
 T^4\le C N^4 R^2 B_R' W^2
     \le C N^{14/3} R B_R' (T/D)^{1/3}.
$$
约去 $T^{1/3}$ 再立方即为 (1)。

## 读回自由柱

在 (2) 下，(1) 所用的 $N$ 一致有界，因 $T=o(R)$，大半径的场窗都落在 $(0,1]$ 中。若 $T\ge R^{1/5}$，则大半径上 $D\gtrsim\log^2 R$，(1) 给出 (3) 第一行。若 $T<R^{1/5}$ 已足够。任一非纪录点取此前最大的纪录值，右边随半径不减，故得到全尺度结论。

由[自由柱与压强比较 (7)](proof.md)，$g(1/R)\le C T/R^3$，取 $R=\lfloor1/|\mu|\rfloor$，用偶性、单调性即得 (3) 第二行。最后令 $d=|q|/n_R$，
$$
 \mu=\operatorname{sgn}(q)\,c_1 d^{11/19}\log^{-1/19}(2/d).
$$
$c_1$ 足够小则由 (3) 有 $g(\mu)\le |\mu|d/2$，这是因为 $\log(2/|\mu|)\le C(1+|\log c_1|)\log(2/d)$，而 $c_1^{19/11}(1+|\log c_1|)^{1/11}$ 趋零。按 $g$ 的定义 $E_q\ge\mu q-n_R g(\mu)$，即得 (4)。没有将荷随截面同时放大的极限误作固定荷下极限。
