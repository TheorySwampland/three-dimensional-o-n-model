# 酉相位与慢能带的中心化荷尾

沿用[平均荷定理](mean.md)的原纪录截面，$\beta=\beta_\chi$，$T=\mathcal T_R$ 充分大，侧壁自由。取 $H M(H)=T/R^3$，
$0<h\le H/2$，$\epsilon=h/H$。在[真实层位置](drift.md)用 $A_{v,h},\lambda_{v,h},P_{v,h},\Pi_{v,h}(E)$。写
$$
 W(v,h)=\log(\lambda_{v,h}/\lambda_{0,0}),\qquad
 J(v,h)=\partial_v W(v,h),\qquad Q=Q_{\rm rot} .
$$
记 $m(v,h)$ 为[完整第一激发隙](visible.md)。固定 $b$ 不小于平均荷定理的上端常数。下面的参数 $v$ 在 $[0,b/R]$，时间方向始终使用原格点步长。

## 结论

令 $D_*=T\sqrt\epsilon$。对任意 $A\ge1$，存在偏移集合 $\mathcal B_A\subset[0,b/R]$，满足
$$
 |\mathcal B_A|\le C/(RA),\qquad
 \frac1{|I|}\int_{\{p\in I:\,v(p)\in\mathcal B_A\}}
             (R m(v(p),h))^2\,dp\le C\epsilon/A .                       \tag{1}
$$
其中 $I=[\alpha T,2\alpha T]$，$J(v(p),h)=p$。在 $\mathcal B_A$ 外，对全部 $u\ge0$ 及 $0\le E\le C_0\sqrt\epsilon/R$，
$$
 \boxed{\quad
 \left\|\mathbf1_{\{|Q-J(v,h)|\ge u\}}\Pi_{v,h}(E)\right\|
 \le C_{C_0}\exp\left[-c\min\left\{u,\frac{u^2}{A D_*}\right\}\right].
 \quad}                                                               \tag{2}
$$
常数只依赖模型、$b$ 及标明的参数。特别在 $h M(h)=R^{-3}$、$A$ 固定时，可在 $E\le C_0 T^{-1/4}/R$ 的整个带上取荷宽 $O(T^{3/8})$。这里把 (2) 中的 $\epsilon$ 统一换成上界 $T^{-1/2}$ 即可，下文选取 $l$ 时也使用这个上界。这里荷是时间顶点层的 Fourier 总荷，估计适用于整个低能子空间的每个单位向量。相比[单层方差](distance.md)，这里允许任意激发态及其线性组合；相比[零场荷窗](resonance.md)，尾界直接围绕平均荷，不要求零场谱曲率。若 $v(p)\notin\mathcal B_A$ 且 $Rm(v(p),h)\le C_0\sqrt\epsilon$，首态和全部首次激发都在该带中。第二个条件按[平均荷 (2)](mean.md)至多漏掉 $C/C_0^2$ 比例的 $p$。对第一个条件，(1) 控制的是均方隙的贡献，不能把它改读成例外平均荷的长度估计。

## 以二次场代价移动偏移

对任意正整数 $l$、实数 $s$，有
$$
 \boxed{\quad
 \|e^{sQ} A_{v,h}^{\,l}\|
 \le \lambda_{v+s/l,\,h\cosh s}^{\,l}.
 \quad}                                                                \tag{3}
$$
在[回程偏移 (4)](drift.md)中对 Fourier 矩阵元取绝对值给出 $h e^{|s|}$。这里保留角乘子的酉部分，因而小 $s$ 时场的变化从一阶变为二阶。

具体地，把 $s$ 平均分配给每个时间卷积。若尚余的偏移为 $\theta$，经过一个半层场乘子时出现
$$
 V_\theta=
 \exp\left(\tfrac h2\cosh\theta\,X+
              \tfrac{\mathrm i h}2\sinh\theta\,Y\right),\qquad
 X=\sum_x\cos\omega_x,\quad Y=\sum_x\sin\omega_x .
$$
按 $Q=-\mathrm i\sum_x\partial_{\omega_x}$，这给正、负荷各乘 $e^{\theta},e^{-\theta}$。故左边的乘积分成 $l$ 个形如
$$
 V_\theta\, e^{(v+s/l)Q}K_R\, V_{\theta-s/l}
