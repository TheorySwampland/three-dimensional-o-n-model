# 非中性格表的有限时长减除

**研究推导，待复核。** 目标是在[整表大偏差](../localcost/limit.md)的尺度 $L$ 上，给每一团实际整数磁荷一个确定乘子。即使总荷非零，也要能单独取值。做法是在格桥上只减去物理时长不超过一的部分。时长一可换成任意固定正数。

## 单团费用

取原齐次 GG，$\epsilon=d5^{-N}$，$C=e^2/(4\pi^2)$，$c_N=C\epsilon$，物理质量平方平移 $t_N\to t$。对一般有限整数表 $q$ 用无限格 Coulomb 面，闭桥相位由实穿量模 $2\pi$ 确定，填面的选择由整数荷无关性消去。沿用[格桥损失](../localcost/long.md#任意长度的真实格桥) $B_l(q)$，含回返概率和全体根，置
$$
 \begin{aligned}
     t_l&=l\epsilon^2/3,\qquad
     R^0_N(q)=\frac{(q,G_{\mathbb Z^3}q)}{2c_N}
                       +\sum_{0<t_l\le1}\frac1l B_l(q),\\
     B(v)&=\int_0^1 W_s(v)\,\frac{ds}{s},\qquad
     Q_C(v)=\frac{|v|^2}{2C},\qquad B_C(v)=Q_C(v)+B(v).
 \end{aligned}                                                       \tag{1}
$$
$W_s$ 为[布朗桥常场损失](field.md#结论)。每一份 $R^0_N$ 都有限。事实上 $\sum|q|\le M L^2$ 时，在任意时长有 $B_l(q)\le K_M L^3$，由[弱三半次计数及两半桥](../localcost/long.md#任意长度的真实格桥)的第一项即得。该项证明只用总变差及每个非零格荷模不小于一。中性只用于该页长时端的第二项。

下文假设 $W=w_{t+}>0$。写 $J=J_t=A(t,\cdot)-Q_C$，对任意紧支实测度 $\rho$，令 $U=U_\rho=x/(4\pi|x|^3)*\rho$，定义
$$
 \begin{aligned}
      c^0(\rho)&=\int [J(U)-B(U)],\\
      \mathcal E^0_\rho(U+u)&=\int \big[Q_C(u)+J(U+u)-B(U)\big]
                                =\mathcal F_{1,\rho}(U+u)+c^0(\rho),
                  \qquad u\in L^2,\quad\operatorname{div}u=0 .
 \end{aligned}                                                       \tag{2}
$$
其它分布费用无穷。$B$ 的二阶导数有共同界，因为 $W_s$ 的二阶导数由面积二阶矩至多 $K\sqrt s$。特别 $0\le B(v)\le K|v|^2$。又
$$
       0\le\ell|v|^{3/2}-B(v)=\int_1^\infty W_s(v)\,\frac{ds}{s}\le K,
                 \qquad \ell=\eta(3/2)/\sqrt{4\pi}
$$
由[常场积分](field.md#时长减除换成空间减除)。因此 $c^0(\rho)$ 在任何固定有界域内由[大场余项 (5)](../localcost/measure.md#定义域和凸性)与 $U$ 的弱三半次界给出绝对可积性，在无穷处用 $J,B$ 的二次上界和 $U=O(|x|^{-2})$ 即可。按[无散变量上的费用](decompose.md#固定放大因子)，(2) 是凸好费用，允许减去任一实 Schwartz 线性窗。紧支光滑无散 $u$ 给出稠密试场，相应费用收敛。

若实测度列共同紧支、总变差有界且弱星收敛，则 $c^0$ 随之收敛。确实近核先截断得 $U$ 在每个紧集的强一次收敛，前述余项是至多 $K(1+|U|^{4/3}\log^m(2+|U|))$，一致可积，尾部也有一致的可积控制。这些论证都未要求 $\rho$ 中性。

当实际格表满足[整表条件 (1)](../localcost/limit.md#结论)，尤其逐表中性、$\rho_{N,L}\rightharpoonup \rho$，则
$$
    \boxed{\quad e^{R^0_N(q)}z_N(q)\operatorname{Law}_q(Y_L)
              \quad\text{以速度 }L^3\text{ 有费用 }\mathcal E^0_\rho .
           \quad}                                                   \tag{3}
$$
包括实窗压强及倾斜。事实上所少乘的行列式对数为 $\sum_{t_l>1}B_l(q)/l$，由[时长极限 (3)–(4)](../localcost/long.md#取正时长的极限)，除以 $L^3$ 后趋于 $\int[\ell|U|^{3/2}-B(U)]$，这正是相对 $\mathcal E^\#_{\rho,t}$ 所多的费用。相同换算适用于[实际复制上界和原表下界 (5)](../localcost/limit.md#固定宏观立方的比较)。本节的 (3) 不用单位荷平台。

## 两团之间的项

固定有限个 $q_i$，这里固定的是团数，每团可有任意点数。设 $\sum_i\|q_i\|_1\le M L^2$，各团的位置除以 $L$ 后在共同紧集中，异团距离至少为 $r L$，$r>0$ 固定。$q_i$ 的荷除以 $L^2$ 后在该坐标下弱星趋于 $\rho_i$。令 $U_i=U_{\rho_i}$，$\Delta f(u_i)=f(\sum_i u_i)-\sum_i f(u_i)$。则
$$
 \boxed{\qquad
     \lim_{N,L\to\infty} L^{-3}
          \left[R^0_N\left(\sum_i q_i\right)-\sum_i R^0_N(q_i)\right]
                          =\int\Delta B_C(U_i).
       \qquad}                                                      \tag{4}
$$
总表也不需要中性。更一般地，**只要**异团距离至少为 $rL$，没有位置上界，左侧极限符号内的量就有绝对值上界 $K_M/r$，常数与团数无关。

Maxwell 部分用格 Green 核平方和中的不同团交叉项。由格核的反距离界得 $K_M/r$，紧支时由[互离核极限](../localcost/balance.md#同一格表)或直接用 $G(x)\sim (4\pi|x|)^{-1}$ 得 $\int\Delta Q_C(U_i)$，最后用[不同源之间的分部积分](interaction.md#交叉积分)。对任意闭桥令 $z_i$ 为各团的相位因子，则
$$
  \left|\prod_i z_i-1-\sum_i(z_i-1)\right|
                             \le\sum_{i<j}|z_i-1|\,|z_j-1|.
$$
逐团内再以单点作三角不等式，按[每对相位的第一个界 (5)](../step/atom.md#一对相位的两种界)，
$$
       L^{-3}\left|B_l\left(\sum_i q_i\right)-\sum_i B_l(q_i)\right|
                                \le K_M\,\sqrt{t_l}/r .             \tag{5}
$$
这给所有 $t_l\le1$ 的可和控制及 $K_M/r$ 的全界。

对紧支族的每个固定正时长，非中性的单团仍有沿偶步 $t_l\to s>0$ 的
$$
              \frac{B_l(q_i)}{2L^3}\longrightarrow\int W_s(U_i).
$$
[定时长格桥 (4)](../localcost/long.md#取正时长的极限)的有界域证明照用，因为[局部近常量 (3)](../localcost/background.md#小盒的常场近似)对未截断的 Coulomb 面只使用局部估计。无穷远端的真面界改为 $K\epsilon^2 |y|^{-2}$，一阶格差分界为 $K\epsilon^3L^{-1}|y|^{-3}$。同一证明将最大位移按半径 $2^k\sqrt l$ 分组，在半径小于 $|y|L/(10\epsilon)$ 时，单根损失除以 $l^{-3/2}$ 后有界于
$$
                 K_s\min(e^{-c4^k},4^k |y|^{-4}).
$$
对第二项取 $7/8$ 次方、第一项取 $1/8$ 次方再求和即得可积尾。更大半径组直接用最大位移指数界，尾部仍可积。总表亦然。由 (5) 可送到零时长。换积分次序时用
$$
             |\Delta W_s(U_i)|\le K\sqrt s\sum_{i<j}|U_i|\,|U_j|
$$
及不同团的乘积可积性。即得 (4)。

## 一个只读自身 Coulomb 场的换算

还可用 $t$ 和 $q$ 给 (1) 添一项，适合[长波的互离团](interaction.md#结论)。令 $\rho_q^{\rm phys}=\sum_x q(x)\delta_x$，这里使用真实物理位置，荷不除以 $L^2$。取
$$
             R^J_N(q)=R^0_N(q)+c^0(\rho_q^{\rm phys}).
$$
该乘子不依赖 $L$，因为 $U_{\rho_q^{\rm phys}}(Ly)=U_{\rho_{N,L}}(y)$，所以 $c^0(\rho_q^{\rm phys})=L^3 c^0(\rho_{N,L})$。由上文连续性，(3) 用 $R^J_N$ 时费用正是 $\mathcal F_{1,\rho}$。而 (4) 中将 $R^0_N$ 换成 $R^J_N$ 时，右端变成
$$
                  \int\Delta A(t,U_i).                             \tag{6}
$$
这里 $\Delta A(t,U_i)=A(t,\sum_i U_i)-\sum_i A(t,U_i)$。由[全域梯度 Lipschitz 界 (3)](decompose.md#固定放大因子)及 $B$ 的二阶导数界，$J-B$ 的交叉项模至多 $K\sum_{i<j}|U_i||U_j|$。即使各团位置没有共同上界，应用此式于 $\rho_q^{\rm phys}$，再用
$$
      \int\frac{dy}{|y-x|^2|y-z|^2}=\frac{K}{|x-z|},\qquad x\ne z
$$
和总变差界，仍得 $K_M/r$ 的同一估计。积分等式由平移、旋转、缩放及两奇点的一次局部可积性得到。两种乘子都含**团内全部**位置关系，特别在小间距下不应直接以各点乘子的积代替。
