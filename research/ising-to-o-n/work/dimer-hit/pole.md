# 达到双层高斯极点与单层临界亏损的等价性

[双副本重叠压力的高斯极点判据](../loop/overlap.md)给出极点内的上界及极点处的必要发散。这里证明反方向。若二点谱的平方和不流失且最大特征值与其余谱分离，只要最高模式的归一化四阶亏损有正下界，重叠压力一直到高斯极点以外的某个固定区间都一致有界。

本节用单分量协方差 $C$。因此 XY 的点积二点函数是 $G=2C$。量纲与[高通判据](highpass.md)的点积约定不同。

## 有限图序列

考虑有限铁磁 Ising、XY 模型，或其零场自由无限体积态在有限窗口的限制。取非负权 $w_i$，置 $X_i=\sqrt{w_i}\,s_i$，$T=\sqrt w\, C\sqrt w$，$N=1,2$。设 $T$ 的最大特征值 $\lambda>0$，取非负 Euclidean 单位特征向量 $v$。将 $X$ 再除以 $\sqrt\lambda$ 得 $Y$，单分量协方差是 $K=T/\lambda$。令 $Y'$ 为独立同分布副本。记
$$
Z(q)=\mathbb E\exp\left(q\sum_i Y_i\cdot Y'_i\right),\qquad
d(v)=-\kappa_4\!\left(\sum_i v_i Y_i^1\right)/3.
$$
协方差匹配的高斯场对应 $\det(I-q^2 K^2)^{-N/2}$，阈值正好为 $q=1$。

**定理。** 沿任意这样的序列，按递减顺序记 $K$ 的特征值 $1=\lambda_1\ge\lambda_2\ge\cdots\ge0$，不足的用零补齐。假定
$$
\sup\lambda_2\le 1-\gamma\quad(\gamma>0),\qquad
\lim_{m\to\infty}\sup\sum_{j>m}\lambda_j^2=0.
\tag{1}
$$
则以下条件等价。

* $\inf d(v)>0$。
* $\sup Z(1)<\infty$。
* 存在 $\varepsilon>0$，使 $\sup Z(1+\varepsilon)<\infty$。

上下确界在序列上取，亦可只要求去掉有限前缀后成立。第三条推出第二条由实偶矩为非负得到。第二条推出第一条甚至无需 (1)，直接用[极点下界](../loop/overlap.md) $Z(1)\ge c_N d(v)^{-N/4}$。下文证明第一条推出第三条。

## 一层高斯化

令 $\Gamma$ 是与 $Y$ 协方差相同、独立于它的实高斯向量。由[分量配对界](../os/cluster.md)，任意坐标列表 $I$（每个坐标含顶点和分量），均有
$$
0\le m_I:=\mathbb E Y_I\le m_I^G:=\mathbb E \Gamma_I .
$$
这里 $Y_I$ 为列表坐标的积。故逐阶有
$$
\mathbb E (Y\cdot Y')^k=\sum_{|I|=k}m_I^2
\le\sum_{|I|=k}m_I m_I^G=\mathbb E (Y\cdot \Gamma)^k.
$$
对高斯层积分而保留自旋层得到
$$
Z(q)\le \mathbb E\exp\left(\tfrac12 q^2 Q(K)\right),\qquad
Q(H)=\sum_{i,j}H_{ij}Y_i\cdot Y_j .
\tag{2}
$$
这一步使主模式仍能使用自旋的严格 Lee–Yang 亏损。两层都替换为高斯时，在所需参数处已发散。

## 单层严格的方向界

设 $d(v)\ge d_0>0$。对任意非负单位向量 $a$ 及 $s\in\mathbb R$，有统一 $\eta>0$ 使
$$
\mathbb E e^{s\sum_i a_iY_i^1}
\le 2\exp((1-\eta)s^2/2).
\tag{3}
$$
事实上其方差 $V_a=a^{\mathsf T} K a\le1$。写 $U_a=\sum a_i Y_i^1$，由 Wick 上界对任意实向量 $b$ 都有
$\|U_b\|_4\le3^{1/4}\|b\|_2$，只需先把 $b$ 取逐点绝对值。四次差分解给出
$$
|\mathbb E U_a^4-\mathbb E U_v^4|\le12\|a-v\|_2,\qquad
|V_a^2-1|\le4\|a-v\|_2 .
$$
若 $\|a-v\|_2\le d_0/16$，则 $V_a^2-\mathbb E U_a^4/3\ge d_0/2$。按[单方向的 Lee–Yang 乘积](../loop/overlap.md)写
$$
\mathbb E e^{s U_a}=\prod_\ell (1+p_\ell s^2/2),\qquad
\sum p_\ell=V_a,\qquad
\sum p_\ell^2=V_a^2-\mathbb E U_a^4/3.
$$
于是某个 $p_\ell\ge d_0/2$。对这一项用 $1+x\le2e^{x/2}$，其它项用 $1+x\le e^x$。若 $\|a-v\|_2>d_0/16$，因为 $a,v$ 非负，(1) 给
$$
V_a\le1-\gamma(1-\langle a,v\rangle^2)
\le1-\tfrac12\gamma(d_0/16)^2 .
$$
只需普通 Wick 上界。两种情形给出 (3)，可取 $\eta=\min\{d_0/4,\gamma d_0^2/512\}$。

对任意实向量场 $h_i\in\mathbb R^N$，有
$$
\mathbb E e^{\sum_i h_i\cdot Y_i}
\le \mathbb E e^{\sum_i |h_i|Y_i^1}
\le 2 e^{(1-\eta)\sum_i |h_i|^2/2}.
\tag{4}
$$
第一式在 Ising 由展开后逐项非负得到，在 XY 由每点指数按角度 Fourier 级数展开，所有 Bessel 系数及自旋的整数荷矩非负，取绝对值去掉外场方向。第二式用 (3)。这里未对任意有符号方向直接假设 Lee–Yang 性质。

## 低秩及余项

将 $K=L+H$，$L$ 为前 $m$ 个特征向量的谱截断。对 $s(1-\eta)<1$，$s\ge0$，按 $N$ 份独立协方差 $sL$ 的实高斯向量线性化，再应用 (4) 得
$$
\mathbb E e^{sQ(L)/2}
\le2\prod_{j\le m}(1-(1-\eta)s\lambda_j)^{-N/2}
\le2(1-(1-\eta)s)^{-mN/2}.
\tag{5}
$$

余项 $H$ 半正定，但矩阵元可能有符号。记 $H_+$ 为**逐项绝对值**，其 Frobenius 范数与 $H$ 相同。取 $s\ge0$，使 $s\|K\|_{\mathrm F}\|H\|_{\mathrm F}\le1/2$。将 $e^{sQ(H)/2}$ 展开，各坐标矩先用绝对值，再以高斯 Wick 主化。由此
$$
\mathbb E e^{sQ(H)/2}
\le \mathbb E e^{s\sum_{ij}(H_+)_{ij}\Gamma_i\cdot\Gamma_j/2}
=\det(I-s K^{1/2}H_+ K^{1/2})^{-N/2}\le e^{N/2}.
\tag{6}
$$
确实 $K^{1/2}H_+ K^{1/2}$ 的迹范数至多 $\|K\|_{\mathrm F}\|H\|_{\mathrm F}$，由 Schatten 的 $4,2,4$ Hölder 不等式得到。所有特征值绝对值乘 $s$ 后至多 $1/2$，保证高斯积分的幂级数可以绝对积分，且 $-\log(1-x)\le2|x|$ 足以给出末式。没有将 $H_+$ 误认为半正定。

选 $q>1$、$p>1$ 使 $p q^2 (1-\eta)<1$，置 $p'=p/(p-1)$。由 (1) 可固定 $m$，使 $p'q^2\|K\|_{\mathrm F}\|H\|_{\mathrm F}\le1/2$ 在全序列成立。对 (2) 用 Hölder，低秩项以 (5) 取 $s=p q^2$，余项以 (6) 取 $s=p'q^2$，即得一致上界。

## 如何接到三维临界问题

取 $w$ 为立方体 $D=\{1,\ldots,R\}^3$ 指示，在其上写点积核 $G$。假设[高通判据的平方尾部](highpass.md)式 (6) 成立。则 (1) 也成立，且最高向量 $v$ 所有坐标一致可比于 $R^{-3/2}$。证明如下。

置 $n=R^3$，$X_R=\sum_{|x|_\infty\le R}G(0,x)$。$G$ 的最大特征值 $\ell=N\lambda$ 由行和上界和常向量的 Rayleigh 商夹在 $cX_R$ 与 $CX_R$ 之间。[块逼近](highpass.md)式 (7) 直接给 (1) 的平方尾部，因为秩 $k^3$ 的块逼近误差控制相应最优谱截断。另由小尺度平方尾部及 Cauchy–Schwarz 可取固定小 $a>0$ 使 $X_{\lfloor aR\rfloor}\le X_R/2$；用[轴向对数凸性](../infrared/scale.md)的同一论证得 $G_{ij}\ge cX_R/n$ 在 $D$ 中成立。每行平方和至多 $CX_R^2/n$，因远离对角线时可用逐点轴向上界。由 $\ell v_i=(Gv)_i$ 及 $\|v\|_2=1$ 得 $v_i\le C/\sqrt n$，再用 $\sum v_i\ge 1/\|v\|_\infty$ 和逐项下界得 $v_i\ge c/\sqrt n$。因而存在 $\gamma>0$ 使 $G-\gamma\ell vv^{\mathsf T}$ 逐项非负，此矩阵有正特征向量 $v$、特征值 $(1-\gamma)\ell$，所以其余特征值不超过它，给出谱隙。

同分量负四阶累积量逐项非负，故 $d(v)$ 与用整个立方体磁化和所得的归一化亏损双向比较。于是当平方尾部成立时，立方体归一化亏损的一致正下界等价于在精确的高斯极点 $2/\ell$ 对 XY 双层重叠 $\sum_{x\in D} s_x\cdot s'_x$ 有一致指数矩，甚至等价于在稍大一点的系数处有此界。这里尚未无条件证明极点处的有界性，也没有从非高斯性推出任意大参数的重叠指数矩。
