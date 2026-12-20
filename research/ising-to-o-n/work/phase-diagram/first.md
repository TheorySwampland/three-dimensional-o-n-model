# Q1　最靠近原点的零点与热导数的两项抵消

三维偶周期立方体，体积 $V$，$N\ge3$。只跟踪一个简单零点。以下为研究证明，待复核。

## 一　所有温度使用同一支

令 $X,Y$ 为两个不同分量，$Z_i=(X_i+\mathrm iY_i)/\sqrt2$，置
$$
 \mathcal F(p,q)=\left\langle e^{\sum_i(p_iZ_i+q_i\bar Z_i)}\right\rangle,
 \qquad F(x)=\mathcal F(x\mathbf1,\mathbf1)
   =\left\langle e^{\sqrt{2x}\sum_i X_i}\right\rangle .
$$
期望用零场归一化律。第二个等号由整体旋转，只保留两组次数相同的项。$F$ 是整函数，根为负实数。按距原点由小到大记为 $-s,-s_2,\ldots$，$s=s_V(\beta)>0$。根存在及乘积展开见[平面荷的极点式 (1)](../dimer-hit/cubic/charge-pole.md)，$F$ 非常数。由[单根定理](simple.md)，$s$ 在整个 $\beta>0$ 上实解析。局部的最靠前根不会被其它根替换，因为可在含首根、不含第二根的固定闭圆盘上数根。

令 $\phi(t)=\int e^{\mathrm i t X}\,d\sigma$ 是单个单位球面自旋的特征函数，$j$ 为其第一个正零点。则
$$
       \boxed{\qquad V^2s\longrightarrow
          \begin{cases} j^2/(2m_*^2),&m_*>0,\\
                         +\infty,&m_*=0 .
          \end{cases}\qquad}                                       \tag{1}
$$
由[全盒球面极限](loop.md)，$F(z/V^2)$ 在复紧集上一致趋于
$\int e^{\sqrt{2z}m_*X}\,d\sigma$，可直接按有界的全盒均值展开。极限的首根同样简单，失序时极限恒一。故 (1) 由小圆周计数而得。这一步也适用于同时 $\beta_V\to\beta>0$。

## 二　只读最近邻差的两个留数

取最近邻 $i,j'$ 并置 $v=e_i-e_{j'}$，这里 $e$ 是格点指标空间的单位列。定义
$$
 h=\operatorname{Res}_{x=-s}[-\partial_{p,v}^2\log\mathcal F],
 \qquad d=\operatorname{Res}_{x=-s}[\partial_{p,v}\partial_{q,v}\log\mathcal F],
 \qquad (p,q)=(x\mathbf1,\mathbf1).
$$
先对各点独立的源求偏导再代入。平移使两个方向的一阶导数恒零，故只有至多单极点。有
$$
 \boxed{\quad
 \frac{ds}{d\beta}=-\frac{3V}{2}\,[N d-(N-2)s h],\qquad
 \begin{pmatrix}h&d\\d&s^2 h+4s/V\end{pmatrix}\succeq0 .
 \quad}                                                             \tag{2}
$$
为证第一式，在均匀实场 $\sqrt{2x}$ 下，将最近邻差的纵向与单横向平方均值延拓为 $L(x),T(x)$。记上述取留数以前的两个函数为 $B,C$。由平衡缩放和横轴反射，
$$
                    L=C-x B,\qquad T=C+x B .
$$
在 $-s$ 的留数分别为 $d+s h,d-s h$。$\partial_\beta\log F$ 的留数为 $s'$。写每键点积为 $1-|s_i-s_{j'}|^2/2$，求和共 $3V$ 条，零场归一化项没有留数，即得。

第二式用[两种反演荷源式 (2)–(3)](../dimer-hit/cubic/phase-form.md)。具体地，在该文的齐次实稳定多项式逼近中，取两方向 $p=x\mathbf1+t v,\ q_i=(1+u v_i)^{-1}$，并乘上清除分母的幂。关于 $t,u$ 的负对数 Hessian 在首个负根处的一阶极点矩阵，是最小根参数的负 Hessian，由最小根的凹性正半定。充分靠后的逼近在首根周围只有一个单根。用围道积分取极限，清分母因子贡献的常数矩阵无留数。右下元来自
$x^2 B-2x\partial_{p,v^2}\log\mathcal F$，其中 $v^2$ 逐项平方，后一个对数导数因平移对称等于 $2F'/(VF)$。这给出 $4s/V$ 的修正。

因此任取有序 $\alpha$ 和 $\theta>\alpha$，
$$
 m_*(\theta)=0\quad\Longleftrightarrow\quad
 \int_\alpha^\theta\frac{3V}{2}
       \big[(N-2)h-Nd/s\big]\,d\beta\longrightarrow+\infty .         \tag{3}
