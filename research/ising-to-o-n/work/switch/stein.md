# 全纯多项式的乘法与 Gaussian 方向导数

这是一个零场的有限图变分判据。正系数方向的估计无条件成立。目标中的平方泡图下界等价于只在一个带负对角的二次多项式族上允许二阶误差的估计。更弱的超线性误差也足以在定性上排除 Gaussian 极限。以下明确给出这些说法的范围。

## 正系数乘法界

沿用[回归判据](regression.md)的记号。$M=\sum_i f_i z_i$，$f_i\ge0$，$\mathbb E|M|^2=1$，$u=Gf$。取形式全纯多项式 $P$，先求导再代入 $z_i=e^{\mathrm i\theta_i}$。写

$$
\partial_u P=\sum_i u_i\frac{\partial P}{\partial z_i},\qquad
\mathcal E(P,Q)=\langle P,Q\rangle+\langle\partial_u P,\partial_u Q\rangle-\langle MP,MQ\rangle,
$$

其中 $\langle P,Q\rangle=\mathbb E[P\bar Q]$，对实系数为实数。记 $\mathcal E(P)=\mathcal E(P,P)$。在相同协方差的圆对称复 Gaussian 场中，乘以 $M$ 的伴随是 $\partial_u$，故 $\mathcal E$ 恒为零。

对当前铁磁 XY 模型，若 $P,Q$ 系数均非负，则无条件有

$$
\mathcal E(P,Q)\ge0.\tag{1}
$$

证明时可限同次齐次项。对 $\langle MP,MQ\rangle$ 按 $M$ 的一个正外腿分类，展开为[两套同源定向](identity.md)。第一套均匀配对，把指定正腿连到的负腿及整条迹反向，第二套不动。给定这两个标签时变换保权可逆。舍弃变换后标签相连的限制，则该项至多为这对标签的二点函数乘剩余电荷关联。若伙伴来自 $\bar M$，求和后给出 $\langle P,Q\rangle$。若来自 $\bar Q$，有顺序标签的选择恰给 $\langle P,M\partial_u Q\rangle$。再对唯一标记的负 $M$ 腿用相同的操作，它必须连到 $P$ 中的一条正腿，故

$$
\langle MP,MQ\rangle
\le\langle P,Q\rangle+\langle P,M\partial_u Q\rangle
\le\langle P,Q\rangle+\langle\partial_u P,\partial_u Q\rangle .
$$

允许外腿重合。这里的正性是按单项式逐项的，不是对所有带符号系数的二次型半正定性。

## 两条方向

令 $w_i\ge0$，置

$$
Q=\sum_i w_i z_i^2,\qquad N=\sum_i w_i u_i z_i,\qquad
L=\sum_i w_i u_i^2,\qquad B=\sum_{ij}w_iw_jG_{ij}^2,
\qquad D=2-\mathbb E|M|^4 .
$$

则

$$
\begin{aligned}
&0\le\mathcal E(M^2)\le 8D,\qquad
0\le\mathcal E(Q)\le 5B,\\
&2L\le\mathcal E(M^2,Q)\le5L.
\end{aligned}\tag{2}
$$

事实上，令 $H=\mathbb E[M^2\bar Q]$，$S=\mathbb E[M^3\bar M\bar Q]$。由[拆点恒等式](identity.md)，$0\le H\le L$。对 $S$ 的负 $M$ 腿作上节的单腿换源，得 $0\le S\le3H$。因 $\partial_u M^2=2M$，$\partial_u Q=2N$，有

$$
\mathcal E(M^2,Q)=H+4L-S\in[4L-2H,4L+H].
$$

又 $\|Q\|_2^2\le B$，$\|N\|_2^2\le B$，后者见[回归判据](regression.md#归一化)式 (1)，即得第二个上界。对于第一项，由[零点乘积](../lee/response.md)和整体旋转，

$$
\sum_{n\ge0}\frac{\mathbb E |M|^{2n}}{(n!)^2}x^n
=\prod_j (1+p_jx),\qquad \sum_jp_j=1,\quad
\sum_jp_j^2=D/2.
$$

比较三阶系数给 $\mathbb E|M|^6=6-9D+12\sum_j p_j^3$，故
$\mathcal E(M^2)=8D-12\sum_jp_j^3\le 8D$。反向也有 $\mathcal E(M^2)\ge2D$，因为 $p_j\le1$。

## 所需的带号范围

若对所考察的图、正测试有常数 $C$，使

$$
\mathcal E(M^2-s Q)\ge-C s^2 B\qquad(s\ge0),\tag{3}
$$

则 $L^2\le2(C+5)D B$。确实由 (2) 有 $4sL\le8D+(C+5)s^2B$，对 $s$ 优化即可。反过来，若 $L^2\le K D B$，则

$$
\mathcal E(M^2-sQ)\ge2D-10sL\ge-\tfrac{25}2 K s^2B .
$$

所以 (3) 是等价变分式，并非已经证明的估计。

若只求从 $D\to0$ 推出 $L/\sqrt B\to0$，假设可以减弱。例如对 $0<s\sqrt B\le1$ 有

$$
\mathcal E(M^2-sQ)\ge-C(s\sqrt B)^{1+\delta},\qquad 0<\delta\le1,\tag{4}
$$

则取 $s\sqrt B=D^{1/(1+\delta)}$ 给 $L/\sqrt B\lesssim_C D^{\delta/(1+\delta)}$。更一般地，右侧换成 $-\omega(s\sqrt B)$，只要 $\omega(r)/r\to0$ 对图和测试一致即可。若 $D\to0$、$L/\sqrt B$ 有统一正下界，则任取 $D\ll s\sqrt B\ll1$，必有 $\mathcal E(M^2-sQ)\le-cs\sqrt B$。

对于统一区域内的正测试，这一族的交叉项直接检测了硬约束。Gaussian 的方向回归会给 $H=2L$，而实际 $H\le L$。第三、六阶混合读数无需单独假定 Gaussian 逼近。

## 零误差不能要求

取 $n$ 个独立圆自旋，$f_i=1/\sqrt n$，$w_i=1$。此时 $G=I,L=1,B=n$，$H=1$，$S=3-2/n$。单项式正交给

$$
\mathbb E |M|^6=6-9/n+4/n^2,\quad
\mathcal E(M^2)=8/n-4/n^2,\quad
\mathcal E(Q)=4,\quad
\mathcal E(M^2,Q)=2+2/n .
$$

故 $\mathcal E(M^2-Q/2)=6/n-4/n^2-1$，对 $n\ge6$ 为负。这个例子也说明不能把正系数的 (1) 直接施于带负对角的方向。小扰动 $s=4/n$ 已有 $\mathcal E(M^2-sQ)=-8/n+44/n^2$，所以不能在 (3) 中把 $s^2 B$ 换成统一的 $o(s^2 B)$。
