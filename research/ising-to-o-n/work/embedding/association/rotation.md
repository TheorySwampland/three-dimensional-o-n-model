# 全局旋转与带噪观测

沿用[幅度逐点揭示](reveal.md)中的有限图、$F,v,D,\sigma$。本页把稀疏重构问题改写为一个可直接在零场量分布上检验的二阶矩条件。所有有限图不等式均不需临界假设。

## 旋转恒等式

为使符号简洁，本页将 $r_i-1/2$ 放大两倍，定义

$$
q_i=\cos(2\theta_i),\qquad s_i=\sin(2\theta_i),\qquad
H=\sum_i w_i q_i,\qquad K=\sum_i w_i s_i,
$$

其中 $w_i\ge0$ 不全为零。以下把 $F$ 看作 $q$ 的函数，补反射就是 $q\mapsto-q$。定义

$$
B=\mathbb E H^2,\quad L=\operatorname{Cov}(F,H),\quad
b_i(q)=\mathbb E[s_i K\mid q]
=4\sum_j w_j T_{ij}(r)T_{ij}(1-r),
$$

其中 $T_{ij}(r)=\mathbb E[X_iX_j\mid r]$，如[条件符号](../gram.md)。因此 $b_i\ge0$，$b_i(-q)=b_i(q)$，$\mathbb E b_i=\mathbb E[q_iH]$。全局角微分 $\mathcal R=\frac12\sum_i\partial_{\theta_i}$ 满足 $\mathcal R K=H,\ \mathcal R q_i=-s_i$，而 Gibbs 律在该转动下不变。对 $K g(q)$ 微分并取平均即得

$$
\boxed{\quad\mathbb E[H g(q)]=\sum_i \mathbb E[b_i(q)\partial_i g(q)].\quad} \tag{1}
$$

式 (1) 适用于闭立方体上的 $C^1$ 函数。条件化把全局角速度换成可观测幅度的非负 Stein 核。下文只用式 (1) 本身。

## 带噪观测的重构上界

取独立标准实高斯 $Z_i$，与自旋独立。任取 $t_i\ge0$，观察 $Y_i=\sqrt{t_i}q_i+Z_i$。设 $\widehat A=\mathbb E[A\mid Y]$。对任意光滑有界 $g(Y)$ 且导数有界，先用 (1)，再对高斯变量分部积分得

$$
\mathbb E[H g(Y)]=\sum_i\sqrt{t_i}\,\mathbb E[b_i(q)Z_i g(Y)].
$$

故 $N=H-\sum_i\sqrt{t_i} b_i(q) Z_i$ 与一切平方可积的 $Y$ 函数正交。又 $\mathbb E NH=B$，$\mathbb E N^2=B+S$，其中 $S=\sum_i t_i\mathbb E b_i^2$。Cauchy–Schwarz 得到

$$
\mathbb E(H-\widehat H)^2\ge\frac{B^2}{B+S},
\qquad
\operatorname{Var}\widehat H\le\frac{BS}{B+S}. \tag{2}
$$

这个上界只涉及零场，不预设加任意符号场后的关联支配。

## 反相关下界

所有坐标的后验密度都只把原幅度密度乘上单点因子，因此后验仍满足 FKG 晶格条件。后验均值 $A(Y)=\widehat F$ 单调，因为 $\partial_{Y_i} A=\sqrt{t_i}\operatorname{Cov}(F,q_i\mid Y)\ge0$。由补反射，$\mathbb E[-F(-q)\mid Y]=-A(-Y)$。取条件协方差后有

$$
D/3\ge \operatorname{Cov}(A(Y),-A(-Y)).
$$

条件在 $q$ 上时，两函数都是独立高斯变量的递增函数。令 $Z'$ 为独立高斯，$Z^p=pZ+\sqrt{1-p^2}Z'$。对第二函数的噪声换成 $Z^p$ 得 $k(p)=\operatorname{Cov}(A(\sqrt t q+Z),-A(-\sqrt t q-Z^p))$，其中乘法逐坐标进行。对 $p\in(0,1)$ 求导，高斯分部积分给出

