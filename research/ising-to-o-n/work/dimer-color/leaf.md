# 附加匹配点与角变量的精确读出

在[克隆匹配](../sector/matching.md)中可增加任意多个附加点对，保持原自旋的所有关联。每对附加点带一个独有的二态坐标。下文给出它们的约化密度矩阵，以及两个副本上的四个局部观测。它们使[高编号克隆逼近](clone.md)在附加点对上成为精确的范数公式，并免去邻接矩阵的移位。

## 构造

设 $z_x=e^{i\theta_x}$ 服从有限图零场铁磁 XY 律，$G_{xy}=\mathbb E z_x\bar z_y$。在原有 $L$ 个克隆之外，允许在各点 $x$ 放任意有限多个附加对，标号 $a$ 所在点为 $x(a)$。每个附加对与同点全部原克隆之间取边权 $1$，两个方向都加。附加对自身的默认边权是 $1+\epsilon$，$\epsilon>0$。不同附加对之间无边。原克隆之间的矩阵取
$$
 W_{xk,yl}=c_k^{-1}\delta_{xy}\delta_{kl}
 +J_{xy}/2+\delta_{xy}(\lambda+m_x/\epsilon),
 \qquad c_k=4/j_{0,k}^2 ,
$$
这里 $J_{xx}=0$，$m_x$ 是附加对数目，$\lambda\ge\max_x\sum_y J_{xy}/2$。按[正交多项式表示](diagram/fock.md)取原克隆的非负线性形式，再在位于 $x$ 的每个原克隆形式中加入 $\sum_{a:x(a)=x}q_a/\sqrt\epsilon$，附加对的线性形式则取
$$
 \ell_a=p_a+\sqrt\epsilon\,q_a.
$$
这里 $p_a,q_a$ 是各自独有的新变量，$q_a$ 只与同点原克隆共享。所有线性形式的 Gram 矩阵恰是所述边权。令 $\Psi$ 为全部线性形式的乘积，$Z=\|\Psi\|^2$，采用 Fischer 内积。每个 $p_a$ 在 $\Psi$ 中的次数至多一。

记 $d_x$ 为同点原克隆独有方向的归一化导数之和，满足 $d_x\ell_{y,k}=\delta_{xy}$，$d_x\ell_a=0$，$[d_x,d_y^*]=\delta_{xy}\sum_{k\le L}c_k$。下文匹配读数与向量内积总先在固定物理图、固定 $\epsilon$ 和固定附加对下取 $L\to\infty$，除非注明有限截断。有限项读数可用同一有限截断同时任意逼近。

## 约化密度

对多项式 $F$，写 $F(d)\Psi=\sum_{S}p^S\Psi_{F,S}$，其中 $p^S=\prod_{a\in S}p_a$，余多项式不含这些独有变量。允许 $F$ 使用任意多个原克隆的物理导数 $d_x$，不作用于附加对。设内积对首个参数线性。对两个多项式 $F,H$，有
$$
\boxed{\displaystyle
\frac{\langle\Psi_{F,S},\Psi_{H,T}\rangle}{Z}
=\mathbb E\left[
 F(z)\overline{H(z)}
 \prod_a R_{1_{a\in S},1_{a\in T}}(z_{x(a)})
 \right],\qquad
R(z)=\frac{1}{2+\epsilon}
\begin{pmatrix}1+\epsilon&\bar z\\z&1\end{pmatrix}.}
\tag{1}
$$
若交换约化密度矩阵的行列约定，等价地使用 $R^\top$。下文均以 (1) 的次序为准。

**证明。** 只需对单项式。将第一份线性形式视为正点，第二份视为负点。同侧微分即移除相应原克隆，对应正点 $z$ 或负点 $\bar z$。未移除的原克隆按 Bessel 展开积分，在原图指数之外加的对角项只给常数，因为 $z_x\bar z_x=1$。下面逐对计算附加点给出的原图插入。

