# 高斯窗口下的占据数判别

沿用[正交多项式表示](fock.md)。对方差归一化的非负测试 $f$，若其矩趋于圆对称复高斯矩，则在每个固定总阶数，两组正交坐标的激发数可以由微观单项式以趋零的错误率读出。反过来，若每个微观变量只记录两组坐标的总次数，保留所有这些信息也无法判别两组激发数的分配。后者在原来的独立副本下给出占据数分布的卷积恒等式。下文给出有限截断的估计，并说明同点算子在这项判别中作用于哪些变量。

## 同一总阶数的 Gram 矩阵

从有限克隆截断出发，令 $\psi=\Psi/\sqrt Z$，记
$$
 \psi_j=\frac{d_f^j\psi}{\sqrt{j!}},\qquad
 b_j=\|\psi_j\|^2,\qquad
 R_{p,q}=\frac{d_{f,X}^p d_{f,Y}^qP}{\sqrt{p!q!}} .
$$
于是 $b_0=1$，$b_1=G_{ff}$。固定 $m\ge0$，置
$$
 E_j=\psi_j(z)\psi_{m-j}(z'),\qquad
 R_p=R_{p,m-p},\qquad
 \epsilon_m=\max_{0\le j\le m}|b_j b_{m-j}-1|.
$$
这里 $z=(X+\mathrm iY)/\sqrt2$，$z'=(X-\mathrm iY)/\sqrt2$。向量族 $(E_j)$ 与 $(R_p)$ 间的基变换是二维酉变换在 $m$ 次对称幂上的矩阵 $W$，仅作用于指标。具体地由
$$
 d_{f,X}=(d_{f,z}+d_{f,z'})/\sqrt2,\qquad
 d_{f,Y}=\mathrm i(d_{f,z}-d_{f,z'})/\sqrt2
$$
展开，按前面的阶乘归一化即得。$W$ 酉由二元 Fischer 内积的酉不变性得到。$E_j$ 因两份副本的次数不同而正交，故
$$
 \|\operatorname{Gram}(R_0,\ldots,R_m)-I\|_{\rm op}\le\epsilon_m.
 \tag{1}
$$
不同 $m$ 时的向量族因总次数不同而正交。

固定有限物理图，令每个 $f_{x,k}=f_x\ge0$。当克隆数趋于无穷时，$b_j\to \mathbb E|z_f|^{2j}/j!$，这里 $z_f$ 指物理自旋和。这由[匹配表示](../../sector/matching.md)的带源收敛直接得到。故标准圆对称复高斯的矩收敛蕴含每个固定 $m$ 下 $\epsilon_m\to0$，也可选取充分大的有限截断实现。若用依分布收敛，则方差归一化与[复 Wick 上界](../../loop/overlap.md)给 $\mathbb E|z_f|^{2j}\le j!$，足够推出矩收敛。

## 判别与删去颜色

在归一化单项式基上写 $r_p(\alpha)$ 为 $R_p$ 的坐标，$\alpha$ 同时记录所有 $X,Y$ 变量的占据数。由正系数性 $r_p(\alpha)\ge0$。给定 $\alpha$，选 $r_p(\alpha)$ 最大的指标 $p(\alpha)$，若相等则取最小的。逐坐标用较大值乘较小值控制较小值的平方，得到
$$
 \sum_p\sum_{\alpha:p(\alpha)\ne p}r_p(\alpha)^2
 \le \sum_{p<q}\langle R_p,R_q\rangle
 \le {m+1\choose2}\epsilon_m.
 \tag{2}
$$
例如 $m=2$ 的两个纯色向量 $R_{2,0},R_{0,2}$ 的内积恰为 $J_f/2$。

令 $\tau(\alpha)$ 逐变量记录 $X,Y$ 占据数之和。给 $\tau$ 的任一事件 $A$，取单项式投影 $\Pi_A$。此投影在 $z,z'$ 坐标下也恰为同一总占据事件的投影，因为逐变量的总次数在变换下保持。于是
$$
 \langle E_i,\Pi_A E_j\rangle=1_{i=j}\,a_j(A),\qquad
 a_j(A)=\|\Pi_A E_j\|^2 .
$$
另一方面，对于 $M_{pq}=\langle R_p,\Pi_A R_q\rangle$，由正系数性有 $0\le M_{pq}\le\epsilon_m$ 当 $p\ne q$。写 $D=\operatorname{diag}(M)$，则 $\|M-D\|_{\rm op}\le m\epsilon_m$。$M$ 与 $\operatorname{diag}(a_j(A))$ 由 $W$ 酉共轭，且 $W$ 对应 $p=m$ 的一行每个元素的模为 $2^{-m/2}\sqrt{\binom mj}$。故该行对应的单位向量在 $M$ 作用下偏离原方向的范数至多 $m\epsilon_m$，给出
$$
 \sum_j 2^{-m}{m\choose j}|a_j(A)-M_{mm}|^2\le m^2\epsilon_m^2.
 \tag{3}
$$
特别地，$a_j(A)$ 之间的差以及 $M_{pp}$ 之间的差至多 $2^{1+m/2}m\epsilon_m$，对所有事件 $A$ 一致。后者还用了 $M_{pp}$ 为各 $a_j(A)$ 的凸组合。

令 $\mu_j$ 表示 $\psi_j$ 在原来一套变量上的单项式坐标平方测度，总质量 $b_j$。则 $a_j(A)=(\mu_j*\mu_{m-j})(A)$，卷积为占据数组逐坐标相加。因此上式包含
$$
 \sup_A |(\mu_j*\mu_{m-j})(A)-(\mu_0*\mu_m)(A)|
 \le 2^{1+m/2}m\epsilon_m .
 \tag{4}
$$
这些估计对变动的变量个数一致。$(2)$ 的判别用到了颜色，$(3)$ 的不可判别允许观察所有无色占据数之间的高阶联合事件。它不说明单份 $\mu_j$ 之间不可判别，单份的总次数本来就决定 $j$。

## 增加窗口模

在每个 $\ell_i$ 上加 $\sqrt t f_i p_0$，$0<t<1$，再将两份变换后的新增变量记为 $p_{0,X},p_{0,Y}$。所得归一化状态按新增变量的归一化单项式展开，系数向量恰为
$$
 \frac{t^{(p+q)/2}}{T(t)}R_{p,q},\qquad
 T(t)=\sum_{j\ge0}t^j b_j.
$$
这是 Taylor 展开和两份副本分别归一化的直接结果。以坐标平方为概率，若 $\epsilon_m\to0$ 对所有固定 $m$ 成立，且 $b_j\le C$ 在所考察的截断上统一成立，则两新增变量的占据数趋于相互独立的几何律 $\mathbb P(p=j)=(1-t)t^j$。确实，固定 $(p,q)$ 时由 (1) 可取极限，总次数超过 $M$ 的尾质量至多 $C^2\sum_{m>M}(m+1)t^m$。对于物理测试可令有限截断的真空配分函数至少为无限截断的一半，即有 $C=2$，因为各阶矩分子都由非负级数单调逼近相应极限。

只观察原来的变量，若已知克隆总数 $n$，从原变量总次数可知 $m=2n-|\alpha|$。按此选择 (2) 的判别器，再先截断 $m$ 后去掉尾部，错误概率趋零。反之，若只观察原变量的 $\tau$，给定任一固定 $m$ 时，由 (3) 这些观测的条件分布对不同 $p$ 的总变差趋零。

## 私有变量的四维空间

对每个克隆的私有变量 $p_{i,X},p_{i,Y}$，状态 $P$ 和上述所有常系数导数的局部分量均位于以下四维空间，所列为标准正交基
$$
 |0\rangle=1,\qquad |X\rangle=p_{i,X},\qquad
 |Y\rangle=p_{i,Y},\qquad
 |2\rangle=(p_{i,X}^2+p_{i,Y}^2)/2.
$$
在这个基中各 $R_{p,q}$ 的坐标仍非负。可直接在此压缩基下作 (2) 的判别，且 (3) 仍成立，因为 $|2\rangle$ 的两种颜色携带相同的系数。更精确地，给出每处私有变量总次数后，各处双占据的颜色是独立公平比特，与其余坐标和待判别的指标无关。

令 $a_i=|0\rangle\langle2|$，$B_i=|X\rangle\langle Y|+|Y\rangle\langle X|$，$Q_i=|X\rangle\langle X|-|Y\rangle\langle Y|$。逐项求导得
$$
 c_i^{-1/2}d_{i,X}=|0\rangle\langle X|+|X\rangle\langle2|,
 \qquad c_i^{-1/2}d_{i,Y}=|0\rangle\langle Y|+|Y\rangle\langle2|.
$$
特别地 $d_{i,X}^2=d_{i,Y}^2=c_i a_i$，$d_{i,X}d_{i,Y}=0$。把 $p_{i,X}\partial_{p_{i,Y}}+p_{i,Y}\partial_{p_{i,X}}$ 与 $p_{i,X}\partial_{p_{i,X}}-p_{i,Y}\partial_{p_{i,Y}}$ 分别压缩到四维空间，恰得 $B_i,Q_i$。不压缩时，它们在 $|2\rangle$ 上分别多出 $2p_{i,X}p_{i,Y}$、$p_{i,X}^2-p_{i,Y}^2$。因此对任意系数 $r_i$，先加权求和后压缩产生的误差，在该张量积空间上的算子范数至多 $2(\sum_i |r_i|^2)^{1/2}$，因各处超出局部空间的分量相互正交。

固定私有变量中单占据的位置集 $S$，则
$$
 A=\sum_i r_i a_i,\quad B=\sum_i r_i B_i,\quad Q=\sum_i r_i Q_i
$$
都保持这一分块。$A$ 在 $S^c$ 的空与双占据位置上是加权删点，$B,Q$ 分别是 $S$ 上的加权翻色和有符号计数。于是 $A,A^*$ 都与 $B,Q$ 交换。高编号克隆取 $r_i=h_x/c_k$，$i=(x,k)$ 时，$AP$ 恰为[高编号克隆逼近](../clone.md)的 $D_{h,k}$。在该页 (4) 的假设下，此删点和可以逼近两个纯色低频项之和。上述占据数判别和卷积条件尚未证明这种逼近与高斯矩矛盾。
