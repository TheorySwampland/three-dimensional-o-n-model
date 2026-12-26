# 单条路与闭圈共用时间表的角流平方

**研究推导，待复核。** 在[连续分色](simplex.md)里，两个不交块的乘积给出两枚测试腿分别通向场腿的权。以下把其中的一根横轴保留成真自旋，把其余维数中的每条轨迹各给一张时间表。由同一张表可以对应闭圈，也可以对应许多不同的场端开路。两枚腿的权等于从**不同**表各取一次响应。补齐对角项作平方后，角响应的上界只须估计一条路的时间表。对三维柱，凡两端可以在已访点中用至多 $c\log n$ 步接回的路，均给出幂次小量，不要求原路短或已访点少。

## 角流中的差

有限连通铁磁球面图，$N\ge3$，场 $h_i>0$ 沿 $T$，取两根横轴 $Y,Z$。记
$$
 K_{ij}=\mu(Y_iY_j),\quad m_i=\mu T_i,\quad
 M_{ij}=\mu(T_iT_j-Y_iY_j),\quad
 A_{ij}=J_{ij}(f_i-f_j),\qquad G=AY .
$$
这里 $f$ 是任意实表。给定整张 $Y=y$，其余 $q=N-1$ 根轴在每点的平方半径为 $1-y_i^2$。写
$$
             M(y)_{ij}=\mu(T_iT_j-Z_iZ_j\mid Y=y).