* $a\in S\cap T$ 时两侧都取出 $p_a$，贡献 $1$。
* $a\in S\setminus T$ 时负侧剩下 $\sqrt\epsilon\,q_a$，必须与同点一条正侧原克隆配对。边权 $1$，故贡献 $z_{x(a)}$。反向情形贡献 $\bar z_{x(a)}$。
* $a\notin S\cup T$ 时两侧均留下 $\sqrt\epsilon\,q_a$。二者可以互配给 $\epsilon$，或各配原克隆给 $z_{x(a)}\bar z_{x(a)}=1$。

多对同点插入自动使用不同的原克隆，按 Bessel 级数即为有标签的高阶导数。对 (1) 的对角求和，每个附加对给 $2+\epsilon$，正好消去归一化因子。逐个有限阶读数的极限沿用匹配展开的绝对收敛。证毕。

特别地，独有变量的占据 $N_a=p_a\partial_{p_a}$ 在 $\Psi$ 及每个非零 $F(d)\Psi$ 的坐标平方律下，都是独立的 Bernoulli 变量，参数 $1/(2+\epsilon)$。在 (1) 上令 $\epsilon\downarrow0$，条件于自旋，每个附加对成为纯态，按上述行列次序其两项振幅是 $(1,z)/\sqrt 2$。这只是有限个矩阵元的极限。无需定义含无穷大边权的匹配图。

## 一个附加对的读数

以下固定 $\epsilon=1$，每点指定一个附加对，记 $b_x=3\partial_{p_{a(x)}}$。用 $\langle O\rangle_\Psi=\langle O\Psi,\Psi\rangle/Z$。由 (1) 或直接删洞，
$$
\begin{gathered}
\langle d_y^*d_x\rangle_\Psi=G_{xy},\qquad
\langle d_y^*b_x\rangle_\Psi=G_{xy},\qquad
\langle b_y^*b_x\rangle_\Psi=G_{xy}+2\delta_{xy},\\
 [b_x,b_y^*]=9\delta_{xy},\qquad [b_x,d_y^*]=0,\qquad
 b_x^*b_x=9N_{a(x)} .
\end{gathered}                                                        \tag{2}
$$
例如删去正侧附加点时余下负侧附加点要接同点正侧原克隆，给出 $z_x$。两侧删去同一附加点时，配分比为 $1/3$。原来两份副本取 $\Phi=\Psi\otimes\Psi/Z$，在算子上标 $1,2$ 表示所用副本。对实权 $h_x$ 记
$$
M_h=\sum_x h_x d_x^1d_x^2,\qquad
D_h=\sum_x h_x b_x^1b_x^2,\qquad
A_h=\sum_x h_x(d_x^1)^*d_x^2,\qquad
R_h=\sum_x h_x(b_x^1)^*b_x^2.
$$
写 $B_h=\sum_{x,y} h_xh_y G_{xy}^2$，$e_h=\sum_x h_x^2$。由独立两份及 (2)，
$$
\begin{array}{c|ccc}
(S,T)&\|S\Phi\|^2&\langle S\Phi,T\Phi\rangle&\|T\Phi\|^2\\\hline
(M_h,D_h)&B_h&B_h&B_h+8e_h\\
(A_h,R_h)&B_h+e_h&B_h&B_h+35e_h
\end{array}
$$
例如最后一列下行来自 $(G+11I)_{xy}(G+2I)_{xy}$，在对角是 $36$。因而
$$
\|(M_h-D_h)\Phi\|^2=8e_h,\qquad
\|(A_h-R_h)\Phi\|^2=36e_h.
\tag{3}
$$
另有
$$
\left\|\sum_x h_x\big((b_x^1)^*b_x^1-(b_x^2)^*b_x^2\big)\Phi\right\|^2
=36 e_h,                                                           \tag{4}
$$
是两份独立的 $9N$ 的方差和。式 (4) 在两份分别取非零物理导数后代并归一化时仍成立。

## 两组实坐标

