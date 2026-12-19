# 荷二投影与回归的拼合

以下把[带电背景 Gram 核](background.md)、[后验迭代](visit/iterate.md)及[一次自旋回归](drift.md)连在一起。一个结论是，当荷二通道在目标窗口中占平方泡图的固定比例时，可从普通二点函数和荷二两点函数直接给出正窗的荷二投影下界，而不需要三角乘积下界。

## 无条件的混合下界

取任意有限铁磁 XY 图、零外场，写

$$
G_{ix}=C(i-x),\qquad K_{ix}=C(2i-2x),\qquad H_{ij}(x)=C(i+j-2x).
$$

则

$$
\boxed{\quad H_{ij}(x)\ge\frac12\left(G_{jx}\frac{K_{ix}}{G_{ix}}
+G_{ix}\frac{K_{jx}}{G_{jx}}\right).\quad}\tag{1}
$$

当分母为零时该比值取零。证明取[背景矩阵不等式 (2)](background.md#同时对所有端点的矩阵不等式)中的 $B=x$，即
$(G_{ix}G_{jx}-H_{ij}(x))_{ij}\succeq0$。若两个 $G$ 都正，对应二阶主子式给

$$
\frac{H_{ij}(x)}{G_{ix}G_{jx}}\ge
1-\sqrt{1-K_{ix}/G_{ix}^2}\sqrt{1-K_{jx}/G_{jx}^2}.
$$

用算术几何平均不等式即得 (1)。若某个 $G$ 为零，两边同时为零。这里保留两个**平方比值的算术平均**，没有把 $K$ 换成其平方根。[双中心反例](triangle.md)中这一级别是可达到的。

归一化 $M=\sum_i f_i z_i$，$f\ge0$，$\mathbb E|M|^2=1$，置 $u=Gf$，则

$$
H_f(x)=\mathbb E M^2\bar z_x^2\ge u_x\sum_i f_i\frac{K_{ix}}{G_{ix}}.\tag{2}
$$

## 一个有限窗的二择判据

记 $W=\operatorname{diag}(w)$，$w\ge0$，$w\ne0$，
$B=\sum_{ix}w_iw_x G_{ix}^2$，$K_w=\sum_{ix}w_iw_x K_{ix}$，$L=\sum_x w_xu_x^2$，$D=2-\mathbb E|M|^4$。定义

$$
\Psi(R)=B^{-1}\sum_{i,x} w_iw_xG_{ix}^2\,
\mathbf 1_{\{w_iG_{ix}>R\sqrt B\, f_i u_x\}}.
$$

分别在例外对和其余对上使用 $K_{ix}\le G_{ix}^2$ 与 (2)，得到对任意 $R>0$，

$$
\frac{K_w}{B}\le\Psi(R)+\frac R{\sqrt B}\sum_x w_x H_f(x).\tag{3}
$$

**条件结论。** 考察一列有限图与窗口，假设

* $\lim_{R\to\infty}\limsup\Psi(R)=0$。
* 对 $I=\operatorname{supp}w$，从 $r_I=(X_i^2-1/2)_{i\in I}$ 到 $\sqrt T r_I+Z$ 的最大相关平方不超过 $1/2$，其中 $Z$ 为独立标准高斯，$T\ge c\|w\|_2^2/B$，$c>0$ 一致。
* 在 $K_w/B\to0$ 的任意子列上，[回归残差的三次投影](drift.md#三次投影条件) $\|\Pi U\|_2$ 一致有界。

则 $D\to0$ 蕴含 $L/\sqrt B\to0$。

事实上，实场 $\sqrt2\Re M$ 的方差为一，负四阶累积量是 $3D/2$。它与[后验迭代](visit/iterate.md)中的投影系数对应为 $c_x=H_f(x)/4$。由该文式 (1)，$D\to0$ 迫使 $T\sum_{x\in I} H_f(x)^2\to0$。Cauchy–Schwarz 和第二个假设推出 $\sum_x w_x H_f(x)=o(\sqrt B)$。于是 (3) 的右边先取沿图序列的上极限，再取 $R\to\infty$，得到 $K_w/B\to0$。最后由[回归式 (6)](drift.md#荷二通道较弱时)得证。

这三项假设中，第二项只在 $K_w/B$ 保持正下界的子列上需要。第三项可减弱到 $\|\Pi U\|_2=o(\sqrt{B/K_w})$，但相应增长率仍需证明。

## 立方体上第一项的含义

设窗口中点数为 $n$，$w_i=1$，$f$ 为同窗常数测试，$g$ 为窗内 $G$ 的算术平均。若每点行均值与 $g$ 一致可比，$B\asymp n^2g^2$，则 $f_i=1/(n\sqrt g)$，$u_x\asymp\sqrt g$，$\sqrt B f_i u_x\asymp g$。此时第一项只要求 $G_{ix}/g$ 对均匀点对的平方没有尾部质量损失。若窗外还有正权，保持上述 $f_i,u_x$ 下界也足够。对格点立方体，[小尺度平方泡图尾部](../dimer-hit/highpass.md#临界自由态上的充分输入)加上固定比例分离点的 $G_{ix}\lesssim g$ 即可推出这条要求。

第二、三项尚未对三维临界自由态证明。若利用[分块通道](visit/channel.md)时只观测分离的稀疏点集，可优先使用 (2) 配合[平移放大的窗口](visit/sparse.md)，这时不必把稀疏集合本身的 $G$ 当作全窗的二点矩阵。

## 局部读数的次序

(2) 还有一个无须例外集的比较。令 $p_i=f_i u_i$，则 $\sum_i p_i=1$，单访不等式 $G_{ix}u_i\le u_x$ 给

$$
(Kp)_x\le H_f(x)\le u_x^2 .
$$

因此[回归的局部系数](drift.md#三次投影条件)
$v_x=2u_x^2-H_f(x)-(Kp)_x$ 满足

$$
2(u_x^2-H_f(x))\le v_x\le 2u_x^2-H_f(x).
$$

若后验迭代已推出 $\sum_x w_x H_f(x)=o(\sqrt B)$，则 $\mathbb E[U M\bar Q]=2L+o(\sqrt B)$，不需要先控制 $K_w$。而在 $K_w=o(B)$ 时，由 $\sum_x w_x H_f(x)\le\sqrt{2K_w}$ 也得到相同的精度。这里的 $U$ 是[角扩散回归](drift.md)中的残差。
