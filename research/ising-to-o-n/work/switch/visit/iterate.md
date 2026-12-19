# 一次弱通道估计给出的定量间隙

沿用[振幅条件化与创新过程](../observation.md)。$A=\mathbb E[M^2\mid r]$，其中 $M$ 是非负权加权、方差归一为一的实磁化，$r_i=X_i^2-1/2$。令 $D=3-\mathbb E M^4$。对有限观测子集 $I$ 写

$$
c_i=\operatorname{Cov}(A,r_i)=\tfrac18\sum_{a,b} f_af_b C(a+b-2i),\qquad
Y=\sqrt T\,r_I+Z .
$$

假设在某个 $T>0$，从 $r_I$ 到 $Y$ 的最大相关平方不超过 $1/2$。取 $q=T\sum_{i\in I}c_i^2$。若 $q>0$ 则 $q\le 2$ 且有普适 $c>0$ 使

$$
\boxed{D\ge c\,\frac{q}{(1+\log(2/q))^3}.}\tag{1}
$$

例如[分块估计](channel.md)成立时，可取 $T=(2C_4\lambda^L)^{-1}$。因此此处充分的投影条件只是 $\sum_{i\in I}c_i^2\gtrsim\lambda^L$，无须事先挑选方向或另证指定方向的方差下界。

## 迭代后验核

取 $w_i=c_i/\|c\|_2$，$Q=w\cdot r$，$\chi=\operatorname{Var}Q$。$w\ge0$。观测本身的线性相关给 $T\chi/(1+T\chi)\le1/2$，从而 $T\chi\le1$。由 $\operatorname{Var} A\le2$ 得 $q\le2$。

在完整振幅律上定义

$$
P h(r)=\mathbb E\big[\mathbb E[h(r)\mid Y]\mid r\big].
$$

这是先观测再从后验抽样的可逆转移核。$P$ 在零均值空间上为正半定，算子范数至多 $1/2$，因为观测只使用 $r_I$，先对 $r_I$ 作条件平均不会增大方差。后验 FKG 说明 $P$ 保持坐标递增，且 $P$ 与同时反号交换。对任意递增的 $h,g$，

$$
\langle h,(I-P)g\rangle=\mathbb E\operatorname{Cov}(h,g\mid Y)\ge0.
$$

这里内积取完整振幅律。令 $h^*(r)=-h(-r)$，$A_j=P^j A$。将上式用于 $h,g$ 和 $Ph,g$，相加后用自伴性，得

$$
D/3=\operatorname{Cov}(A,A^*)\ge\operatorname{Cov}(A_j,A_j^*) .
$$

取 $a_j=\operatorname{Cov}(A_j,Q)$。这个数列递减，$a_0=\|c\|_2$，$|a_j|\le 2^{-j}\sqrt{2\chi}$。令 $N=\lceil\log_2(2\sqrt{2/q})\rceil$，则有 $0\le j<N$ 满足

$$
a_j-a_{j+1}\ge \frac{\|c\|_2}{2N}.
$$

对这个 $j$，在 $0\le s\le T$ 的观测布朗运动中，$\mathbb E\operatorname{Cov}(A_j,Q\mid L_s)$ 随时间不增。确实，两个后验均值鞅的创新系数分别是各自与 $r_i$ 的条件协方差，均非负，所以两鞅的乘积期望不减。终点的平均条件协方差为 $a_j-a_{j+1}$。由[创新表示](../observation.md)可将 $U=\mathbb E[A_j\mid L_T]$ 写成标准创新布朗路径 $B$ 的递增函数，$\operatorname{Var}U\le2$，并有

$$
\operatorname{Cov}(A_j,A_j^*)\ge\operatorname{Cov}(U(B),-U(-B)),\quad
\left|\mathbb E\big[U(B)\,w\cdot B_T/\sqrt T\big]\right|^2\ge\frac{q}{4N^2}.\tag{2}
$$

## 高斯一次投影只损失一个对数

给出这里用到的具体估计。设 $F$ 是标准高斯向量的坐标递增函数，方差至多二，$b^2$ 是它的一次 Hermite 投影平方范数。对 $b>0$，

$$
\operatorname{Cov}(F(B),-F(-B))\ge c\,\frac{b^2}{1+\log(4/b^2)}.\tag{3}
$$

令 $T_s$ 是相关参数为 $s$ 的高斯噪声算子，$F_0=T_{1/2}F$，$g_i=\partial_i F_0\ge0$。由高斯分部积分和 Hermite 展开，

$$
\alpha=\sum_i (\mathbb E g_i)^2=b^2/4,\qquad
\sum_i\|g_i\|_2^2\le \tfrac14\operatorname{Var}F\le\tfrac12,
$$

因为 $k4^{-k}\le1/4$。取独立高斯 $B'$，$B_s=sB+\sqrt{1-s^2}B'$。由高斯分部积分，$\Phi(s)=\operatorname{Cov}(F_0(B),-F_0(-B_s))$ 满足

$$
\Phi'(s)=\sum_i \mathbb E[g_i(B)g_i(-B_s)]
\ge 2\alpha-\sum_i\|T_{\sqrt s}g_i\|_2^2 .
$$

最后一步先把相关性两边各分一半，再对中心化部分用 Cauchy–Schwarz。用 [Nelson 高斯超压缩不等式](https://www.cs.cmu.edu/~odonnell/papers/Analysis-of-Boolean-Functions-by-Ryan-ODonnell.pdf#page=334) 和 $L^1,L^2$ 插值，$p=(1-s)/(1+s)$，有

$$
\sum_i\|T_{\sqrt s}g_i\|_2^2\le
\sum_i \|g_i\|_{1+s}^2\le
\sum_i (\mathbb E g_i)^{2p}\|g_i\|_2^{2(1-p)}
\le \alpha^p(1/2)^{1-p}.
$$

对 $0\le s\le[8(1+\log(1/\alpha))]^{-1}$，此上界至多 $e^{1/4}\alpha$。所以 $\Phi'(s)\ge\alpha/2$。从零积分，并用原来 $F$ 与 $-F(-\cdot)$ 的相关插值递增，得到 (3)，因为 $\Phi(s)$ 对应原函数在参数 $s/4$ 的相关。对有界递增的布朗路径函数用[分段线性网格](../observation.md)即可，此时只需保留网格的标准化终点这一个线性方向。于是 (2) 和 (3) 给出 (1)。

本证明的分块输入只在一个信噪比处使用。迭代均作用于同一个先验上的后验转移核，没有把已经倾斜的后验误当作新的对称先验。
