# 易轴扰动下的四阶累积量传播

取有限零场铁磁 XY 图，$z_i=X_i+\mathrm iY_i$，$G_{ij}=\mathbb E z_i\bar z_j$。允许改用零场自由极限，在有限窗中作下列操作。令 $f,w\ge0$ 有有限支撑，
$$
 M=\sum_i f_i z_i,\qquad \mathbb E|M|^2=1,\qquad Q=\sum_i w_i z_i^2 .
$$
下标 $u$ 表示以 $\exp(u\operatorname{Re}Q)$ 倾斜的期望及累积量。写
$$
 F=\operatorname{Re}M,\qquad D(u)=-\kappa_{4,u}(F),\qquad
 B=\sum_{ij}w_iw_jG_{ij}^2,\quad v_i=(Gf)_i,\quad
 l_i=\left(\sum_j w_jG_{ij}^2\right)^{1/2}.
$$

**定理。** 假设 $B\le C_0$ 且每个 $i$ 满足
$$
 w_i(v_i+l_i)\le C_0 f_i .                                            \tag{1}
$$
存在只依赖 $C_0$ 的 $u_0,C>0$，使得
$$
 \boxed{\qquad e^{-Cu}D(0)\le D(u)\le e^{Cu}D(0),\qquad 0\le u\le u_0 .\qquad}      \tag{2}
$$
例如 $n$ 点窗口上若 $b=\|G\|_{\rm HS}$，$n^{-1}\sum_{ij}G_{ij}\ge c b$，且 $\max_i\sum_j G_{ij}^2\le C b^2/n$，取 $w_i=1/b$ 和归一化常数 $f$ 即满足假设。此处所有和及矩阵只在窗口内读取。$w$ 还可换成逐点不超过它的任意非负权。

下文将 (2) 用在单一磁窗的高斯极限，证明小的正负荷二倾斜后磁窗仍然高斯。结合[逐点交换](exchange.md)，后验的整个条件矩母函数可以写成两个标量函数乘一个归一化因子。尚未用这个性质排除临界高斯。

## 两源的实对称表示

固定 $u\ge0$ 和点 $i$。置
$$
 c_i=\mathbb E_u[F z_i],\qquad d_i=-\kappa_u(F,F,F,z_i),\quad
 q_i=\mathbb E_u z_i^2,\quad V=\mathbb E_u F^2 .
$$
反射给 $c_i=\mathbb E_u[F X_i]$，$d_i=-\kappa_u(F,F,F,X_i)$。我们证明
$$
 c_i,d_i,q_i\ge0,\qquad
 -\kappa_u(F,F,F,F,z_i,z_i)\le
 8\sqrt{q_i V}\, d_i .                                                 \tag{3}
$$
这里两个末腿是同号荷，估计中的小因子是 $\sqrt{q_i}$。

