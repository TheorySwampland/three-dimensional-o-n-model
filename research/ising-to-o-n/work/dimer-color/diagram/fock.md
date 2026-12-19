# 克隆匹配的正交多项式表示

本页从[二分图匹配](../../sector/matching.md)给出同窗单泡问题的对称 Fock 空间形式。直接结论是四阶亏损、局部重叠、平方泡图三个精确内积，以及一个冗余的局部降阶算子。最后的比较未证明。

## 非负 Gram 因子

用 $z_x=e^{\mathrm i\theta_x}$，$g_{xy}=\langle z_x\bar z_y\rangle$。在每点加常数 $\lambda z_x\bar z_x$ 不改变角分布。取 $\lambda\ge\max_x\sum_{y\sim x} J_{xy}/2$。在每点截断到 $L$ 个克隆，以 $i=(x,k)$ 为复合指标，$n$ 为克隆总数，$c_k=4/j_{0,k}^2$。有限二分图两侧同标，边权矩阵取
$$
 W_{xi,yj}=\delta_{xy}\delta_{ij}c_i^{-1}+\delta_{xy}\lambda+J_{xy}/2,
$$
其中这个式子内 $i,j$ 只是单点克隆编号，$J_{xx}=0$。新增第二项正对应自环。令 $p_{x,k}$ 为各克隆独有的实变量，$q_x$ 为每个物理点的变量，$r_e$ 为每条无向边的变量。取线性形式
$$
 \ell_{x,k}=c_k^{-1/2}p_{x,k}
 +\left(\lambda-\sum_{y\sim x}J_{xy}/2\right)^{1/2}q_x
 +\sum_{e\ni x}\sqrt{J_e/2}\ r_e .
$$
所有系数非负，线性形式的 Gram 矩阵为 $W$。用 $d_{x,k}=\sqrt{c_k}\,\partial_{p_{x,k}}$，使 $d_i\ell_j=\delta_{ij}$。

复多项式的 Fischer 内积以单项式为正交基，平方范数 $\|X^\alpha\|^2=\alpha!$。设
$$
 \Psi(X)=\prod_i\ell_i(X),\quad Z=\|\Psi\|^2,\quad
 d_f=\sum_i f_i d_i .
$$
线性形式乘法的伴随是相应方向导数，逐次使用乘积法则给
$$
 Z=\operatorname{per} W,\qquad
 G_{ij}=\frac{\langle d_i\Psi,d_j\Psi\rangle}{Z},\qquad
 F_{ab;cd}=\frac{\langle d_a d_b\Psi,d_c d_d\Psi\rangle}{Z}.
$$
这里 $G,F$ 是分别删去一对、两对带标号正负洞的匹配配分比。重复删除同侧同一克隆给零。对实权 $f$ 定义 $G_{fi},G_{ff},F_{ff;ff}$ 为相应多线性和。

## 两份副本的变换

在两套独立变量 $X,Y$ 上作酉变换
$$
 z=(X+\mathrm iY)/\sqrt2,\qquad z'=(X-\mathrm iY)/\sqrt2.
