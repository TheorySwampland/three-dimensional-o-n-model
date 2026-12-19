# 边强至 0.47 的任意方向外场协方差

## 结论

有限铁磁 $XY$ 图的各点可有任意强度、任意方向的外场。边强矩阵 $J$ 对称，对角为零，平行边先合并。若
$$
J_{ij}\le0.47,\qquad \|J\|_{2\to2}<2,
$$
则对 $D_i f=f-\mathbb E[f\mid x_{V\setminus\{i\}}]$ 有
$$
|\operatorname{Cov}(f,g)|\le
\sum_{i,j}[(I-J/2)^{-1}]_{ij}\|D_i f\|_2\|D_j g\|_2.\tag{1}
$$
特别地，对任意向量 $u_i,v_j$，
$$
\left|\operatorname{Cov}\left(\sum_i u_i\cdot x_i,\sum_j v_j\cdot x_j\right)\right|
\le\sum_{i,j}[(2I-J)^{-1}]_{ij}|u_i||v_j|.\tag{2}
$$
这适用于最大度四、每边至多 $0.47$ 的整个有限平面图，且右侧核的行和至多 $1/(2-4\cdot0.47)$。三维全图没有得到相同的谱条件。

由[从二点到有限图](correlation.md#从二点到任意有限图)，只需对两个单位圆自旋证明
$$
\rho(x,y)\le t/2\qquad(0\le t\le0.47),\tag{3}
$$
其中 $t$ 是两点耦合，$\rho$ 是两点任意零均值、单位方差实函数的最大相关。给定其余点后场可在任意方向，这正是 (3) 需要全方向的原因。以下论证有一处有限有理数比较，给出[纯整数代码](radial.py)及其所验证的全部公式。另有仅用手算、范围较小的[两点估计](correlation.md)。

## 消去秩一项

下设 $0<t\le T=0.47$，$s=t/T$，$r(h)=I_1(h)/I_0(h)$。如[两点的中心化核](correlation.md#中心化的核)，选独立的两个单点参考律，各自的场向量为 $H,G$，使联合律相对于它们的乘积密度正比于
$$
e^{t X\cdot Y},\qquad X=x-\mathbb E_H x,\qquad Y=y-\mathbb E_G y.
$$
具体地，若原场为 $h_0,g_0$，解 $H=h_0+t\mathbb E_G y$、$G=g_0+t\mathbb E_H x$，由单点均值的 $1/2$-Lipschitz 性知有唯一解。记 $h=|H|,k=|G|$，
$$
d_G(X)=\mathbb E_G e^{tX\cdot Y},\qquad d_H(Y)=\mathbb E_H e^{tX\cdot Y}.
$$
这两个函数至少为一。将边缘的 $L^2$ 空间等距变到参考律的 $L^2$ 空间后，条件期望的核为 $e^{tX\cdot Y}/\sqrt{d_G(X)d_H(Y)}$。第一奇异值为一，第二奇异值为 $\rho$。减去同分母、分子为一的秩一核，余项范数给出 $\rho$ 的上界。

定义单点特征向量和算子范数
$$
\Phi_t(X)=\bigoplus_{n\ge1}\sqrt{\frac{t^{n-1}}{n!}} X^{\otimes n},
\qquad
N_h(t)=\left\|\mathbb E_H[\Phi_t(X)\Phi_t(X)^{\mathsf T}]\right\|.
$$
因 $e^{t X\cdot Y}-1=t\langle\Phi_t(X),\Phi_t(Y)\rangle$，得
$$
\frac{\rho}{t}\le
\frac{\sqrt{N_h(t)N_k(t)}}{\sqrt{\inf_X d_G(X)\inf_Y d_H(Y)}}.\tag{4}
$$

## 单点径向界如何给出常数一半

将要证明的单点界是
$$
N_h(t)\le\frac12+s^2 C(h),
\qquad C(h)=\max(-0.020,\ 0.018-0.036 h^2).
\tag{5}
$$
若 $h,k$ 中至少一个不小于 $1.03$，则 $C(h)+C(k)\le0$。此时算术几何平均和分母至少一已给出 (3)。

以下令 $h,k\le1.03$。由[单点协方差及其导数界](temperature.md#单点协方差)，$P(v)=\log I_0(|v|)$ 的 Hessian 是 $0.35$-Lipschitz，最小特征值为 $r'(|v|)$。又 $r'(k)\ge1/2-3k^2/16$，这是 $r'(\sqrt y)$ 的凸性给出的原点切线。由 Taylor 下界，
$$
\begin{aligned}
\log d_G(X)
 &=P(G+tX)-P(G)-t X\cdot\nabla P(G)\\
 &\ge t^2 |X|^2\left(1/4-3k^2/32-0.35\,T|X|/6\right).
\end{aligned}
$$
有 $1-h/2\le|X|\le1+h/2$，因为 $r(h)\le h/2$。右侧作为 $|X|$ 的函数在 $[0,1.515]$ 上递增，故
$$
\log d_G(X)\ge s^2 T^2\left[(1-h)(1/4-0.35T/6)-3k^2/32\right].
$$
交换 $h,k$ 后取两个下界的均值，它至少为 $s^2(C(h)+C(k))$。事实上把两者之差除以 $s^2$ 后，下界是
$$
A-0.036-\tfrac A2(h+k)+B(h^2+k^2),
\quad
A=T^2(1/4-0.35T/6),\qquad B=0.036-3T^2/64,
$$
其最小值 $A-0.036-A^2/(8B)>0.0013$。因此 (4) 的分母至少为 $1+s^2(C(h)+C(k))$，分子由 (5) 至多是此式的一半。这里显式保留了条件期望核的归一化。

## 单点特征的截断

令 $X=(X_1,X_2)=(\cos\theta-r(h),\sin\theta)$，其中角密度为 $e^{h\cos\theta}/I_0(h)$。如[单点四阶与六阶估计](correlation.md)，
$$
\mathbb E|X|^4\le 1-r(h)^4,\qquad \mathbb E|X|^6\le2.3,\qquad |X|\le2 .
$$
将映射 $f\mapsto\mathbb E[f\Phi_t]$ 按目标空间的正交块拆开，它的范数平方至多各块范数平方之和。

若 $h\ge4$，一次块的范数平方为 $r(h)/h\le r(4)/4<0.2175$。其余阶用迹控制，总和至多
$$
(1-0.85^4)\frac{e^{4T}-1-4T}{16T}<0.234,
$$
这里用了 $0.85<r(4)<0.87$，可由 Bessel 级数的前十一项得出，余项至多首个略去项乘 $36/35$。故 (5) 成立。

若 $0\le h\le4$，取至六阶。其余部分的范数平方至多
$$
\sum_{n\ge7}\frac{t^{n-1}}{n!}\mathbb E|X|^{2n}
\le s^6\frac{2.3\cdot 4^4 T^6}{7!(1-4T/8)}
<0.00165 s^2 .\tag{6}
$$

## 低阶部分

以 $M_{i,j}=\mathbb E[X_1^i X_2^j]$ 记矩。对 $X_2$ 的反射使偶、奇两块正交，分别用 $p=0,1$ 标记。在每个块中，一次特征为 $X_1$ 或 $X_2$。其余特征在 $t=T$ 时为
$$
\sqrt{a_{n,l}} X_1^{n-l} X_2^l,
\qquad
a_{n,l}=\binom nl\frac{T^{n-1}}{n!},
\quad 2\le n\le6,\quad 0\le l\le n,\quad l\equiv p\pmod2 .
$$
这里合并了张量中的相同坐标。再把余下特征分为组 $2$ 和组 $3$，分别指恰二阶及三至六阶。各组下标集合记为 $I_2,I_3$，定义
$$
\begin{aligned}
K&=M_{2-2p,2p},\\
R_j&=\sum_{(n,l)\in I_j}a_{n,l} M_{2(n-l),2l},\\
B_j&=\sum_{(n,l)\in I_j}a_{n,l} M_{n-l+1-p,l+p}^2,\\
W&=\sum_{(n,l)\in I_3,(2,i)\in I_2}
a_{n,l} a_{2,i} M_{n-l+2-i,l+i}^2 .
\end{aligned}\tag{7}
$$
$R_j$ 为该组的迹，$B_j$ 为与一次块之间的矩阵块的范数平方，$W$ 为两组之间矩阵块的 Hilbert–Schmidt 范数平方。对三块的任意向量，先在每块取范数，利用 $t=sT$ 和 $s\le1$，可用如下实对称矩阵的二次型作上界
$$
\begin{pmatrix}
K&\sqrt{s B_2}&s\sqrt{B_3}\\
\sqrt{s B_2}&R_2&s^{3/2}\sqrt W\\
s\sqrt{B_3}&s^{3/2}\sqrt W&R_3
\end{pmatrix}.
$$

写 $c=C(h)-0.00165$，$\lambda=1/2+\min(c,0)$，以及
$$
\Delta=(\lambda-R_2)(\lambda-R_3)-W.
$$
下一节的有理数证书给出
$$
R_2+R_3\le0.208,\qquad \Delta>0,\qquad
K+\frac{(\lambda-R_3)B_2+(\lambda-R_2)B_3+2\sqrt{B_2B_3W}}{\Delta}
\le1/2+c .
\tag{8}
$$

### 从一个端点控制全部边强

令 $A=(\lambda-R_3)B_2/\Delta$，$B=((\lambda-R_2)B_3+2\sqrt{B_2B_3W})/\Delta$。有
$$
A\le2(1/2-K).\tag{9}
$$
以下说明这一补充界，以免把正边强端点的检验直接当成全部较小边强的检验。记 $l=\lambda_0(h^2)$，其中 $\lambda_0(y)=r(\sqrt y)/\sqrt y$。由[三阶矩计算](correlation.md#前两阶)，偶块 $K=l+2h^2\lambda_0'(h^2)$，奇块 $K=l$。有
$$
B_2\le \frac T2\frac54(1/2-K).
$$
事实上偶块的三阶张量行范数平方至多 $10(2h\lambda_0')^2\le(5/4)(1/2-K)$，用 $|\lambda_0'|\le1/16$。奇块的对应量为 $2(2h\lambda_0')^2\le(1/2)(1/2-l)$，用 Bessel 乘积给出的 Cauchy 界。因 $W\le R_2 R_3$，有 $A\le B_2/(\lambda-R_2-R_3)$。代入 $\lambda\ge0.47835$ 和 (8) 得 (9)。

现在对低阶块作 Schur 补，比较目标 $1/2+s^2 c\ge\lambda$。右下两组的分母行列式至少为 $\Delta$，其逆矩阵各对角项最多取 $s=1$、目标为 $\lambda$ 时的值，非对角项至多该值乘 $s^{3/2}$。因此一次块与 Schur 修正之和至多 $K+sA+s^2B$。由 (8)、(9)，
$$
K+sA+s^2B
\le 1/2+s^2c-(1-s)\big[(1+s)(1/2-K)-sA\big]
\le1/2+s^2c .
$$
加上 (6) 完成 (5) 和 (3)。

## 有理数证书

[radial.py](radial.py) 只用整数、阶乘、二项式系数和向下取整的整数平方根。它验证整个区间上的 (8)，不使用浮点采样。复算命令为

```sh
uv run --offline --no-project python radial.py
```

将 $[0,4]$ 分成 $800$ 个闭区间 $[a,b]$，每段长度 $1/200$。记
$$
F_{ij}(x)=\sum_{n=0}^{31}\frac{x^n}{n!}\int \cos^{i+n}\theta\sin^j\theta\,d\theta,
\qquad \tau=2\cdot4^{32}/32!.
$$
这里只取 $j$ 偶，系数都非负。Haar 矩的奇次项零，偶次项为
$$
\int \cos^{2u}\theta\sin^{2v}\theta\,d\theta
=\frac{(2u)!(2v)!}{4^{u+v}u!v!(u+v)!}.
$$
余项由指数级数的几何尾界控制在 $[0,\tau]$ 内。因此原始矩 $\mathbb E_h\cos^i\theta\sin^j\theta$ 在
$$
\left[\frac{F_{ij}(a)}{F_{00}(b)+\tau},\,
\frac{F_{ij}(b)+\tau}{F_{00}(a)}\right]
$$
内。$r(h)$ 就是原始矩 $(1,0)$。利用二项式展开，把中心化矩 $M_{ij}$ 的每个正项、负项分别按有利于上下界的方向取端点。

程序在尺度 $10^{14}$ 上向外取整，用矩绝对值上界代入 (7)，$c$ 及 $\lambda$ 则用 $h=b$ 处的向下舍入值。对应的正矩阵逆按元素单调，故这样只会放大 (8) 左侧。程序逐格检查行列式为正和不等式成立，并给出如下全局整数上界。第二行是 (8) 最后一个不等式左侧减去右侧的上界。
$$
R_2+R_3\le \frac{20747421757612}{10^{14}},\qquad
\text{差值}\le-\frac{41737880119}{10^{14}}.
$$
