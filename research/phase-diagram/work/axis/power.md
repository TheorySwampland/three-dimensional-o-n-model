# 增加易轴强度后的条件矩比较

研究推导，待复核。这里取 $N=3,4$，给定包括场轴在内的平面半径后使用圆周铁磁。四分量时，[直接读取单轴振幅的论证](../disorder/axis.md#从不可和到任意弱的易轴有序)需要三分量背景的格条件。平面半径本身仍满足格条件。以下给出从一个条件矩到更强易轴下的一阶矩的比较，不需要全体单轴振幅的格条件。

## 模型

取有限简单图，度有固定上界。写 $s_i=(X_i,Y_i,V_i)$，$a_i=X_i^2+Y_i^2$。用非负有界参数
$$
  \sum_{ij}\big[J_{ij}s_i\cdot s_j+t_{ij}X_i X_j\big]
                   +\sum_i (u X_i^2+h_i X_i).
$$
给定整张 $a$ 后，$\langle\ \rangle_a$ 表示条件圆周，$\lambda_u$ 表示半径平方的律。取任意固定 $k$，令
$$
  f_u(a)=\sum_{A} c_A
          \left\langle \prod_{i\in A}X_i\right\rangle_a,\qquad
        c_A\ge0,\quad |A|\le k.
$$
标签可重复。存在 $c>0$，只依赖度、参数上界与 $k$，对 $1\le p\le2$ 有
$$
  \boxed{\qquad
       \big[\lambda_u(f_u^p)\big]^{1/p}
                 \le\lambda_{u+v}(f_{u+v}),
              \qquad 0\le p-1\le c v.
  \qquad}                                                            \tag{1}
$$
假设沿途仍在参数上界内。特别地，条件两点、条件磁化和条件磁化率皆可使用同一个 $c$。测试的系数和、图大小、场的正下界都不进入常数。

## 有限能量下的熵

先作一般说明。设 $\lambda$ 是 $[0,1]^V$ 上满足 FKG 格条件的概率，任一坐标在给定其余坐标后的条件密度相对一个固定的、支撑为整个区间的先验 $\rho$ 在 $[c_0,C_0]$。设 $g\ge0$ 递增有界，满足
$$
       g(a_{-i},t)\le K g(a_{-i},t/2)\qquad(0<t\le1)
$$
对每一个坐标成立。则
$$
       \operatorname{Ent}_\lambda g
          \le C\sum_i\operatorname{Cov}_\lambda(g,a_i),
       \quad\operatorname{Ent}_\lambda g=
                       \lambda(g\log g)-\lambda(g)\log\lambda(g).     \tag{2}
$$
$C$ 只依赖 $c_0,C_0,K,\rho$。

依次读各坐标。固定以前的数值，写 $A$ 为待揭示坐标，$\psi(t)=\mathbb E[g\mid A=t]$，省略过去的条件。因格条件 $\psi$ 递增。又在任意给定未读坐标表下 $A\ge1/2$ 的条件概率至少 $c_0\rho([1/2,1])$，而给定 $A=t$ 后未读表相对于未给定 $A$ 的密度至多 $C_0/c_0$。故
$$
                   0\le\psi(t)\le C'\mathbb E\psi(A).
$$
若 $\mathbb E\psi>0$，设 $P=\psi/(C'\mathbb E\psi)$。由 $\log x\le x-1$，
$$
   \operatorname{Ent} \psi(A)\le
             \frac{\operatorname{Var}\psi(A)}{\mathbb E\psi(A)}
        = C'\operatorname{Cov}(\psi(A),P(A))
        \le C''\operatorname{Cov}(g,A).
$$
末项是给定过去的条件协方差。比较用[连续坐标 (4)](../disorder/axis.md#有限图和揭示不等式)的同一证明，把平方换成一次方，均值为零时熵为零。对过去取平均，条件协方差的平均至多为无条件协方差，因为两个条件均值都随过去递增。由熵的链式法则（对 $\mathbb E[g\mid\text{已读坐标}]$ 的熵作望远镜求和）得到 (2)。

## 半径平方

关于各点先验 $\operatorname{Beta}(1,(N-2)/2)$ 的乘积，$\lambda_u$ 的密度正比于两组方向配分之积。一组是剩余的 Ising 或圆周，半径为 $\sqrt{1-a_i}$，另一组是平面半径 $\sqrt{a_i}$ 的圆周，附加项只在这一组上。各自的对数混合二阶导数均非负。对第一组用 Griffiths 或 Ginibre 并同时反向换元，对第二组用 $X_i X_j$、$X_i^2$ 及 $X_i$ 都是非负系数余弦和。任一点只改变有界多项有界作用，条件密度满足 (2) 的假设。$f_u$ 随 $a$ 及 $u$ 均递增。再写 $Q_i=\langle X_i^2\rangle_a$，则
$$
          Q_i-\tfrac12a_i
                =\tfrac12 a_i\langle\cos(2\theta_i)\rangle_a
$$
也递增，其中 $X_i=\sqrt{a_i}\cos\theta_i$。

核对将 $a_i$ 减半的条件。固定各个圆周上的两个坐标的绝对值比例，余下为两套独立的非负真键 Ising，第一套还带有非负场。$i$ 处半径从 $\sqrt t$ 降到 $\sqrt{t/2}$，触及 $i$ 的所有 Ising 边强和场都乘 $1/\sqrt2$。$u$ 项的权比一致有界。带测试标签的未归一符号和可按每条边（含场边）的奇偶性求和，权非负，每个因子为 $\sinh$ 或 $\cosh$。改变的有限个因子各损失至多固定倍数，测试本身还至多损失 $2^{k/2}$，在原来为零的单项上无需比较。积分回各点的绝对值比例，分母同样有界比，故 $f_u^p$ 对 $1\le p\le2$ 满足 (2) 的假设，常数统一。

## 增强参数

对于非零测试，置 $B(u,p)=p^{-1}\log\lambda_u(f_u^p)$。由上文与 FKG，
$$
 \begin{aligned}
     \partial_p B
       &= \frac{\operatorname{Ent}_{\lambda_u}(f_u^p)}
                       {p^2\lambda_u(f_u^p)}
          \le \frac{C\sum_i\operatorname{Cov}_{\lambda_u}(f_u^p,a_i)}
                       {p^2\lambda_u(f_u^p)},\\
     \partial_u B
       &\ge \frac{\sum_i\operatorname{Cov}_{\lambda_u}(f_u^p,Q_i)}
                       {p\lambda_u(f_u^p)}
          \ge \frac{\sum_i\operatorname{Cov}_{\lambda_u}(f_u^p,a_i)}
                       {2p\lambda_u(f_u^p)}.
 \end{aligned}
$$
沿 $u$ 增加、$p$ 以足够小的固定速度减至一的线积分得 (1)。测试若在一个参数为零，可先加正的常数测试再取极限。