$$
这里小写 $z,z'$ 是形式变量而非物理自旋。Fischer 内积在酉变换下不变，可由乘积的永久积展开直接看出。令
$$
 P=\frac{\Psi(z)\Psi(z')}{Z}
 =\frac1{2^n Z}\prod_i\big(\ell_i(X)^2+\ell_i(Y)^2\big),\qquad \|P\|=1 .
$$
令 $U=d_{f,X}^2P$、$V=d_{f,Y}^2P$、$D_i=d_{i,X}^2P=d_{i,Y}^2P$。当 $f\ge0$ 时这些多项式逐系数非负。写 $D_h=\sum_i h_i D_i$，则
$$
\begin{aligned}
\langle U,V\rangle&=G_{ff}^2-\tfrac12 F_{ff;ff}=:J_f,\\
\|U\|^2=\|V\|^2&=G_{ff}^2+\tfrac12 F_{ff;ff},\\
\langle U,D_h\rangle=\langle V,D_h\rangle&=\sum_i h_i G_{fi}^2,\\
\|D_h\|^2&=\sum_{i,j} h_i h_j G_{ij}^2 .
\end{aligned}                                                       \tag{1}
$$

事实上换回 $z,z'$，定义
$$
 M=Z^{-1}(d_f\Psi)\otimes(d_f\Psi),\qquad
 N=(2Z)^{-1}\big[(d_f^2\Psi)\otimes\Psi+\Psi\otimes(d_f^2\Psi)\big].
$$
不同双次数的三项正交。链式法则给 $U=M+N,V=M-N$；$d_i^2\Psi=0$ 则给 $D_i=Z^{-1}(d_i\Psi)\otimes(d_i\Psi)$。代入即可。每个 $U,V$ 的坐标都由底图上有限权非负组合实现，这给出了 $J_f\ge0$ 的又一证明。

## 传回物理窗口

固定有限度界和最近邻耦合，取 $f_{x,k}=f_x\ge0$，只在第一克隆上放 $h_{x,1}=h_x\ge0$。当 $L\to\infty$ 时 $J_f$ 趋于
$$
 g_{ff}^2-\tfrac12\mathbb E|z_f|^4=-\tfrac43\kappa_4(\Re z_f).
$$
且若 $u_x=\sum_y f_y g_{yx}$，存在只依赖模型参数与 $\lambda$ 的 $\rho>0$ 使
$$
 \liminf_{L\to\infty}\langle U,D_h\rangle\ge\rho^2\sum_x h_x u_x^2,
 \qquad
 \limsup_{L\to\infty}\|D_h\|^2\le\sum_{x,y}h_x h_y g_{xy}^2 .
$$
第一式用[第一克隆占比](../../sector/matching.md)的下界。具体说，给定 $x$ 处每侧共 $m$ 次使用，标记落到第一克隆的份额至少为 $c_1/m$。在无限克隆的带源展开中每点新增自环数仍为独立均值 $\lambda$ 的 Poisson 变量，故该页 (9) 中估计 $\mathbb E m$ 的上界只需加 $\lambda$。第二式用所有克隆配分比非负，第一克隆只是其一项。此处不要求极限前的 $W$ 自环项在有限克隆下无影响。

因此只要在这些向量上能证明常数统一的
$$
 \langle U,D_h\rangle^2\le C\,\langle U,V\rangle\,\|D_h\|^2 ,    \tag{2}
$$
即可得到同窗单泡下界。一般非负向量没有这种性质，即使 $U,V$ 交换对称且 $D_h$ 在此交换下不变也如此。

## 局部算子的冗余和渐近正规性

定义 $L_X=\sum_i h_i d_{i,X}^2$、$L_Y=\sum_i h_i d_{i,Y}^2$。对 $P$ 的任意常系数导数 $R$，
$$
 (L_X-L_Y)R=0,\qquad
 \|(L_X^*-L_Y^*)R\|^2
 \le 20\left(\sum_i h_i^2 c_i^2\right)\|R\|^2 .                 \tag{3}
$$
这里 $c_i=c_k$ 对于 $i=(x,k)$，星号为 Fischer 伴随。第一式由 $D_i$ 的相等得出。第二式用两套变量间的交换及
$$
 [L_X,L_X^*]=\sum_i h_i^2 c_i^2(4p_{i,X}\partial_{p_{i,X}}+2).
$$
每个独有变量的次数至多二，$Y$ 同理。由此得到 (3)，也有 $[L_X,L_X^*]$ 在全部导数后代生成的子空间上范数至多 $10\sum h_i^2 c_i^2$，不要求该子空间在伴随下封闭。

例如在平移不变自由态的立方体 $Q_R$ 上，取 $h_x=1_{Q_R}(x)/\sqrt{\sum_{Q_R^2}g_{xy}^2}$。若 $\sum_{Q_R}g_{0x}^2\to\infty$，则 $\sum_x h_x^2\to0$，因每个半径 $R/2$ 的位移在双和中至少出现常数乘 $|Q_R|$ 次。这使 (3) 对任意有界范数的后代均给出消失误差。它没有证明不同后代间的 (2)，也没有在此假定所有临界尺度上泡图发散。

## 可加一个独立的窗口变量

对 $t>0$，每个 $\ell_i$ 可再加 $\sqrt t f_i p_0$，使边权矩阵变成 $W+tff^{\mathsf T}$。在无限克隆极限对应以 $\exp(t |z_f|^2)$ 对物理分布重新加权。两个副本的变换中 $d_{f,X}P=t^{-1/2}\partial_{p_{0,X}}P$，$Y$ 同理，且对其余常系数导数仍成立。新增窗口导数和其伴随都与 $L_X,L_Y$ 及它们的伴随交换。这里 (1)–(3) 仍适用重新加权后的内积读数。

若没有上述加权，方差归一的 $z_f$ 沿某列趋于标准圆对称复高斯且正测试满足 Wick 阶乘上界 $\mathbb E|z_f|^{2m}\le m!$，则对任意固定 $0<t<1$，加权后的所有固定矩仍趋于相应高斯加权值。按级数展开，额外固定 $2j$ 次幂只需上界 $\sum_{m\ge0}t^m(m+j)!/m!<\infty$。因此可在这一假设下同时检验不同 $t$ 的占据数恒等式。尚不能把 $t$ 与格距联合推到 $1$。