$$
在 $T,Y$ 平面用[角流平方 (3)](angular.md#固定表的证明)，减去 $Z,Y$ 平面的同一式。第二次转动没有场项，两次的边作用导数分别为 $T^{\mathsf T}G, Z^{\mathsf T}G$。于是
$$
 \sum_{i<j}h_i h_j K_{ij}(f_i-f_j)^2
       =\sum_{i<j} J_{ij} M_{ij}(f_i-f_j)^2
                       -\mathbb E[G^{\mathsf T}M(Y)G].              \tag{1}
$$
虽有 $0\le M_{ij}\le m_i m_j$，不能据逐项符号删去末项。

## 一条轨迹的表

令 $B_{ij}=J_{ij}/2$，$\alpha=q/2$。从 $i$ 至 $j$ 的有限步行 $\pi$ 允许重访和零步。记 $k_v$ 为其顶点表中 $v$ 的次数，包括起点与终点，零步只计一次。对 $u\ge0$ 用测度
$$
  R_\pi(du)=\prod_{e\in\pi} B_e
         \prod_{v:k_v>0}\frac{u_v^{k_v-1}\,du_v}{(k_v-1)!}
         \prod_{v:k_v=0}\delta_0(du_v),\qquad
              R_{ij}=\sum_{\pi:i\to j} R_\pi .
$$
边按步数重复计，正次幂测度放在 $u_v>0$。写 $C$ 为所有有根定向闭步行的对应测度之和。每条长为 $l\ge2$ 的闭步行另除以 $l$，且只计出发点表，即不再计最后一次回到起点。定义
$$
 \lambda(du)=\alpha\!\left[C(du)+
                 \sum_i \int_0^\infty\!\delta_{s e_i}(du)\frac{ds}s\right]
                    +\frac14\sum_{ij}h_i h_j R_{ij}(du),
 \qquad
        \omega_i(u)=\frac{d(\frac12\sum_j h_j R_{ij})}{d\lambda}(u).
                                                                    \tag{2}
$$
各面的密度都可按相对内部 Lebesgue 测度读取。这些非负表满足
$\sum_i h_i\omega_i\le2$。闭圈、单点余量和开路共用同一分母。特别地，若只在 $i$ 有 $u_i>0$，
$\omega_i=2h_i u_i/(4\alpha+h_i^2u_i)$。

给定 $Y=y$，抽取其余 $q$ 轴的[实配对图](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)。在每点将 $1-y_i^2$ 按各次配对访问和一个余量分成参数为 $1,\ldots,1,\alpha$ 的 Dirichlet 份额，点间条件独立。对每条闭圈或开路把所占各份按点合成一张表 $u$，保留重数。另对每点余量反复独立取剩余部分的 $\operatorname{Beta}(1,\alpha)$ 比例作为新的一张单点表。全体表的集合记作 $\mathcal P$，求和中不同条目即使同值也算不同。于是
$$
 \boxed{\begin{aligned}
   \sum_{i<j}h_i h_j K_{ij}(f_i-f_j)^2
    ={}&\sum_{i<j}J_{ij}M_{ij}(f_i-f_j)^2\\
       &+\mathbb E\sum_{u\in\mathcal P}(\omega(u)^{\mathsf T}G)^2
        -\mathbb E\left(\sum_{u\in\mathcal P}
                                      \omega(u)^{\mathsf T}G\right)^2 .
 \end{aligned}}                                                       \tag{3}
$$
所有分量和在固定图上均有有限二阶矩。估计第二行的正项时可以把真自旋 $Y$ 再积分掉。若 $v(u)$ 是任意非负向量表，则
$$
 \mathbb E\sum_{u\in\mathcal P}(v(u)^{\mathsf T}G)^2
       =\int v(u)^{\mathsf T} A K^{1-u} A^{\mathsf T}v(u)
                     \frac{U_N(1-u)}{U_N(\mathbf1)}\,\lambda(du).     \tag{4}
$$
此处只取 $u_i<1$ 的表，$K^{1-u}$ 是保持原耦合及原场、各点平方半径改为 $1-u_i$ 后的真实 $N$ 维横核。$U_d$ 的定义见下。

## 按表抽取两次

对 $d$ 维球面图，记平方半径为 $r$ 时的配分为 $Z_d(r)$，单点先验是各自的球面概率，写
$$
       U_d(r)=Z_d(r)\prod_i\frac{r_i^{d/2-1}}{\Gamma(d/2)} .
$$
负半径时置零。在正对角阵 $D$ 足够大时，按各点平方半径作 Laplace 变换，实高斯积分给
$$
  \mathcal L U_d=\det(D-B)^{-d/2}
                \exp\left(\tfrac14 h^{\mathsf T}(D-B)^{-1}h\right).
                                                                    \tag{5}
$$
$R_{ij}$ 变换后正是 $(D-B)^{-1}_{ij}$，$C$ 对应
$\sum_{l\ge2}\operatorname{Tr}((D^{-1}B)^l)/l$。在 (5) 的图展开中，闭圈和场端开路分别给 $\alpha C$ 与 (2) 最后一项，这里取 $d=q$。闭圈的定向、根和周期计数同[闭圈的时间分配](../thermal/seed.md#有限图的全部主子式)。开路取两个方向、除以二，再因其顶点数多于步数一而多付一个 $1/2$。零步两场腿的阶乘也给同一系数。其余 $\prod_i D_{ii}^{-\alpha}$ 对应各点余量。可先给边副本及场腿编号再除去编号，或在 (5) 中按各条边和逐点场逐项比较。给定各点时间和后，各次访问和余量恰按所列 Dirichlet 律分配。

在这一展开中抽一个条目后，剩余配分权为 $U_q(r-u)$。抽有次序的两个不同条目后剩余配分权为 $U_q(r-u-v)$。闭圈、开路两种条目直接用指数级数的阶乘，即使两条路相同也如此。对于单点余量 $a$，反复分份后第一、第二阶的相应计数测度分别是
$$
 \alpha(1-s/a)^{\alpha-1}\frac{ds}s,\qquad
 \alpha^2(1-(s+t)/a)^{\alpha-1}\frac{ds\,dt}{st}
$$
在总和小于 $a$ 时取值。确实首份密度为 $\alpha(1-s/a)^{\alpha-1}/a$。在一阶式中分首份被取或未取两种情形，二阶式中分首份在两个位置之一或未取三种情形，代入上述密度积分即验证两式。递推在离零有正距离的测试上唯一，因为余量趋零，而可落在该测试支撑内的份数一致有界。最后用单调收敛。两式中的幂与原余量密度相乘恰把原总额换成扣除后的总额。

故给定 $Y=y$，写 $r_i=1-y_i^2$，一、二阶计数测度为
$$
       \lambda(du)\frac{U_q(r-u)}{U_q(r)},\qquad
       \lambda(du)\lambda(dv)\frac{U_q(r-u-v)}{U_q(r)} .
$$
取 $\omega_i(u)$ 和 $\omega_i(u)\omega_j(v)$ 的积分，分别得到
$\mu(T_i\mid Y=y)$ 和 $M(y)_{ij}$。由 (5) 可直接核对，乘回 $U_q(r)$ 再变换时，前者另乘 $(D-B)^{-1}h/2$ 的第 $i$ 项，后者另乘第 $i,j$ 项之积。后一变换中同一高斯的协方差由 $Z_iZ_j$ 消去。非负级数逐项反变换在正半径上成立。又 $\omega_i\le2/h_i$，从而二阶矩有限。对 (1) 补齐同表项即得 (3)。

给定一张抽出的表，把 $y$ 积回时，原来含 $U_q(r)$ 的边缘与分母相消。由逐点分解球面，$U_q(1-u-y^2)\prod_i dy_i/\sqrt\pi$ 积分为 $U_N(1-u)$，保留 $y_j y_k$ 则另乘对应横核。因此 (4) 成立，右侧允许为无穷大。此处若 $v$ 一般，可先对整张向量作截断后用非负被积函数的单调收敛。

## 能沿已访点短接的路

在[实际柱 (1)](angular.md#场和半径)上，仍记小场为 $w$，$D_*=|\text{截面}|/n$。取 $f$ 左端一右端零，只在中间三分之一变化，每步差不超过 $C/n$。记 $\mathcal B$ 为 $A$ 的非零行。令
$$
 d_u(i,j)=\text{在 }\{v:u_v>0\}\text{ 的诱导图内从 }i\text{ 至 }j
                                \text{ 的最短步数}.
$$
在 (2) 的 $\omega_i$ 分子中只保留 $d_u(i,j)\le l$ 的项，记所得响应为 $\omega^{\le l}_i$，其余为 $\omega^{>l}_i$。分母不变。存在常数 $c,\epsilon>0$，使 $l=\lfloor c\log n\rfloor$ 时
$$
 \boxed{\qquad
       \mathbb E\sum_{u\in\mathcal P}
                 ((\omega^{\le l}(u))^{\mathsf T}G)^2
                    \le C D_* n^{-\epsilon}.
       \qquad}                                                       \tag{6}
$$
此式对任意这类柱成立，只需小场为所定幂次，不要求中心异常。下面各个 $i$ 都在 $\mathcal B$，故离 $i$ 不超过 $l$ 步的 $h_j$ 都是 $w$。

先给一条分子中的路 $\pi:i\to j$ 选一条从 $j$ 回 $i$ 的最短路 $\eta$，只读 $u$ 的支撑和两端，遇多解按固定规则选。若 $i\ne j$，记 $a=|\eta|$，设
$$
       H(\pi,u)=
       \frac{k_i}{\prod_{e\in\eta} B_e}
                         \prod_{v\in\eta^\circ}\frac{k_v}{u_v},
$$
$\eta^\circ$ 只计内点。若 $i=j$，置 $H=1$。对固定 $i,j$，
$$
   \sum_{\pi:i\to j}\mathbf1_{\{d_u(i,j)\le l\}}
                  R_\pi(du)/H(\pi,u) \ \le\ \lambda(du)/\alpha .       \tag{7}
$$
确实，接回后得到一条定向闭步行，内部回路点各多一次访问，故密度比为 $\prod_{e\in\eta}B_e\prod_{v\in\eta^\circ}u_v/k_v$。返回段从支撑及两端可恢复。闭步行按 $i$ 选根而非任意点选根时，还要除以 $i$ 的访问数 $k_i$。这是对每个定长有根序列按循环移位平均，等周期的序列同样成立。若 $i=j$ 且原路非零步，闭步行少计末尾 $i$ 一次，连同按 $i$ 选根的修正，密度比变为 $1/u_i\ge1$。零步用单点余量测度。此处及 (7) 均在 $u_v<1$ 内。

按 $H\le w^{-1/2}$ 与否把 $\omega^{\le l}$ 分成 $v$ 和 $v'$。用 (7) 并数可能的端点，有
$$
        0\le v_i\le C(1+l)^3 w^{1/2},\qquad
        \mathbb E\sum_{u\in\mathcal P}v_i(u)
             \le\sum_{j:d(i,j)\le l}w K_{ij}\le C(1+l)^3 w .
$$
积分式由 (4) 的一阶计数测度和
$\int R_{ij}(du)U_N(1-u)/(2U_N(\mathbf1))=K_{ij}$ 得到。对每张余图，$K^{1-u}$ 逐项非负，且共同转动给出行和至多 $1/w$。又 $\|A\|_{\rm op}\le C/n$。故 (4) 对 $v$ 的上界为 $C D_*(1+l)^6 w^{1/2}$。

对 $v'$，先逐表用 $\sum_i h_i v'_i\le2$，再用 $|G_i|\le C/n$，得
$$
 \mathbb E\sum_{u\in\mathcal P}((v'(u))^{\mathsf T}G)^2
      \le\frac C{n^2}\sum_{i\in\mathcal B}
                    \mathbb E\sum_{u\in\mathcal P}v'_i(u)/w .
$$
每个 $i$ 的末项至多 $C_1^{1+l} w^{1/4}$。为证此界，按所有可能的 $\eta$ 求和，数目至多 $C^{1+l}$。给定 $\eta$，用
$\mathbf1_{\{H>w^{-1/2}\}}\le w^{1/4}\sqrt H$。剩下的是带两枚横腿 $Y_i,Y_j$ 的原 $N$ 维图中一条指定连接路的时间积分，整份测度的质量为 $K_{ij}$。若全图在 $v$ 的配对数为 $n_v$，给定配对图后，该路所分时间的条件律为
$\operatorname{Beta}(k_v,N/2+n_v-k_v)$，各点独立。这再次由 (5) 的路径展开得到。对 $k_v\ge1$，
$$
    \mathbb E\left[\sqrt{k_v/u_v}\ \middle|\ \text{配对图}\right]
      =\sqrt{k_v}\frac{\Gamma(k_v-1/2)}{\Gamma(k_v)}
             \frac{\Gamma(N/2+n_v)}{\Gamma(N/2+n_v-1/2)}
       \le C_N\sqrt{1+n_v}.
$$
对 $\sqrt{k_i}$ 也用此上界。固定 $\eta$ 后，所有这些因子可由
$C^{1+l}\exp(\sum_{v\in\eta}n_v)$ 代替，并去掉回路选择及访问限制。原两腿测度下该指数的积分至多 $C^{1+l}$，因为把这些点的每枚半边和场腿各乘 $e^{1/2}$，只增大相接的有界格边和小场，测试腿至多额外给 $e$。新配分与旧配分之比用作用的变化量逐构形估计，新的两点至多为一。这里取未归一的两腿权除以原普通配分，不除以 $K_{ij}$。因此所得界对相距至多 $l$ 的每个端点一致。取 $c$ 足够小，两部分都得 (6)。

## 留下的项

按[实际柱的选样](angular.md#场和半径)，若固定中心异常，(3) 左端至少为 $c_0 D_*/\log(2n)$。第一项用 $M_{ij}\le m_i m_j$ 和[整柱磁化](shell.md#整柱求和)为 $o(D_*/\log(2n))$。末项非正。因此 (6) 及三角不等式给出
$$
          \mathbb E\sum_{u\in\mathcal P}
                     ((\omega^{>l}(u))^{\mathsf T}G)^2
                         \ge c_1D_*/\log(2n).
$$
此条件不只删掉访问点少的路，也删掉两端重合或在已访点中可以短接的任意长路。它仍须结合 (3) 中整和平方的抵消，或另给长距离项的反向估计。