$$
k'(p)=\sum_i\mathbb E\left[
(\partial_i A)(\sqrt t q+Z)
(\partial_i A)(-\sqrt t q-Z^p)\right]\ge0.
$$

在 $p=0$ 时，给定 $q$ 的两个均值仍随 $q$ 增加，故 $k(0)\ge0$。不过若直接使用 $k'(0)$，两个梯度仍共享同一个 $q$，不能拆成两个均值之积。

为消去共享输入，按[单调分位构造](reveal.md)写 $q=Q(U)$，其中 $U$ 是独立均匀变量，$Q(1-U)=-Q(U)$。同时把第二函数用到的 $U_i$ 以概率 $p$ 保留、否则独立重抽。得到新的协方差 $\widetilde k(p)$。在给定两组 $U$ 时，噪声相关性的单调性仍由上式成立。在固定高斯噪声对时，均匀变量重采样参数的单调性由逐个增加保留坐标得到。因此 $0=\widetilde k(0)\le\widetilde k(p)\le D/3$。对均匀变量作子集正交分解，对高斯变量作 Hermite 正交分解，次数按保留变量数与 Hermite 总次数相加。对应乘子恰为 $p$ 的该次幂，后一事实可由 $\exp(sZ-s^2/2)$ 的生成函数直接核对。所得幂级数系数的绝对值之和至多 $\operatorname{Var}A\le\sigma^2$。一阶中，均匀变量的项非负，高斯变量的项为

$$
J=\sum_i t_i\left(\mathbb E\operatorname{Cov}(F,q_i\mid Y)\right)^2,
$$

因为高斯一阶系数等于导数的均值，镜映下两者相同。故 (1)、(2) 式的[逐点揭示下界](reveal.md)同样适用于这里的 $J$，特别是 $4\sigma^2 D\ge3J^2$。

令 $t_i>0$ 当 $w_i>0$。利用全协方差公式、Cauchy–Schwarz 与 (2)，

$$
\sqrt{J\sum_{w_i>0} w_i^2/t_i}\ \ge
\mathbb E\operatorname{Cov}(F,H\mid Y)
\ \ge\ L-\sigma\sqrt{BS/(B+S)}. \tag{3}
$$

优化权重。设 $P=\sum_i w_i\sqrt{\mathbb E b_i^2}$，则 $P\ge\sum_i w_i\mathbb E b_i=B$。当 $L>0$，有 $\sigma>0$ 且 $L^2\le\sigma^2B$。取

$$
t_i=\frac{L^2 w_i}{4\sigma^2 P\sqrt{\mathbb E b_i^2}}
$$

在 $w_i=0$ 时取 $t_i=0$，而 $w_i>0$ 时 $\mathbb E b_i\ge w_i/2>0$。此时 $S=L^2/(4\sigma^2)$，$\sum w_i^2/t_i=4\sigma^2P^2/L^2$。所以

$$
J\ge\frac{L^4}{16\sigma^2P^2},\qquad
\boxed{\quad D\ge\frac{3L^8}{1024\sigma^6 P^4}.\quad} \tag{4}
$$

## 剩余问题

若在一列尺度上 $L\ge c v\sqrt B$ 且 $P\le C B$，用 $\sigma^2\le2v^2$ 即得 $D\ge3c^8 v^2/(8192 C^4)$。这里

$$
L=\tfrac14\sum_i w_i\langle (\sum_j f_j z_j)^2\bar z_i^2\rangle,
\qquad
B=\tfrac12\sum_{ij}w_iw_j\langle z_i^2\bar z_j^2\rangle .
$$

$L$ 的尺度级下界仍缺。$P\le C B$ 表示条件横向易感性 $b_i$ 的均方根在加权和上不比其均值大太多。无需一致逐点估计，也可在式 (3) 更换权重。仅从 $b_i^2\le\mathbb E[s_i^2 K^2\mid q]$ 得 $P\le (\sum_i w_i)\sqrt B$，对长程临界尺度通常不够。若只有一个非零 $w_i$，则 $b_i=w_i(1-q_i^2)$，$P/B=\sqrt{3/2}$，此处没有上述损失。式 (2) 及 (4) 不依赖临界点、空间维数或热力学极限。