对两份副本作酉变换 $z=(X+iY)/\sqrt 2,z'=(X-iY)/\sqrt 2$。这里 $X,Y,z,z'$ 暂时表示多项式变量。用 $P$ 表示变换后的 $\Phi$，用 $b_{xX},b_{xY}$ 表示新变量的独有方向导数。链式法则给
$b_{xX}=(b_x^1+b_x^2)/\sqrt2$ 和 $b_{xY}=i(b_x^1-b_x^2)/\sqrt2$。因同一独有方向在每份中的二次导数为零，
$$
D_h P=\sum_x h_x b_{xX}^2P=\sum_x h_x b_{xY}^2P,\qquad
b_{xX}b_{xY}P=0.
\tag{5}
$$
这里和下文继续用同一符号表示已作酉变换的算子。令
$$
Q_h=\tfrac12\sum_x h_x(b_{xX}^*b_{xX}-b_{xY}^*b_{xY}),\qquad
L_h^+=\sum_x h_x b_{xX}^* b_{xY},\qquad L_h^-=(L_h^+)^* .
$$
$Q_h$ 在单项式基是对角阵。$h_x\ge0$ 时两个 $L_h^\pm$ 都逐项非负。用 $\Re A=(A+A^*)/2,\ \Im A=(A-A^*)/(2i)$，则
$$
Q_h=\Re R_h,\qquad
L_h^\pm=\Im R_h\ \pm\ \tfrac i2\sum_x h_x
\big((b_x^1)^*b_x^1-(b_x^2)^*b_x^2\big).
$$
后两种读数分别改变原副本的次数差或保持它，所以相应向量正交。结合 (3)–(4) 有
$$
\boxed{\displaystyle
\|(Q_h-\Re A_h)P\|^2=18e_h,\qquad
\|(L_h^\pm-\Im A_h)P\|^2=27e_h.}
\tag{6}
$$

若取 $h=1_Q/\|G_{QQ}\|_{\rm HS}$，则 $B_h=1$。只要 $|Q|=o(\|G_{QQ}\|_{\rm HS}^2)$，式 (3) 和 (6) 的三个误差都趋零。在[高编号克隆页](clone.md)的核紧性条件下，$M_h P$ 可再换成分块的两个同侧平方之和除以二。对于 $A_h$，相同的分块矩阵替换也成立。事实上对任意实对称 $H$，$\sum_{xy} H_{xy}(d_x^1)^* d_y^2$ 的像平方范数为
$\operatorname{tr}(HGHG)+\operatorname{tr}(H^2 G)$。从 $I_Q$ 中减去分块平均投影，再除以 $\|G_{QQ}\|_{\rm HS}$ 后，第一项由核紧性控制，第二项至多 $e_h$。

## 逐点条件的意义

若在每个物理点放 $m$ 个附加对，先令 $\epsilon\downarrow0$，则经酉变换后，条件于两份自旋每一对的振幅是
$$
\frac12\left(1,\ \frac{z+z'}{\sqrt2},
  \ \frac{i(z-z')}{\sqrt2},\ z z'\right).
$$
四个坐标分别是常数、$p_X$、$p_Y$ 和单位向量 $(p_X^2+p_Y^2)/2$。因而 $p_X$ 与 $p_Y$ 单次出现的频率之差在 $m\to\infty$ 时收敛于 $\Re(z\bar z')/2$。同一微观取样可恢复逐点的实重叠。

也可直接从两角推导相应的条件正性。固定 $u_x=\Re(z_x\bar z'_x)$，写 $X_x=(z_x+z'_x)/\sqrt2$、$Y_x=i(z_x-z'_x)/\sqrt2$。其先验条件表示为 $X_x=\sqrt{1+u_x}e^{i\alpha_x}$、$Y_x=\sigma_x\sqrt{1-u_x}e^{i\alpha_x}$，相角和公平符号独立。能量展开后，每条边给振幅非负的有向单项式，$Y$ 边还带两端符号。角积分只允许逐点平衡，符号积分只允许偶次。因此对 $X,Y,\bar X,\bar Y$ 任意非负系数多项式，条件期望非负。这里没有要求实重叠的分布满足 FKG，也未从这种正性推出两个带宏观标记的平方读数有统一重叠。