$$
等式右侧积分精确地是两端 $s$ 比值的对数。无需跟踪其余零点，也没有因根交换而产生的额外项。

## 三　首根处的一张概率表

写 $H_{kl}=(\partial_{p_k}\partial_{p_l}\mathcal F)(-s\mathbf1,\mathbf1)$。则 $F''(-s)>0$，而且
$$
 A_{kl}=H_{kl}/F''(-s),\qquad
 A_{kl}\ge0,\quad A\mathbf1=\mathbf1/V,\qquad
             \mathbf1\mathbf1^{\mathsf T}/V^2-A\succeq0.              \tag{4}
$$
$F''(-s)/F'(-s)=2\sum_{l\ge2}(s_l-s)^{-1}$ 由乘积公式，严格正是因为 $F$ 的正阶幂系数全不为零，因而有不止一个根。为证逐项正性，固定第二源为一，对第一源使用[实稳定逼近](../dimer-hit/cubic/charge-pole.md#平面荷与普通实稳定性)。对任意坐标求导后，沿全一方向的最大根不会超过原最大根。事实上对一元特化 $P(x\mathbf1+t e_i)$，在 $t=0$ 处 $\partial_t\log P$ 的虚部在上半平面非正，因此它在实根的留数非负，且在无穷处趋零（非负系数与齐次最高项沿全一方向不消失）。在最大根右侧这个对数导数非负，若不恒零则严格正。微分保持稳定与系数非负，可再作一次。取逼近极限即得 $H_{kl}\ge0$。行和由平移及链式法则。对任意 $v\perp\mathbf1$，仍可用 (2) 的左上元证明 $-H[v]/F'(-s)\ge0$，故最后一个矩阵正半定。

这给 $0\le V^2 A_{kl}\le2$。事实上最后一个矩阵的对角元至多 $1/V^2$，再应用二阶子式即可。同一归一化在有序和失序时都可用。

## 四　为什么只证明 $h$ 正还不够

固定有序点，记 $m=m_*(\beta)>0$，沿第一轴的最大磁化纯态为 $\nu$。置
$$
 a=\nu(X_i^2-Y_i^2),\qquad b=\nu(X_iX_{j'}-Y_iY_{j'}).
$$
由[同址下界](loop.md)和[严格质量](strict.md)，$b>a\ge m^4$。有
$$
 \begin{aligned}
  V^2(d-sh)&\to -2(b-a)/m^2,\qquad
  V^2(d+sh)\to 2(N-1)(b-a)/m^2,\\
             h&\to 2N(b-a)/j^2,\qquad
             V^2 d\to (N-2)(b-a)/m^2.                              \tag{5}
 \end{aligned}
$$

确实，全盒平均与任意固定点对的联合读数可在极限中按均匀方向 $e$ 及其纯态计算。先对局部读数取全盒平移平均，因源均匀不改变插入值，再用[经验概率证明](loop.md)式 (5) 附近的论证。对固定实列的局部线性组合 $S_v=\sum v_i s_i$，在方向 $e$ 的纯态，其二阶张量为
$B_0 I+(A_0-B_0) ee^{\mathsf T}$，其中 $A_0=\nu((S_v^1)^2)$，$B_0=\nu((S_v^2)^2)$。在极限首根插入 $e^{\mathrm i j e_1}$，常数项消失，第二轴平方的球面平均为 $-\phi'(j)/j$，第一轴平方的平均为其 $-(N-1)$ 倍。这由对径向特征函数作二阶微分及球面约束得到。关于 $z=V^2 x$ 的极限配分导数为 $-m^2\phi'(j)/j$，故横向与纵向读数的 $z$ 留数分别为 $(A_0-B_0)/m^2$ 与 $-(N-1)(A_0-B_0)/m^2$。用复紧集收敛对分子和分母导数取极限，且最近邻差的 $A_0-B_0=2(a-b)$，即得 (5)。

同一计算极化到任意固定 $k,l$，给 $V^2 A_{kl}\to \nu(X_k X_l-Y_kY_l)/m^2$。具体而言，纵横差的 $x$ 留数是 $-2s H_{kl}/F'(-s)$，而 $F''(-s)/(V^2 F'(-s))\to N m^2/j^2$，后式由 $\phi''+(N-1)\phi'/t+\phi=0$ 得到。

所以在每个固定有序点，(3) 方括号内的两项都趋于严格正的同一数。矩阵 (2) 无法单独保证抵消后的差是 $O(1/V)$。仍需控制首根处的混合导数与同荷导数相消后的余量，特别是在趋近有序分支右端时。