用[圆周匹配逼近](../sector/matching.md#匹配表示)中单体 $a_i,b_i$ 分别代表 $z_i,\bar z_i$。在原有算子外再加
$$
 \exp\left(\frac u2\sum_j w_j(\partial_{a_j}^2+\partial_{b_j}^2)\right).
$$
每组同号克隆之间相应加权为 $u w_j$ 的边，因两种求导次序相消因子二。因此仍是非负权的一般匹配多项式。其系数及任意固定阶导数仍在去掉截断后收敛到原积分，理由同上，在所有插入数的级数中用绝对值控制。所有单体的实部严格为正时配分函数非零，直接按图大小归纳删点比
$$
 Z_{H-j}/Z_H=\left(a_j+\sum_{k\sim j}J_{jk}Z_{H-\{j,k\}}/Z_{H-j}\right)^{-1}
$$
的实部严格为正即可，这里 $a_j$ 泛指任一克隆单体。

先取所有 $f_j>0$。在有限截断上写
$$
 P(t,s)=\mathbb E_u\exp(\mathrm i t F+\mathrm i s z_i)
$$
代表相应归一化多项式。单体代入 $\mathrm i t f_j/2$，在 $i$ 的正克隆另加 $\mathrm i s$。单体总数始终为偶数，所以 $P$ 的系数实。固定实 $s$ 时 $t$ 的零点全实，最高次齐次项由所有克隆都取单体给出，是非零常数乘上各单体线性式的乘积。将 $P$ 按总次数齐次化得到沿 $t$ 方向双曲的三元式，包括齐次坐标为零的情形。用 [Helton–Vinnikov 定理](https://arxiv.org/pdf/1411.1661#page=1) 在该方向作确定表示，
$$
 P(t,s)=\frac{\det(H+tI+sL)}{\det H},\qquad
 H=H^\mathsf T\ \text{可逆},\qquad L=L^\mathsf T\succeq0 .
$$
最后一个半正定性直接由 $\det(tI+sL)$ 的最高次乘积得到。这里 $H$ 自身可不定。令 $A=H^{-1}$，对数展开给
$$
 \operatorname{tr}(A^2)=V,\quad
 \operatorname{tr}(L A^2)=c_i,\quad
 6\operatorname{tr}(L A^4)=d_i,\quad
 \operatorname{tr}(L A L A)=q_i ,
$$
这些等号中的自旋量在有限截断按多项式偏导定义。因整体奇数阶矩为零，二阶矩即协方差。再对 $s$ 求两次对数导数，取 $t^4$ 系数，
$$
 \frac{\kappa_u(F,F,F,F,z_i,z_i)}{24}
 = 2\operatorname{tr}(L A^5 L A)
  +2\operatorname{tr}(L A^4 L A^2)
  +\operatorname{tr}(L A^3 L A^3) .
$$
后两项均非负。第一项中的迹满足
$$
 \begin{aligned}
 |\operatorname{tr}(L A^5 L A)|
 &\le \|L^{1/2} A L^{1/2}\|_{\rm op}\operatorname{tr}(L|A|^5)\\
 &\le \sqrt{q_i V}\operatorname{tr}(L A^4).
 \end{aligned}
$$
第一步在 $A$ 的本征基逐项使用算子范数，第二步对两个算子范数各用 Hilbert–Schmidt 范数。于是 (3) 成立。另有
$$
 0\le\operatorname{tr}(L A^3 L A^3)
 \le\operatorname{tr}(L A^4 L A^2)
 \le\operatorname{tr}(L A^4)\operatorname{tr}(L A^2)=c_i d_i/6.
$$
第一步上界在 $A$ 的本征基内对 $x^3 y^3\le(x^4 y^2+x^2 y^4)/2$ 求和，权为对应 $L$ 元素的平方。下一步利用两个半正定矩阵的乘积的迹至多为两迹的积。因此同时得到
$$
 \kappa_u(F,F,F,F,z_i,z_i)\le(8\sqrt{q_i V}+12 c_i)d_i .              \tag{3a}
$$
先去截断再用连续性允许 $f$ 有零坐标。

## 小倾斜下的局部二阶矩

有只依赖 $C_0$ 的 $u_0,C>0$ 使 $0\le u\le u_0$ 时
$$
 V\le C,\qquad c_i\le C(v_i+l_i),\qquad 0\le q_i\le C u\, l_i^2 .        \tag{4}
$$
事实上把未归一化的分子按 $u$ 展开。$F,z_i,\operatorname{Re}Q$ 都是 $z_j,\bar z_j$ 的非负系数多项式。由[复 Wick 比较](../loop/overlap.md#极点以内)，逐项至多为协方差 $G$ 的复圆高斯读数。自旋的归一化分母由 Jensen 至少为一。

用 $W=\operatorname{diag}w$，$K=G^{1/2}W G^{1/2}$，$g_i=G^{1/2}e_i$，$p=G^{1/2}f$。这里 $\|K\|_{\rm HS}^2=B$，$\|p\|=1$，$g_i^\mathsf T K g_i=l_i^2$。取 $u_0\sqrt{C_0}\le1/2$。高斯比较的分母 $\det(I-u^2 K^2)^{-1/2}$ 一致有界。倾斜后的实部和虚部协方差分别为
$$
 \tfrac12 G^{1/2}(I\mp uK)^{-1}G^{1/2}.
$$
故 $V$ 的界直接成立。$c_i$ 的高斯读数为
$\tfrac12 p^\mathsf T (I-uK)^{-1}g_i$，零阶为 $v_i/2$，其余用 $\|K^{1/2}g_i\|=l_i$ 得到 $O(u l_i)$。$q_i$ 的高斯读数为
$u g_i^\mathsf T K(I-u^2K^2)^{-1}g_i\le C u l_i^2$。乘回高斯分母即得 (4)。

## 传播

对 $u$ 求导，并将同址的平方插入拆成两个单次插入。反射给两个同号选择相等，于是
$$
 \begin{aligned}
 D'(u)&=-\sum_i w_i\kappa_u(F,F,F,F,z_i^2)\\
      &=\sum_i w_i\left[-\kappa_u(F,F,F,F,z_i,z_i)+8c_i d_i\right].
 \end{aligned}
$$
第二行也可将 $\mathbb E_{u,t} z_i^2=\kappa_{u,t}(z_i,z_i)+(\mathbb E_{u,t}z_i)^2$ 对额外场 $tF$ 求四次导数后置 $t=0$，奇矩为零。由 (3)、(3a)、(4) 和 (1)，
$$
 |D'(u)|\le 8\sum_i w_i(c_i+\sqrt{q_i V})d_i
 \le C\sum_i f_i d_i=C D(u).
$$
且 $D(u)=\sum_i f_i d_i\ge0$，故 (2) 成立。整个论证在有限图上，传至固定有限窗的自由边缘时 (3) 与 (4) 分别按有限支撑关联传递，最后才使用 (1)。

## 小的正负倾斜

考虑满足统一 (1) 和 $B\le C_0$ 的序列。设 $M$ 趋于标准复圆高斯。在 $(M,Q)$ 的任何联合极限中仍记同样符号，令 $M=X+\mathrm iY$，$A=\operatorname{Re}Q$。存在 $\delta>0$ 使得对实 $|u|<\delta$，
$$
 \boxed{\qquad (X,Y)\ \text{在}\ e^{uA}\ \text{倾斜下为独立的中心高斯对} .\qquad}     \tag{5}
$$
确实，[逐点交换的指数矩估计](exchange.md#一致可积与倾斜独立)允许固定各阶矩和小的复 $u$ 经过极限。对固定小的正 $u$，(2) 给出 $D(u)\to0$。实对称表示中
$$
 |\kappa_{2k,u}(F)|=(2k-1)!\operatorname{tr}(A_*^{2k})
 \le(2k-1)!(D(u)/6)^{k/2},\qquad k\ge2 ,
$$
其中 $A_*$ 是有限截断中上节记作 $A$ 的逆矩阵，等式在截断上使用，再取不等式极限。取子列极限后 $X$ 的所有高阶累积量为零。作为 $u$ 的解析函数，它们在负的小邻域也恒零。$Y$ 用转动 $\pi/2$ 即可，独立性由[交换比较](exchange.md)得到。这一最后步骤只要求沿一个磁窗的联合极限，不要求整个零场极限是高斯场。

记 $v(u)=\mathbb E_u X^2$，则 $v(0)=1/2$，$\mathbb E_u Y^2=v(-u)$。由两个高斯密度的比，取 $p(u)=1-(2v(u))^{-1}$，
$$
 \boxed{\quad
 \mathbb E[e^{uA}\mid M=x+\mathrm i y]
 =\frac{\mathbb E e^{uA}}{2\sqrt{v(u)v(-u)}}
    \exp\{p(u)x^2+p(-u)y^2\}.
 \quad}                                                               \tag{6}
$$
先在有理 $u$ 上同时取版本，再用条件指数矩延拓即可。因此给定磁窗时 $A$ 的每个偶阶累积量都仿射于 $x^2+y^2$，每个奇阶累积量都正比于 $x^2-y^2$。整体旋转同时给出 $Q$ 任意实方向上的对应公式。

这些必要条件仍与某些抽象联合律相容，例如[独立高斯余项](exchange.md#范围)所给的模型。还缺少从临界格点几何排除它们的步骤。


## 多个场强与有符号轮廓

(5) 对每个实轮廓 $\tilde w$ 满足 $|\tilde w_i|\le w_i$ 仍然成立，假设 (1) 和 $B\le C_0$ 只需对上包络 $w$ 检验。更精确地，取固定 $m$ 个 $0\le w^{(j)}\le w$，$\sum_j w^{(j)}\le w$，写 $Q_j=\sum_i w_i^{(j)} z_i^2$。在共同极限中，用
$$
 \exp\left(\sum_{j=1}^m u_j\operatorname{Re} Q_j\right)
$$
作倾斜。对每个 $\max_j|u_j|$ 充分小的实向量，仍得到独立中心高斯对。事实上，实正小开立方体内按 (2) 和交换比较已知结论。各阶联合矩在复邻域解析，因为幂级数按绝对值展开可用 $\operatorname{Re}Q$ 的偶矩级数支配，或对固定 $m$ 使用 (5) 对应的指数矩估计及 Hölder。对各混合累积量依次按变量作解析延拓即可。取 $m=2$ 分开正负部给出有符号轮廓结论。各处用同一角度同时旋转仍成立。

还有一个空间多窗版本。设有限个非负测试 $f^{(1)},\ldots,f^{(r)}$ 都逐项至多为固定常数乘 $f$，并与 $M,Q_1,\ldots,Q_m$ 同取联合极限。则倾斜后实部磁窗和虚部磁窗分别联合高斯，两组相互独立。证明先同时保留 $f$，对任意固定的严格正系数作线性组合。所得权与 $f$ 双边逐点可比，方差归一化后仍然如此，因为 $G$ 非负。其零倾斜亏损由[四点非负核](../embedding/gram.md#一条跨色开迹给出的-gram-表示)控制在 $D(0)$ 的固定倍数，所以 (2) 适用。只用一个正开立方体的系数即可令常数一致，对各阶累积量用多项式恒等给出各组内部的高斯性。

对组间独立性，可在 (3) 的[交换不等式](exchange.md#无序对上的正测度)中分别取实部和虚部任意非负线性组合的偶次幂。零倾斜时右端趋零，原因是把支配窗的两分量负协方差展开成两组指定次数的各单项式负协方差，每项均非负。支配窗趋于高斯故和趋于零。先对纯虚参数取极限，再用同一指数矩延拓即可。奇次幂由轴反射处理。再次按各次系数取多项式恒等，给出两个向量的独立性，包括退化协方差的情形。


## 非同址的同号插入

传播估计 (2) 还允许以非同址的二次式
$$
 Q_R=z^\mathsf T R z,\qquad R_{ij}=R_{ji}\ge0
$$
代替 $Q$。这里不要求 $R$ 半正定。令 $K=G^{1/2}R G^{1/2}$，$l_i=\||K|^{1/2}G^{1/2}e_i\|$。所需条件改成
$$
 \operatorname{tr}(K^2)\le C_0,\qquad
 \sum_j R_{ij}(v_i+v_j+l_i+l_j)\le C_0 f_i.                            \tag{7}
$$
确实，克隆图中添加同号边即可实现 $u\operatorname{Re}Q_R$。在 (3) 和 (3a) 中将 $z_i$ 换成 $z_i+z_j$，仍是非负单体方向，两个 $c,d$ 分别相加。高斯比较时把 $g_i$ 换成 $g_i+g_j$，分别用 $|K|$ 的平方根和算子范数控制，得
$$
 0\le\mathbb E_u(z_i+z_j)^2\le C u(l_i+l_j)^2,\qquad c_i\le C(v_i+l_i).
$$
因此在 (2) 的导数中，用 $2z_i z_j=(z_i+z_j)^2-z_i^2-z_j^2$ 极化，绝对值至多为
$$
 C\sum_{i,j}R_{ij}(v_i+v_j+l_i+l_j)(d_i+d_j)\le C' D(u).
$$
故 (2) 仍成立。符号延拓时仍可得到小的实 $u$ 下两轴磁窗各自的高斯性，一般非同址扰动没有证明两组独立性，因为这时不能直接使用逐点交换证明。

例如在 (2) 后所述的常数窗上，若 $\max_i\sum_j R_{ij}\le C/b$，仍有传播估计 (2)。此处对 (7) 中的 $l_i$ 采用如下替代界，一般不必用 $|K|$。上述两个高斯比较式中，只用
$$
 |g_i^\mathsf T K(I-u^2 K^2)^{-1}g_i|,\qquad \|K g_i\| .
$$
也可取半正定上包络 $H=G/b$，由 $-C H\preceq K\preceq C H$，得 $\|K g_i\|\le C\|H\|^{1/2}\|H^{1/2}g_i\|$ 及 $|g_i^\mathsf T K g_i|\le C g_i^\mathsf T H g_i$，相加方向同理。用
$K(I-u^2K^2)^{-1}=K+u^2K^3(I-u^2K^2)^{-1}$ 即可把 (7) 中的 $l_i$ 改取 $\|H^{1/2}g_i\|$，其平方至多 $C b/n$。此外 $\operatorname{tr} K^2\le C^2\operatorname{tr} H^2$，因为 $K=H^{1/2}J H^{1/2}$ 且 $\|J\|\le C$，再用 Hilbert–Schmidt 的 Cauchy 即可。


## 原有铁磁边上的独立性

仍取常数窗的行平方和假设及 $\max_i\sum_j R_{ij}\le C/b$。若对角以外的非零 $R_{ij}$ 只在原有铁磁边上，并在所取的小参数处满足
$$
 J_{ij}\ge2|u|R_{ij}\quad(i\ne j),
$$
那么在原磁窗趋于高斯的假设下，$u\operatorname{Re}Q_R$ 倾斜后的极限中，实部和虚部的磁窗仍然独立。这里可同时取有限多个逐项受常数窗固定倍数支配的非负磁窗。

先取两个这样的窗 $a,d$，记 $X_a=\sum a_i X_i$，$X_d,Y_d$ 类似，系数上界为 $C/\sqrt{nb}$。在上述倾斜外再加
$$
 s(X_d^2-Y_d^2).
$$
对应矩阵 $dd^\mathsf T$ 也有行和 $O(1/b)$。因此由非同址传播和多窗极化，$X_a,X_d$ 在小的 $u,s$ 下联合中心高斯。确切地说，在正参数域统一用 $R+dd^\mathsf T$ 的行和上界，先对支配常数窗与两窗的严格正组合用 (2)，再按测试系数取多项式恒等。负的小参数用解析延拓，因为 $Q_R$ 也有小指数矩。后一事实按 (5) 对应的 Wick 证明，将复高斯二次式用 $K$ 的实特征值对角化即可，不需要这些特征值同号。以下在一个共同联合极限中计算，若选择的磁窗有退化则照样适用。

再乘 $e^{-sX_d^2}$ 后，联合高斯仍然成立，此时相对于 $u$ 倾斜律的总附加因子只剩 $e^{-sY_d^2}$。若 $X_a$ 非退化，对一维高斯密度取比，得到
$$
 \mathbb E_u[e^{-sY_d^2}\mid X_a=x]=C(s)e^{c(s)x^2}
$$
在小参数内成立，右侧两个函数在零处解析，$c(0)=0$。故 $\mathbb E_u[Y_d^{2k}\mid X_a=x]$ 几乎处处是 $x^2$ 的非负多项式。另一方面，在 $s=0$，两种分量的边耦合分别为 $J_{ij}\pm2uR_{ij}$，均非负。对角项只是振幅单点权。由振幅 FKG 和条件符号单调性，对所有 $m,k\ge1$ 有
$$
 \operatorname{Cov}_u(X_a^{2m},Y_d^{2k})\le0 .
$$
这条比较先在有限图使用，再取极限。非恒定的非负多项式在 $x^2\to\infty$ 时趋于无穷，在以 $X_a^{2m}$ 加权的高斯律下均值也必趋于无穷，与比较矛盾。故每个条件矩都是常数。由反射对称、指数矩和正组合的多项式恒等，所有实部窗与所有虚部窗独立。$X_a$ 退化时相应混合矩自动因子化。

这一论证仅在 $s=0$ 时使用了边的铁磁性。辅助长边没有要求原图中已有对应耦合。


## 可直接检验的混合累积量

固定有限族同址或原边上的矩阵 $R_1,\ldots,R_k$，每个均逐项非负，满足上述行和界。假定所有实参数在零的一个固定开邻域时，两轴总边耦合非负。记 $A_j=\operatorname{Re}(z^\mathsf T R_j z)$，$L_1,\ldots,L_m$ 取自受支配的有限多个实部或虚部窗。上述论证还给出零场必要条件
$$
 \lim \kappa(L_1,\ldots,L_m,A_1,\ldots,A_k)=0,\qquad m\ge3 .
$$
事实上在小正实参数上，将矩阵的非负组合整体应用前一节。取共同联合极限，磁窗在每个小的正参数倾斜下联合高斯，因此对数矩母函数关于磁参数的三阶和更高阶偏导恒零。有限个 $A_j$ 的共同小指数矩允许在原点再按所有扰动参数取导。此论证适用于每个联合子列极限，因而不需预先选定二次式的极限律。这里所有 $A_j$ 取的是同一参考轴的实部，不能由此任意混用不同转角。
