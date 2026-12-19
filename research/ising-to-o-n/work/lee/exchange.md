# 逐点交换与二次谐波的条件矩

有限零场铁磁 XY 图或零场自由态的有限边缘。$z_i=X_i+\mathrm iY_i=e^{\mathrm i\theta_i}$，$G_{ij}=\mathbb E z_i\bar z_j$。本页给出一个正窗高斯时仍能保留的精确条件律限制，并给出[同汇点矩](../switch/random.md#同汇点的高次比较在极限中饱和)的另一种证明。不假设别的磁窗同时高斯。

## 无序对上的正测度

写 $q_i=\cos(2\theta_i)$，取独立副本，用撇号区别。令 $\mathcal S$ 为每点分别得到的无序对 $\{q_i,q_i'\}$ 生成的信息。对于 $U$ 为 $X$ 的非负系数多项式，$V$ 为 $Y$ 的非负系数多项式，有
$$
 \boxed{\quad -\tfrac12\mathbb E[(U-U')(V-V')\mid\mathcal S]\ge0 .\quad}    \tag{1}
$$
也可用这些多项式按单调级数得到的非负偶函数，如正窗和的 $\cosh$。所以对于任意 $\mathcal S$ 可测复数 $\Psi$，$|\Psi|\le1$，
$$
 \left|\tfrac12\mathbb E[(U-U')(V-V')\Psi]\right|
 \le\mathbb E U\,\mathbb E V-\mathbb E UV .                              \tag{2}
$$

**证明。** 按[幅度 FKG](../embedding/gram.md#条件符号)，$q$ 的密度 $p$ 相对于反正弦律乘积满足格条件。给定各点的最小值与最大值，令 $\sigma_i$ 指示第一份取较大者。条件密度正比于 $p(q(\sigma))p(q(-\sigma))$，这里用 $\pm1$ 编码。每一因子都满足格条件，后者利用同时颠倒各坐标次序。故交换符号有 FKG，且关于整体反号对称。给定两份全部振幅后，每份的 $X$ 符号和 $Y$ 符号是独立的铁磁 Ising。按 Griffiths 不等式，条件的 $U-U'$ 均值随 $\sigma$ 增加，$V-V'$ 均值随之减少，两个均值都是奇函数。因此 (1) 成立。非负偶级数先截断后取极限。自由态只用有限个有序对时，先在整张有限图使用 (1)，再对保留的无序对取条件均值。连续非负测试的比较传到局部极限，由紧空间上的正测度刻画得到 (1)。

特别地，令 $\psi(q)=\prod_i\psi_i(q_i)$，其中是任意有限支撑的单点因子，$|\psi_i|\le1$。取 $\Psi=\psi(q)\psi(q')$，
$$
 \left|\mathbb E[UV\psi]\,\mathbb E\psi
       -\mathbb E[U\psi]\,\mathbb E[V\psi]\right|
 \le \mathbb E U\,\mathbb E V-\mathbb E UV .                            \tag{3}
$$
这给出任意振荡频率下的统一界，无需分别除以可能很小的特征函数。

## 一个磁窗的联合极限

取有限支撑 $f_i,w_i\ge0$，定义
$$
 M=\sum_i f_i z_i,\quad \mathbb E|M|^2=1,\qquad
 Q=\sum_i w_i z_i^2,\qquad B=\sum_{ij}w_iw_jG_{ij}^2 .
$$
考虑任意图和测试的序列，假定 $B$ 一致有界且 $M$ 趋于标准复圆高斯。仅用 $2-\mathbb E|M|^4\to0$ 也行，由[零点乘积](response.md)和整体旋转即得高斯。以下在任何 $(M,Q)$ 的联合弱子列极限下仍记同一符号。令 $M=X+\mathrm iY$，$Q=A+\mathrm i C$，
$$
 h=\tfrac12\mathbb E[Q\bar M^2],\qquad W=Q-h M^2 .
$$
则有以下结论。

* 对每个充分小的实数 $u$，以 $e^{uA}$ 倾斜后的 $X,Y$ 仍独立。同时转动磁窗与二次谐波也成立，转角之比是一比二。
* 存在 $a,b\ge0$，使得几乎处处
$$
 \boxed{\qquad
 \mathbb E[W^k\mid M]=0\quad(k=1,2,\ldots),\qquad
 \mathbb E[|W|^2\mid M]=2a+2b|M|^2 .
 \qquad}                                                              \tag{4}
$$
所以给定 $M$，两实分量的协方差矩阵是 $(a+b|M|^2)I$。这没有要求整个余量的条件分布旋转不变。

上述 $h$ 为实非负数，且 $0\le h\le\liminf\frac12\sum_i w_i(Gf)_i^2$，沿当前联合收敛子列取下极限，用[同址比较](../embedding/gram.md#局部读数与尺度)即可。

## 一致可积与倾斜独立

[带标签复 Wick 不等式](../loop/overlap.md#极点以内)给出 $\mathbb E|M|^{2k}\le k!$。对 $\mathbb E|Q|^{2k}$ 也可逐项换成协方差 $G$ 的复圆高斯自旋，其余权都非负。对应高斯二次式按实对称矩阵 $\sqrt w\,G\sqrt w$ 对角化，分布为 $\sum_j\lambda_j \zeta_j^2$，其中 $\zeta_j$ 独立标准复圆高斯，$\sum_j\lambda_j^2=B$。其实部的矩母函数为 $\prod_j(1-u^2\lambda_j^2)^{-1/2}$，由对数展开在 $|u|\sqrt B\le1/2$ 时一致有界。两边圆对称，故实部偶矩也有相同比较。由对称性与两坐标 Cauchy，某个固定 $\eta>0$ 满足
$$
 \sup\mathbb E e^{\eta(|M|^2+|Q|)}<\infty .                              \tag{5}
$$
于是联合极限存在子列，各固定矩收敛。

在 (3) 取 $U=(\operatorname{Re}M)^{2k}$，$V=(\operatorname{Im}M)^{2j}$，$\psi=e^{\mathrm i t\operatorname{Re}Q}$。右侧因高斯极限而趋零。传至极限后，由 (5) 将 $t$ 延拓到包含实轴的带，可取小纯虚数。由于关于两坐标分别反射的对称性，奇矩的因子化也成立。矩母函数存在，故倾斜后 $X,Y$ 独立。

## 条件累积量的次数

以 $m=x+\mathrm i y$ 表示磁窗取值。记 $g_k(x,y)$ 为给定 $M=m$ 时 $A$ 的第 $k$ 个累积量。由刚才的倾斜独立性和零倾斜时 $X,Y$ 独立，
$$
 \mathbb E[e^{uA}\mid X,Y]\,\mathbb E e^{uA}
 =\mathbb E[e^{uA}\mid X]\,\mathbb E[e^{uA}\mid Y] .
$$
先在小的有理 $u$ 上同时取等式，再由条件指数矩在零附近展开。于是对某个偶函数 $p_k$，
$$
 g_k(x,y)=p_k(x)+(-1)^k p_k(y).                                      \tag{6}
$$
这里用到交换 $X,Y$ 时 $A$ 反号，常数按对称性分摊。各 $g_k,p_k$ 可取相应高斯测度下的平方可积版本，由条件 Jensen 和 (5) 得到。

另一方面，给定 $M=e^{\mathrm i\theta}r$ 时，$Q$ 的条件分布是随 $\theta$ 转动 $2\theta$ 的一族，因 $M\ne0$ 几乎必然且 $Qe^{-2\mathrm i\arg M}$ 与 $|M|$ 的联合量在整体旋转下不变。累积量多线性给出 $g_k$ 的角频率不超过 $2k$。

为说明这两个限制的合力，把 (6) 投影到高斯的第 $n$ 个 Hermite 齐次空间。该空间是次数至多 $n$ 的多项式对次数至多 $n-1$ 的正交补，故投影和旋转交换。偶数 $n>0$ 的投影是
$$
 c_n\left(H_n(\sqrt2 x)+(-1)^k H_n(\sqrt2 y)\right)
$$
的形式，奇数 $n$ 的投影为零。若 $c_n\ne0$，最高次项至少有频率 $n$ 或 $n-2$。事实上 $\cos^n\theta+(-1)^k\sin^n\theta$ 在这两频率中的一项相加，另一项相消，低次项不能消去最高径向幂。故 $n\le2k+2$，即 $g_k$ 是多项式。

实际次数至多 $2k$。确有 $|g_k|\le C_k\mathbb E[|Q|^k\mid M]$，对累积量的各项应用条件 Hölder 即可。于是对整数 $p\ge2$，由 (5) 得 $\|g_k\|_p\le C_k' p^k$。非零 $d$ 次多项式在非退化二维高斯下的 $L^p$ 范数至少为 $c p^{d/2}$，只须在最高齐次项模一致离零的一段角和 $[\sqrt p,2\sqrt p]$ 的径向区间积分。这就排除了高于 $2k$ 的次数。

由 $k=1$ 得 $\mathbb E[A\mid M]=c(x^2-y^2)$。再用整体转动 $\pi/4$ 得 $\mathbb E[Q\mid M]=cM^2$，与 $\bar M^2$ 取内积可知 $c=h$。

## 方差与高次全纯矩

二阶时 (6) 给出
$$
 g_2=a+b(x^2+y^2)+d(x^4+y^4),\qquad d\ge0 .
$$
最后一个符号来自方差非负和高斯满支撑。由 $g_2=\mathbb E[(\operatorname{Re}W)^2\mid M]$ 及整体旋转，
$$
 \tfrac14\mathbb E[W^2\bar M^4]
 =\mathbb E[g_2\bar M^4]=\tfrac d8\mathbb E|M|^8 .                       \tag{7}
$$
在有限图上，[两条带标记汇点的开迹比较](../switch/visit/bridge.md#软二矩)给
$$
 0\le\mathbb E[Q^2\bar M^4]\le6(\mathbb E[Q\bar M^2])^2 .
$$
具体地，把四个磁腿按哪些两个接到第一组汇点标签分成六种，每种的两条相应开迹反向，舍弃反向后的连接限制。即使汇点重合也按标签分。取联合极限得到右侧 $24 h^2$，而条件均值已给出
$$
 \mathbb E[Q^2\bar M^4]=24h^2+\mathbb E[W^2\bar M^4] .
$$
结合 (7) 迫使 $d=0$。于是 $a,b\ge0$。转动 $\pi/4$ 后方差相同，给出 (4) 的模平方公式。

对 $k\ge2$，把 $A$ 改成 $\operatorname{Re}W$ 后条件累积量 $g_k$ 不变，且
$$
 \begin{aligned}
 \|g_k\|_p
 &\le C_k\|\mathbb E[|W|^k\mid M]\|_p\\
 &\le C_k\|\mathbb E[|W|^2\mid M]\|_p^{1/2}
          \|\mathbb E[|W|^{2k-2}\mid M]\|_p^{1/2}
 \le C_k' p^{k-1/2}.
 \end{aligned}
$$
最后一步用 (4) 中已经证明的方差公式和 (5)。所以其次数至多 $2k-2$。按矩与累积量的多项式关系，$\mathbb E[(\operatorname{Re}W)^k\mid M]$ 的次数也至多 $2k-2$，因一阶项为零。但该条件矩角频率 $2k$ 的部分恰是 $2^{-k}\mathbb E[W^k\mid M]$，由整体旋转可直接对 $(W+\bar W)^k$ 逐项读出。故这一项为零，证毕。

特别是 $\mathbb E[Q^k\mid M]=h^k M^{2k}$，从而
$$
 \mathbb E[Q^k\bar M^{2k}]=(2k)!h^k .
$$
这给出了固定阶的高斯极限等式。这里由 (1) 导入倾斜独立性，再只用两汇点比较得到全部阶数。

## 范围

给定一个标准复高斯 $M$，若取独立标准复高斯 $Z,Z'$，那么
$$
 Q=hM^2+\alpha M Z+\delta Z'
$$
也满足本页的旋转性、倾斜独立性与 (4)，其中 $h,\alpha,\delta$ 为实数。事实上给定 $M$ 的实部倾斜权是 $\exp(uh(x^2-y^2)+u^2(\alpha^2|M|^2+\delta^2)/4)$，可分解为两个单变量的乘积。这个例子说明，以上限制本身还不足以排除磁窗高斯。它没有被构造成临界格点模型的极限。
