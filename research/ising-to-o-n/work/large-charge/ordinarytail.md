# 普通单端链交点的条件均值几乎必然发散

**研究稿，待复核。** 三维最近邻零场铁磁 XY，取磁化率发散阈值 $\beta_\chi$ 的自由态。记 $|x|=|x|_\infty$，$Q_R=\{|x|\le R\}$，$z_x=e^{\mathrm i\theta_x}$，
$$
 G(x)=\langle z_0\bar z_x\rangle,\quad K(x)=\langle z_0^2\bar z_x^2\rangle,\quad
 \mathcal K_R=\sum_{Q_R}K(x),\qquad g(n)=G(ne_1),\quad k(n)=K(ne_1).
$$
固定 $b$，在自由盒内对单份物理流按源 $0-b$ 作概率归一，每条边每个方向重数 $m$ 的权为 $(\beta_\chi/2)^m/m!$。在各点连同外腿独立均匀配对。先固定位置取自由盒穷竭，再送 $|b|\to\infty$，从所得[普通单端律](../xy-threshold/arm.md)独立抽两条从零出发的无穷链 $\gamma,\gamma'$，保留各自的配对。令
$$
 I_x=\mathbf1_{\{x\in\gamma\}},\quad P(x)=\mathbb E I_x,\qquad
 D_R=\mathbb E[|\gamma\cap\gamma'\cap Q_R|\mid\gamma]
      =\sum_{Q_R}P(x)I_x,\qquad \mathcal P_R=\sum_{Q_R}P(x)^2 .
$$
按不同点计。下文使用[一荷尾平凡](../embedding/association/source-tail.md)和[荷二与单端比较](kernelvisit.md)作为研究稿输入。无须四点 Wick 假设。

## 结论

沿全部整数半径，
$$
 \boxed{\quad
 \|D_R\|_3\lesssim \mathbb E D_R=\mathcal P_R\asymp\mathcal K_R,
 \qquad
 \frac{D_R}{\mathcal P_R}\rightharpoonup 1
                  \quad\text{在 }L^3\text{ 中弱收敛} .
 \quad}                                                            \tag{1}
$$
特别地，对第一条链的任意固定正概率事件 $E$，有
$\mathbb E[D_R\mid E]/\mathcal P_R\to1$。对任意预先选定的确定列 $R_j\to\infty$，
$$
 \boxed{\quad
 \liminf_{j\to\infty}\frac{D_{R_j}}{\mathcal P_{R_j}}\le1\le
 \limsup_{j\to\infty}\frac{D_{R_j}}{\mathcal P_{R_j}},\qquad
 D_\infty=\sum_{x\in\gamma}P(x)=\infty\quad\text{几乎处处} .
 \quad}                                                            \tag{2}
$$
这去掉了[桥合并](bridgegain.md)和[负矩低尾](bridgeinverse.md)中推出发散时的增长条件。上述两篇在有限半径仍给出另外的速率。

## 一个壳的不同点数

固定 $0<\eta<1/2$，写
$$
 v_j=2^{3j/2}\sqrt{k(2^j)},\qquad V_i=\max_{0\le j\le i}2^{-\eta(i-j)}v_j ,
 \qquad S_i=\{x:2^i\le |x|<2^{i+1}\}.
$$
有
$$
 \left\|\sum_{x\in S_i} I_x\right\|_3\le C_\eta 2^{3i/2}V_i,\qquad
                  \sup_{x\in S_i}P(x)\le C_\eta 2^{-3i/2}V_i .       \tag{3}
$$
第二式用[近腿 (1)](nearleg.md)，如[单端比较 (5)](kernelvisit.md)中沿 $2^{3n/2}g(2^n)$ 的历史纪录端送至无穷，但不将 $V_i$ 换成 $v_i$。第一式要把带分母的接合数换成不同点指标。给出直接的单流证明。

在有限自由盒中先指定三个不同点 $x,y,z$，与两外端 $0,b$ 不同。按第一次访问的次序在这三个点各取一枚接合。沿链将第一至第二切口间、第三切口至 $b$ 间的箭头反转，保留段内无向配对。在各切口拆开一对，接成同号两枚外腿。将 $b$ 处外腿反号。若中间点是 $z$，则输出物理源为 $0+b+2z-2x-2y$。即使重访也只改指定接合及相应段的方向。

给底边的全部副本统一编号，边权为 $(\beta_\chi/2)^m/m!$，每个副本的方向另行求和。输入在切口有 $d$ 对，配对权 $1/d!$，输出有 $d+1$ 对，故质量比为 $d+1$。固定次序及标签，沿输出的四条指定开段可恢复输入，若不预先规定两枚新腿的先后也只付固定倍数。按[有源重数矩](twotrail.md#单点次数与访问概率)，输出源下三个切口的这些因子乘积期望一致有界，因总正荷为四、度数至多六。由共轭对称，三点同访的概率至多
$$
 C\sum_{\rm 排列}
    C_{\rm box}(2x+2y-2z-0-b)/G^{\rm box}_{0b},                      \tag{4}
$$
其中 $C_{\rm box}$ 是自由盒归一化整数荷矩。这一反转直接用于不同点，不要求给定访问后度数仍服从原律。

取 $r=2^i$。三个点在 $S_i$ 内，直径至多 $r/64$、互距至少 $l=2^e\ge1$ 时，有
$$
 \mathbb E I_xI_yI_z
     \le C_\eta l^{-9/2}(r/l)^{3\eta}V_i^3 .                        \tag{5}
$$
确实，可在左边先只读固定步数，局部收敛后增加步数。右边在 (4) 中先取自由盒极限，再沿上述纪录 $b=2^ne_1$ 送至无穷，用[三标记 (7)](threemark.md)及[近腿估计的应用](kernelgain.md#允许削弱的三次矩)，其中 $X_{|b|}/|b|^3\lesssim G(b)$，$X_t=\sum_{Q_t}G$。具体地，除去 $G(b)$ 后，一个荷二二点至多付 $C l^{-3}(r/l)^{2\eta}V_i^2$，其余的近腿读数或荷二平方根至多付 $C l^{-3/2}(r/l)^\eta V_i$。

为避免对重合标记套用 (5)，把 $S_i$ 按边长 $s$ 的半开格盒 $B$ 分割，置 $N_B=\sum_{B\cap S_i}I_x$ 和 $F(s)=\sum_B\mathbb E N_B^3$。取充分大固定二次幂 $M$，用 $s=M^h\le r/64$。每个盒内对访问点有放回均匀抽三点。若某对距离小于 $l=s/M$ 的概率至少一半，则有一个子盒至少占 $1/162$，用三对并集界及每个子盒至多接触 $27$ 个含自身的子盒即可。否则 $N_B^3$ 至多为盒内分离三元组数的两倍。空盒直接跳过。由 (5) 得
$$
 F(s)\le 162^3 F(s/M)+C_{\eta,M}r^3 s^{3/2}(r/s)^{3\eta}V_i^3 .
$$
取 $M^{3/2-3\eta}>162^3$，由 $F(1)\le C r^3$ 和 $V_i\ge r^{-\eta}\sqrt{k(1)}$，迭代到最大可用 $s$ 得 $F(s)\le C_\eta r^{9/2}V_i^3$。此时只余有界多个盒，对其和用三角不等式即得 (3)，有界 $r$ 另行吸收。

## 尾平凡如何用于条件均值

由 (3) 在各壳上用 $P$ 的上界，再用 $L^3$ 三角不等式，
$$
 \|D_R\|_3\le 1+C_\eta\sum_{i\le\lfloor\log_2 R\rfloor}V_i^2
   \lesssim 1+\sum_{i\le\lfloor\log_2 R\rfloor}v_i^2
   \lesssim\mathcal K_R\asymp\mathcal P_R .
$$
其中先把最大值平方放大为几何卷积，后按一范数壳从下比较荷二和，最后用[单端比较 (1)](kernelvisit.md)。固定 $\eta=1/4$ 即可，最终常数只依赖模型。[普通单端泡图](ordinarybubble.md)和[严格反射](strictreflection.md)给 $\mathcal P_R\gtrsim\log(2+\sum_{Q_R}G^2)\to\infty$。

在单端配对图上，[唯一无穷根线](../embedding/association/aligned.md#恢复颜色与振幅)给出除根射线外全部轨道为有限圈。两份具有此性质的构型若只差有限多边及有限个点的配对，其根射线去掉有限前缀后相同。事实上，射线最后一次离开改动区后的无穷段在另一构型中也只能属于唯一根线。故对每个固定内盒，给定盒外数据独立重抽两次盒内数据，两次所得 $D_R$ 之差几乎必然在全部 $R$ 上有界，随机界可以依赖重抽结果。

令 $Z_R=D_R/\mathcal P_R$，$\mathcal F_m$ 是 $Q_m$ 外部数据生成的代数，可将涉及内盒的边及邻点配对一并放到内部。两次重抽所得 $Z_R$ 之差几乎处处趋零，且有一致三次矩，故在 $L^2$ 中趋零。用条件独立得到
$$
              \|Z_R-\mathbb E[Z_R\mid\mathcal F_m]\|_2\to0
                   \qquad(m\ \text{固定}).
$$
给定任意有界随机变量 $Y$，因此
$$
 \limsup_R|\mathbb E[(Y-\mathbb EY)Z_R]|
       \le C\|\mathbb E[Y\mid\mathcal F_m]-\mathbb EY\|_2 .
$$
由[含配对的单源尾平凡 (1)](../embedding/association/source-tail.md)和逆鞅收敛，右边在 $m\to\infty$ 时消失。又 $\mathbb E Z_R=1$，故有 (1)，对 $L^{3/2}$ 测试用截断和一致三次矩。

若 $\limsup_j Z_{R_j}<1$ 有正概率，就存在固定 $\epsilon>0$ 及正概率事件使该上极限至多 $1-\epsilon$。在此事件上 $(Z_{R_j}-1+\epsilon)_+$ 趋零且一致可积，与 (1) 矛盾。对下极限用 $(1+\epsilon-Z_{R_j})_+$ 同理。单调性给 $D_\infty=\infty$。

进一步，对每个预定列可选确定子列 $S_j$，使 $m^{-1}\sum_{j=1}^m Z_{S_j}\to1$ 在 $L^2$ 及几乎处处成立。由 (1) 递归选到与前 $j-1$ 项的协方差绝对值均小于 $2^{-j}$，故平均的方差为 $O(1/m)$。在 $m=l^2$ 上求和用 Borel–Cantelli，再用非负项部分和的单调性夹逼即可。

临界性用于轴端纪录的存在、近腿估计、单端及尾部输入和 $\mathcal P_R$ 发散。这里控制的是给定一条链后的均值。二者实际相遇次数的二阶矩还需要估计 $\sum_{x,y\in Q_R}(\mathbb E I_x I_y)^2$。文中的三次矩不能直接把这个量控制在 $\mathcal K_R^2$，也未证明全尺度普通平方泡图比较。
