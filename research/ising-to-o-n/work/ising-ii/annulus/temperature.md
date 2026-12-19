# 逐点高温条件下的平方根比较

## 不限制总边强的定理

在[接缝问题](../seam.md)中，设上半图的隐藏平面点 $x_i$ 一一对应于共同记录 $m_i$，$1\le i\le k$。此处用同一个符号表示角或其单位向量。忽略仅依赖 $z$ 的正因子，半图振幅为
$$
\Psi_z(m,x)=\exp\left[
\sum_{i<j} J_{ij}x_i\cdot x_j
+\frac12\sum_{i<j} L_{ij}m_i\cdot m_j
+\sum_i x_i\cdot(c_i m_i+h_i(z))\right],
\qquad h_i(z)=\sum_l K_{il}z_l.
$$
各矩阵元素均非负，$J,L$ 对称且对角为零。外部记录 $z_l$ 可由任意多个点共用。设
$$
1/5\le c_i\le1/4,\quad \sum_l K_{il}\le1/2,\qquad
\max_i\sum_j J_{ij}\le j_*,\quad
\max_i\sum_j L_{ij}\le j_* .
$$

下述两种情形都有逐对比较
$$
\frac{\int A_z(m)A_{z'}(m)\,dm}{\int A_0(m)^2\,dm}
\le
\frac{\int B_z(m)B_{z'}(m)\,dm}{\int B_0(m)^2\,dm}
\exp\left(-10^{-3}\sum_i c_i^2 |h_i(z)-h_i(z')|^2\right).
\tag{1}
$$

* 任意记录与 $j_*\le0.002$。
* 每个 $i$ 均有 $|h_i(z)|=|h_i(z')|$，且 $j_*\le0.01$。特别是每个点接一个末端记录时，不限制两组记录的角度。

此处 $k$ 和全图耦合之和没有上界。与[多个隐藏点的弱网络比较](block.md)相比，直接记录边可取 $c_i=0.23$ 和 $K_{il}=0.45$。限制转移到了 $x$ 内部及 $m$ 内部的逐点耦合上。目前的常数不能把 $0.23$ 用作所有隐藏点之间的边强。本页没有包含经未观测体点传来的任意相互作用。

## 对角比较与对数似然的方差

令 $A_z^2$ 和 $B_z^2$ 分别在 $m$ 上归一化为密度 $P_{A,z}$ 和 $P_{B,z}$。合并图中 $A_z^2$ 是同一组 $z$ 在两侧重复时的配分。拆点图中的读数是 $B_z^2$。在拆点图逐步加回两份 $x_i$ 之间的耦合至无穷，由[双角比较](twist.md)得
$$
\frac{\int A_z^2}{\int A_0^2}\le\frac{\int B_z^2}{\int B_0^2}.
$$
因此只需比较两对概率密度的 Hellinger 内积。记 $h=h(z)$，$h'=h(z')$。两个模型的 $m$ 上对数权重均可写为
$$
\begin{aligned}
F(m,h)&=\sum_{i<j} L_{ij}m_i\cdot m_j+p\log Z(m,h),\\
Z(m,h)&=\int\exp\left[g\sum_{i<j}J_{ij}x_i\cdot x_j
+g\sum_i x_i\cdot(c_i m_i+h_i)\right]dx,
\end{aligned}
$$
其中 $A$ 用 $(g,p)=(2,1)$，$B$ 用 $(1,2)$。取
$$
H(m)=F(m,h)-F(m,h'),\qquad
d\mu_t(m)\propto e^{t F(m,h)+(1-t) F(m,h')}dm,\quad 0\le t\le1 .
$$
对任一模型的密度 $P_z,P_{z'}$，
$$
-\log\int\sqrt{P_z P_{z'}}
=\frac12\int_0^1\min(t,1-t)\operatorname{Var}_{\mu_t}(H)\,dt.\tag{2}
$$
这是对 $\log\int P_z^t P_{z'}^{1-t}$ 作两次积分，端值均为零。写
$$
q_i=h_i-h_i',\qquad w_i=c_i|q_i|,\qquad W^2=\sum_i w_i^2 .
$$
下文对每个 $t$ 证明 $A$ 的方差至少超过 $B$ 的方差 $0.008W^2$，足以由 (2) 推出 (1)。

## 单点协方差

记 $r(u)=I_1(u)/I_0(u)$，$K(v)=\nabla^2\log I_0(|v|)$ 为一圆自旋在向量场 $v$ 下的协方差矩阵。以下用到
$$
0\preceq K(v)\preceq\tfrac12 I,\qquad
\|K(v)-K(v')\|\le0.35 |v-v'|.\tag{3}
$$
写 $\lambda(y)=r(\sqrt y)/\sqrt y$。由 [Bessel 乘积公式](https://dlmf.nist.gov/10.21.E15)，$b_n$ 为 $J_0$ 的正零点时
$$
\lambda(y)=\sum_n\frac2{b_n^2+y},\quad
K(v)=\lambda(|v|^2)I+2\lambda'(|v|^2)vv^{\mathsf T}.
$$
$\lambda(0)=1/2$，$\lambda'(0)=-1/16$，故 $\sum b_n^{-2}=1/4$，$\sum b_n^{-4}=1/32$。取 $v=(u,0)$ 和单位方向 $d$，则
$$
\partial_d K(v)=2u\lambda'(u^2)
\begin{pmatrix}
(3+2u^2\lambda''(u^2)/\lambda'(u^2))d_1&d_2\\
d_2&d_1
\end{pmatrix}.
$$
括号系数在 $[-1,3]$，后面矩阵的范数至多三，由两端值及凸性即可。又
$$
2u |\lambda'(u^2)|=\sum_n\frac{4u}{(b_n^2+u^2)^2}
\le\frac9{4\sqrt3}\sum_n b_n^{-3}
\le\frac9{4\sqrt3\sqrt{128}}.
$$
乘三小于 $0.35$，故 (3) 成立。

最小特征值是 $r'(u)$，它作为 $u^2$ 的函数在 $0\le u\le1.5$ 上递减且凸。事实上
$$
r'(u)=\sum_n\frac2{b_n^2}\frac{1-u^2/b_n^2}{(1+u^2/b_n^2)^2},
$$
各项都具有上述性质，因为 $b_n>1$，这从 $J_0$ 在 $[0,1]$ 的交错级数即可看出。还用到
$$
r'(\sqrt{9/8})\ge0.34,\qquad r'(3/4)\ge0.40 .
$$
由 $r'=1-r/u-r^2$ 和相邻 Bessel 递推给出的 $r/u\le[2+u^2/(4+u^2/6)]^{-1}$ 可直接代入。

## 单点对数似然

令 $H^0=\sum_i H_i^0(m_i)$ 表示将 $J$ 置零所得的 $H$，则
$$
H_i^0(m_i)=p\log \frac{I_0(g|h_i+c_i m_i|)}{I_0(g|h_i'+c_i m_i|)} .
$$
记 $\sigma_0$ 为 Haar 标准差。对 $A$ 和 $B$ 分别有
$$
\sigma_0(H_i^0)\ge l\,w_i/\sqrt2\quad(A),\qquad
\sigma_0(H_i^0)\le u\,w_i/\sqrt2\quad(B),\tag{4}
$$
其中一般情形 $(l,u)=(1.36,1.042)$，等模情形可取 $(1.56,1)$。并且两种情形都有 $\operatorname{osc} H_i^0\le p g^2 w_i$。

证明时把 $m_i$ 延拓到单位圆盘，令 $h_{i,v}=h_i'+v q_i$。有
$$
\nabla_{m_i}H_i^0
=p g^2 c_i\int_0^1 K(g(h_{i,v}+c_i m_i))q_i\,dv.\tag{5}
$$
振幅界由 (3) 即得。对 $A$，按圆盘面积概率平均，$g^2\mathbb E|h_{i,v}+c_i m_i|^2\le9/8$。由上面的凸性和 Jensen，(5) 中圆盘平均的协方差矩阵至少为 $0.34 I$。由散度定理，$\mathbb E_{\rm Haar}(m_i H_i^0)$ 等于圆盘平均梯度的一半。只保留沿 $q_i$ 的第一谐波即给出 $l=1.36$。对 $B$，$2K$ 的谱在 $[0.8,1]$。因此
$$
|H_i^0(m_i)-H_i^0(0)-0.9 c_i m_i\cdot q_i|\le0.1 w_i .
$$
其 Haar 标准差至多 $(0.9+0.1\sqrt2)w_i/\sqrt2$。

若 $|h_i|=|h_i'|$，$H_i^0$ 的 Haar 均值为零。在两次取值间对 $m_i\cdot h_i$ 作差分，得到 $H_i^0$ 为 $c_i m_i\cdot q_i$ 乘某个 $p g^2\lambda(g^2|h_i+c_i m_i|^2)$ 的中间值。由 $\lambda(y)\ge1/(2+y/4)$ 及 $\lambda\le1/2$ 得 $A$ 的系数至少 $1.56$，$B$ 至多一。这里的圆盘原点 $0$ 与全对齐角的记号按自变量区分。

## 逐点影响

使用如下有限图 Dobrushin 估计。记 $\delta_i f$ 为只改变第 $i$ 个变量时的最大振幅。设改变第 $j$ 个变量导致第 $i$ 个单点条件律变动的全变差至多 $C_{ij}$，取对称非负矩阵 $C$ 且 $C_{ii}=0$，行和至多 $\eta<1$。则
$$
|\operatorname{Cov}(f,g)|\le\tfrac14\delta(f)^{\mathsf T}(I-C)^{-1}\delta(g).\tag{6}
$$
可直接用逐点更新证明。令 $P$ 为均匀选一点重采样的算子，有 $\delta(P f)\le [(1-1/k)I+C/k]\delta(f)$。因此 $P^n f$ 一致趋于均值。把协方差写为 $\sum_{n\ge0}\langle(I-P)P^n f,g\rangle$，每项为单点条件协方差的平均，用振幅乘积的四分之一控制再求几何级数即得 (6)。另一个常用事实是，两个对数权重之差振幅至多 $v$ 时，其归一化律的全变差至多 $\tanh(v/4)\le v/4$。将似然比限制在 $[b,be^v]$ 并固定均值一，由凸性用两端分布最大化绝对偏差，再对 $b$ 优化即可。

### 隐藏点

固定 $m,h$，对 $x$ 的条件图取 $C_x=gJ$，行和至多 $e=g j_*$。记 $D_x=(I-C_x)^{-1}$。任取单位向量 $a,b$。当 $i\ne j$ 时，
$$
|\operatorname{Cov}(a\cdot x_i,b\cdot x_j)|\le\tfrac12(D_x-I)_{ij}.\tag{7}
$$
事实上先把第一项换为其给定其余点的条件均值，该均值对 $x_l$ 的振幅由 (3) 控制在 $gJ_{il}$。再用 (6) 即得。$i=j$ 时，与 $J=0$ 的协方差矩阵相比，算子范数的变化至多
$$
0.35 e+e^2/4.\tag{8}
$$
因为给定其余点后，局部场偏移至多 $e$，条件协方差用 (3)。条件均值偏移至多 $e/2$，其方差至多 $e^2/4$，用全协方差公式即可。

### 共同记录

对 $\mu_t$，可取控制矩阵的非对角元
$$
(C_m)_{ij}=L_{ij}+\tfrac12p g^2 c_i c_j(D_x-I)_{ij},
\qquad
\eta=j_*+\frac{p g^2}{32}\frac{e}{1-e}.
$$
这里 $\eta$ 为行和上界。事实上，对 $m_i,m_j$ 沿圆盘中两条弦作差分，$p\log Z$ 的混合二阶导数由 (7) 控制，弦长至多二，再用全变差界。这也适用于 $h$ 与 $h'$ 的凸组合权重。

比较 $\mu_t$ 中 $m_i$ 的单点条件对数权重和 $J=L=0$ 时的单点插值。两者之差振幅不超过
$$
v=2j_*+p g e/4.
$$
第一项来自 $L$。第二项来自 $\nabla_{m_i}(p\log Z)=pg c_i\mathbb E x_i$，其中均值因 $J$ 改变至多 $e/2$。再对无内部耦合的单点插值本身给出密度界。以 $m_i\cdot h_i=0$ 的值为基准，单点对数权重对 $m_i\cdot h_i$ 递增且凹，斜率至多 $(p g^2/2)c_i$，对 $h_i'$ 同理。

* $A$ 的对数权重至少为基准减 $1/4$。对两项分别用零点切线上界，平均后的线性函数振幅半径至多 $1/4$，故归一化因子相对基准至多 $I_0(1/4)\le e^{1/64}$。
* $B$ 的对数权重至多为基准加 $1/8$。由 $e^x\ge1+x$ 和单点斜率界，归一化因子相对基准至少 $1-1/(8\pi)$，因为负半周的余弦负部 Haar 均值为 $1/\pi$。

故实际边缘密度在 $A$ 中至少 $e^{-1/4-1/64-v}$，在 $B$ 中至多 $e^{1/8+v}/(1-1/(8\pi))$。用方差对常数最小化的表示把 (4) 转回实际边缘。其余不同点协方差用 (6) 和振幅界，得到
$$
\begin{aligned}
\operatorname{Var}_{\mu_t}(H^0)&\ge
\left(\frac{l^2}2 e^{-1/4-1/64-v}-\frac{4\eta}{1-\eta}\right)W^2 &&(A),\\
\operatorname{Var}_{\mu_t}(H^0)&\le
\left(\frac{u^2}2\frac{e^{1/8+v}}{1-1/(8\pi)}+\frac{\eta}{1-\eta}\right)W^2 &&(B).
\end{aligned}\tag{9}
$$

### 似然差的修正

对 $m_i$ 沿弦、对场沿 $h'+v q$ 作混合差分。用 (7)、(8) 得
$$
\tfrac12\delta_i(H-H^0)\le p g^2 c_i
\left[(0.35 e+e^2/4)|q_i|
+\tfrac12\sum_{j\ne i}(D_x-I)_{ij}|q_j|\right].
$$
因 $c_i/c_j\le5/4$，再用 (6)，得到
$$
\sqrt{\operatorname{Var}_{\mu_t}(H-H^0)}
\le \frac{5 p g^2}{4\sqrt{1-\eta}}
\left(0.35 e+e^2/4+\frac{e}{2(1-e)}\right)W.\tag{10}
$$

将 (9) 的下界开方后减 (10)，或上界开方后加 (10)。对 $W>0$，取保守舍入得到

| 条件 | $A$ 的标准差除以 $W$ 至少 | $B$ 的标准差除以 $W$ 至多 |
| --- | --- | --- |
| $j_*\le0.002$ | $0.816$ | $0.809$ |
| 等模且 $j_*\le0.01$ | $0.837$ | $0.807$ |

两行平方之差均大于 $0.008$。$W=0$ 时两组场完全一致。由 (2) 和对角比较得到 (1)。