## 再加噪声后的改进

取固定 $d_i\ge0$，$w_i>0$ 时 $d_i>0$。对标量 $t>0$，令 $Y_t=\sqrt{td}\,q+Z$，按坐标相乘，并记

$$
b_i^t=\mathbb E[b_i\mid Y_t],\qquad
A(t)=\sum_i d_i\,\mathbb E (b_i^t)^2,\qquad
V(t)=\operatorname{Var}\mathbb E[H\mid Y_t].
$$

在 $0<u<t$ 时另取独立标准高斯列 $Z'$，以 $Y_u=\sqrt{u/t}\,Y_t+\sqrt{1-u/t}\,Z'$ 实现更弱的观测。对 $g(Y_u)$，先用式 (1)，再将 $b_i$ 换成 $b_i^t$，最后只对 $Z'$ 分部积分。所得正交变量和重构界为

$$
\begin{aligned}
N_{u,t}&=H-\sqrt{\frac{u}{1-u/t}}\sum_i\sqrt{d_i}\,b_i^t Z_i',
&\quad \mathbb E[N_{u,t}\mid Y_u]&=0,\\
V(u)&\le \frac{B S_{u,t}}{B+S_{u,t}},
&S_{u,t}&=\frac{u}{1-u/t}\,A(t).
\end{aligned}\tag{5}
$$

因为 $Z'$ 与 $Y_t,q$ 独立，二阶矩计算和式 (2) 完全相同。$A(t)$ 单调不减，介于 $\sum_i d_i(\mathbb E b_i)^2$ 与 $\sum_i d_i\mathbb E b_i^2$ 之间。这容许原始 Stein 核本身有高频的大涨落，只对其观测后的条件均值提要求。

具体而言，记 $W_d=\sum_{w_i>0}w_i^2/d_i$。若 $L>0$，取

$$
u=\frac{tL^2}{L^2+4t\sigma^2 A(t)}.
$$

则 $S_{u,t}=L^2/(4\sigma^2)$，由式 (3) 的同一推导和式 (5) 有

$$
J(u)\ge\frac{uL^2}{4W_d},\qquad
D\ge\frac{3u^2L^4}{64\sigma^2 W_d^2}.
\tag{6}
$$

例如一列尺度上若 $L\ge c v\sqrt B$、$t\ge\epsilon W_d/B$ 且 $t A(t)\le C B$，则 $u\ge t c^2/(c^2+8C)$，从而 $D/v^2$ 有正的统一下界。相反，若 $D/v^2\to0$ 而 $L/(v\sqrt B)$ 有正下界，则对任意上述权重及固定 $\epsilon>0$，在 $t=\epsilon W_d/B$ 必有 $t A(t)/B\to\infty$。也就是说，观测后横向条件响应向量的二次矩必须在这一噪声强度下已经很大。

## 可直接比较的导数

记 $C_{ij}^t=\operatorname{Cov}(q_i,q_j\mid Y_t)$，$c_i^t=\operatorname{Cov}(H,q_i\mid Y_t)$。在有限图上有

$$
\begin{aligned}
V(t)&=t\sum_i d_i\mathbb E[b_i^t c_i^t],\\
V'(t)&=\sum_i d_i\mathbb E[(c_i^t)^2],\\
A'(t)&=\sum_{ij}d_i d_j\mathbb E[\operatorname{Cov}(s_iK,q_j\mid Y_t)^2].
\end{aligned}\tag{7}
$$

第一式在式 (1) 中使用后验均值，条件于 $Y_t$ 后将 $b_i$ 替换成 $b_i^t$。余两式用如下共同证明。对任一有界自旋量 $U$，取与 $Y_t$ 独立噪声构成的第二观测 $Y'_h=\sqrt{hd}\,q+Z'$。两次观测的充分统计量与 $Y_{t+h}$ 同分布，剩余正交组合只有独立噪声。条件于 $Y_t$，新后验均值在 $\sqrt h=0$ 的一阶项为