$$
的因子，$\theta$ 按 $s,s-s/l,\ldots,s/l$ 递减或递增至零。等式可先在 Fourier 矩阵元中按场的幂逐项应用，或先在三角多项式上计算；时间卷积的阶乘尾及场系数的指数矩允许各次移位。每个因子单独取范数时，外侧两个酉相位都可去掉。剩下的两半场非负，强度分别不超过 $h\cosh s$。此时矩阵元非负，逐项放大到该共同场，得每因子范数至多为 (3) 右侧的单步值。由有界延拓得到 (3)。

顺便，在一端放相反的偏移而不作平摊，同一证明给出
$$
 \|e^{sQ} P_{v,h}^{\,l}e^{-sQ}\|
 \le \exp\{l[W(v,h\cosh s)-W(v,h)]\}.
$$
这给任意两个荷区间之间的传递上界。若距离至少为 $u$，两区间分居某个实数的两侧，取对应方向的 $s$，则
$$
 \|\mathbf1_{\{Q\in I_1\}}P_{v,h}^{\,l}\mathbf1_{\{Q\in I_2\}}\|
 \le \exp\left[-c\min\left\{u,\frac{u^2 R}{l\epsilon T}\right\}\right].
                                                                         \tag{4}
$$
确实由[纪录压强比较 (5)](resonance.md)和场方向凸性，在 $|s|\le1$ 和 $|t|\le (b+2)/R$ 有
$$
 0\le W(t,h\cosh s)-W(t,h)\le C\epsilon(T/R)s^2 .                       \tag{5}
$$
把导数取到 $H$ 以前，以 $2H$ 的向前割线控制即得。故 (4) 取 $|s|=\min\{1,c' uR/(l\epsilon T)\}$ 即可，且不必排除任何偏移。

## 控制压强的二次余项

在 $[-2/R,(b+2)/R]$ 上，正测度 $\partial_t J(t,h)\,dt$ 的总量至多 $C T$。这是因为 $W$ 凸，放宽偏移区间后仍有 $0\le W(t,h)\le C T/R$。把该测度在区间外置零，令 $\mathcal B_A$ 是 $[0,b/R]$ 内其中点极大平均大于 $A R T$ 的位置。由一维极大不等式得第一条长度界。也可对紧子集取有限覆盖，从长到短贪心挑选不交见证区间，以其三倍覆盖原紧集即可。

对 $p\in I$，按[平均荷 (1)](mean.md)，
$$
 m(v(p),h)^2\,dp\le C\epsilon(T/R)\,dv .
$$
在 $\mathcal B_A$ 上积分即为 (1) 余式。若 $v\notin\mathcal B_A$，则对 $|t|\le1/R$ 有
$$
 W(v+t,h)-W(v,h)-t J(v,h)\le 2 A R T t^2 .                              \tag{6}
$$

令 $l=\lceil R/\sqrt\epsilon\rceil$。对 $|s|\le1$，在能量不超过 $E$ 的子空间插入 $A_{v,h}^l A_{v,h}^{-l}$，由 (3)、(5)、(6) 得
$$
 \begin{aligned}
 \log\|e^{s(Q-J(v,h))}\Pi_{v,h}(E)\|
 &\le lE + l[W(v+s/l,h\cosh s)-W(v,h)]-sJ(v,h)\\
 &\le lE+C\big(l\epsilon T/R+A R T/l\big)s^2\\
 &\le 2 C_0+C' A D_*s^2 .
 \end{aligned}
$$
分别取两个方向，乘 $e^{-|s|u}$ 后在 $|s|\le1$ 内优化即得 (2)。

因此对两个均不在 $\mathcal B_A$ 的偏移，若平均荷相距 $d$，其上述两低能投影相乘的范数至多为
$2C_{C_0}\exp[-c'\min\{d,d^2/(A D_*)\}]$。在两个均荷的中点插入两侧的荷投影就可看出。这里仍未约束全部平均荷集中在很短偏移区间的可能性，也未得到阻止谱慢化的临界下界。
