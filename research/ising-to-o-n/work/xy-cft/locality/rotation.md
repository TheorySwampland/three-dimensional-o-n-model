# 真实有隙预测的局部转角平方响应

**条件定理，研究推导待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，假设[标准柱曲率](../../os/vector/twist.md)一致有界。令 $X=X_0$ 是实际整层，$F$ 为实读数，$|F|\le1$，支在 $t\ge cL$、直径 $C L$ 的盒中，$R=E[F\mid X]$。给定实角速度 $\phi$，支于直径 $C L$ 的面片，$|\phi|\le C$，相邻差至多 $C/L$。写
$$
       D=D_\phi=\sum_x\phi_x\partial_{\theta_x},\qquad \ell=\log(2L).
$$
先有
$$
              \|D R\|_4\le C\sqrt\ell,\qquad
                          \|D^2 R\|_2\le C\ell .                     \tag{1}
$$
因此[自适应带噪读数](../screen/query.md#逐次读数)的局部转角检验可直接用 $E|D R|^2$。即使 $R$ 在内部反射下不变，导致一阶响应的平均恒为零，这个检验也能保留响应。

## 四阶与二阶

先在关于实际零层对称的自由盒中计算。以 $dx$ 为整层 Haar 概率，$\Omega$ 为真实层密度平方根，$\Psi=\Omega R$。由[半图逐频率估计 (1)–(2)](../screen/boundary.md#面上的向量)，
$$
        \|D^2\Psi\|_{L^2(dx)}+\|D^2\Omega\|_{L^2(dx)}\le C\ell .
$$
有限盒中 $\Omega$ 光滑、严格正，分部积分给
$$
       \int \frac{(D\Omega)^4}{\Omega^2}\,dx
                 =3\int \frac{(D\Omega)^2}{\Omega}D^2\Omega\,dx .
$$
故 $B=(\int (D\Omega)^4/\Omega^2\,dx)^{1/4}\le C\sqrt\ell$。对 $\Psi$ 设 $A=(\int (D\Psi)^4/\Omega^2\,dx)^{1/4}$。将一份 $D\Psi$ 上的导数移给其余各因子，用 $|\Psi|\le\Omega$ 得
$$
                A^4\le 3A^2\|D^2\Psi\|_{L^2(dx)}+2 A^3 B .
$$
故 $A\le C\sqrt\ell$。由 $\Omega D R=D\Psi-RD\Omega$ 得 (1) 第一式，再用
$$
           \Omega D^2 R=D^2\Psi-R D^2\Omega-2 D\Omega\, D R
$$
及 Hölder 得第二式。没有将归一化条件均值的二阶导数直接换成半图波函数的二阶导数。

固定 $L$ 送盒子趋于全格。每个只在非负时间有限支撑上的有界读数 $U$，其整层预测在有限盒及全格可同时按真实二阶范数由同一有限层函数逼近，见[整面真实读数](../screen/boundary.md#无限整面的实际读数)。所需二阶矩由反射乘积给出。$R(X+t\phi)$ 也可写成
$$
                       \frac{E[F L_t\mid X]}{E[L_t\mid X]},
$$
其中 $L_t$ 是面角转动对连接第零层与第一层的有限组穿边的 Boltzmann 权比。分子分母在零点的一、二阶导数正是上述 $U$ 的预测，分母在零点为一。这些固定 $L$ 的读数统一有界，因而其有限个预测的乘积矩也收敛，得到全格 (1)。

## 看到此前读数再选择方向

设 $Y$ 为相邻整层，$Z=uX+vY$，$|u|+|v|\le C$。按[逐次读数](../screen/query.md#逐次读数)，每次选一条有限支撑实系数行 $a_j$，观察 $\langle a_j,Z\rangle+N_j$，噪声为独立标准高斯。允许使用独立随机数、此前读数和距 $\operatorname{supp}\phi$ 至少 $cL$ 的两面全部真实原角。每份已实现的行表 $A$ 满足 $\|A\|\le1$，以 $k-1$ 为所用行数的期望。若 $e=E|R-g|^2$ 为任意估计的均方误差，取 $0<\alpha<1$ 如[面上谱权](frequency.md#面内权重)，则
$$
   \boxed{\qquad
       (E|D R|^2)^3\le C e\,\ell^2
              \left(\ell^2+L^\alpha(k\ell)^{1-\alpha/2}\right).
        \qquad}                                                     \tag{2}
$$
若行预先给定且不看远处自旋，右侧可将 $k\ell$ 改为 $k$。特别地，若 $E|D R|^2$ 至少有负对数幂的下界而误差为 $O(1/L)$，则 $k$ 至少为 $L^{(1-\alpha)/(1-\alpha/2)}$ 除以一个对数幂。

先对 $g$ 截断，假定步数有上界。记 $H=E[g\mid X,Y]$，把 $D$ 延伸为同时对 $X,Y$ 作同角型的转动；它作用在 $R$ 上不变。由[逐次得分 (4)–(5)、(10)](../screen/query.md#得分)，
$$
        E|DH|\le\sqrt{e\,E|\mathcal S|^2},\qquad
          E|\mathcal S|^2\le C L^\alpha(k\ell)^{1-\alpha/2}.
$$
这里只用对每份报告求导时行表不动。固定行版本见[面谱分割](../screen/neutral.md#估计所需的秩)。记 $S$ 为两层联合律沿 $D$ 的对数密度导数，有 $\|S\|_2\le C\sqrt\ell$，见同页[两层得分](../screen/neutral.md#估计所需的秩)。

以 $w(a)=a/\sqrt{1+a^2}$，$\mathcal J=E[(D R)w(D R)]$。插入 $D H$，再对 $R-H$ 分部积分，由 $|w|,|w'|\le1$ 和 (1)，
$$
   \mathcal J\le E|D H|+\sqrt e\big(\|D^2R\|_2+\|S\|_2\big)
                \le C\sqrt e\big(\sqrt{E|\mathcal S|^2}+\ell\big).
$$
对 $|D R|\le1$ 的二阶矩用 $\sqrt2\mathcal J$ 上盖；余下部分的一阶矩也有同一上界，四阶矩至多 $C\ell^2$。故
$$
                 E|D R|^2\le C(\mathcal J+\mathcal J^{2/3}\ell^{2/3})
                             \le C'\mathcal J^{2/3}\ell^{2/3},
$$
最后一步用 $\mathcal J\le C\sqrt\ell$。立方给 (2)。对一般停止步数，截在第 $n$ 步尚未停止时改报零，误差变化趋零，步数期望不增，送 $n\to\infty$ 即可。