$$
\sqrt h\sum_j\sqrt{d_j}\,Z'_j\operatorname{Cov}(U,q_j\mid Y_t).
$$

这是将似然 $\exp(\sum_j(\sqrt{h d_j}Y'_{h,j}q_j-hd_j q_j^2/2))$ 的分子、分母分别展开所得。有限图和有界自旋使二阶余项在 $L^2$ 中为 $O(h)$，因绝对值可用固定多项式乘高斯变量绝对值的指数控制。新旧后验均值之差与旧均值正交，故平方再取平均得到右导数。右侧随 $t$ 连续，故为通常导数。依次取 $U=H,b_i$，利用 $q_j$ 可在给定 $q$ 时提出条件期望，便得式 (7)。这一推导也表明 $A'(0)=0$，因为 $b_i$ 在补反射下为偶。

由式 (7) 得 $V(t)^2\le t^2 A(t)V'(t)$。在 $V(u)>0$ 时，积分 $1/V$ 的导数并利用 $V(t)\le B$，恰好恢复式 (5)。此微分比较方向很重要，不能单独用它推出 $A(t)$ 在所需噪声强度下的上界。该上界仍未证明。

## 把旋转换到磁化场一侧

还有一种可替换式 (5) 的条件。记 $M_Y=\sum_j f_jY_j$，此处 $Y_j$ 指原自旋的第二分量，与带下标 $t$ 的高斯观测区分。令

$$
H_F=F(q)-F(-q),\quad
\ell_i=\operatorname{Cov}(F,q_i),\quad
\beta_i=\mathbb E[2s_i M M_Y\mid q].
$$

由 $\mathcal R(2M M_Y)=M^2-M_Y^2$ 和同一分部积分，

$$
\mathbb E[H_F g(q)]=\sum_i\mathbb E[\beta_i\partial_i g(q)],
\qquad
\beta_i=4\left(\sum_j f_j T_{ij}(r)\right)
\left(\sum_j f_j T_{ij}(1-r)\right)\ge0,\quad
\mathbb E\beta_i=2\ell_i.
$$

因此对任意 $t>0$ 有双向恒等式

$$
L-\mathbb E\operatorname{Cov}(F,H\mid Y_t)
=\frac t2\sum_i d_i\mathbb E[\mathbb E(\beta_i\mid Y_t)c_i^t]
=t\sum_i d_i\mathbb E[b_i^t\operatorname{Cov}(F,q_i\mid Y_t)].
\tag{8}
$$

第一式用 $\widehat H$ 在补反射下为奇，故 $\mathbb E[F\widehat H]=\mathbb E[H_F\widehat H]/2$。第二式把旋转作用于 $H$ 一侧。

设 $w$ 只支撑于 $\ell_i>0$ 的点上且非零，选 $d_i=w_i/\ell_i$，支撑外取零。定义

$$
A_F(t)=\sum_i d_i\mathbb E[\mathbb E(\beta_i\mid Y_t)^2].
$$

则 $A_F(0)=4L$，$W_d=L$，$A_F$ 单调不减。对任意 $t>0$，若 $t A_F(t)\le L^2/(2B)$，由 $\int_{t/2}^t V'(u)\,du\le B$ 可选 $u\in[t/2,t]$ 使 $V'(u)\le2B/t$。式 (8) 给出

$$
L-\mathbb E\operatorname{Cov}(F,H\mid Y_u)
\le\tfrac u2\sqrt{A_F(u)V'(u)}
\le\sqrt{t A_F(t) B/2}\le L/2.
$$

于是在该 $u$ 处 $J(u)\ge uL/4\ge tL/8$，从而

$$
D\ge\frac{3t^2L^2}{256\sigma^2}.
$$

特别地，当 $L\ge c v\sqrt B$，只需对某个固定 $\epsilon>0$ 有 $A_F(\epsilon L/B)\le C L$，即可在 $t=\min\{\epsilon,1/(2C)\}\,L/B$ 取到归一化下界。此处只控制单个混合磁响应 $\beta_i$ 的平滑二阶矩增长。它与式 (6) 中对横向二次谐波易感性的控制可择其一，两种条件均尚未在三维临界模型中验证。
