# 树上的二次振幅有一致方差界

**研究推导，待复核。** 任意固定有限 $N\ge2$、任意两块非空分色、任意有限铁磁树，边强不设上界。对[沿两弧分解的二次测试](arc.md#有限图的三个误差)，矩阵逐项非负时，方差至多是旋转行和能量的固定倍数。证明先投影掉所有振幅的一次读数。两条路径不相交时，投影恰好消去沿连接段传递的常数项与二次球谐，只剩四次球谐。不对轴数取平衡也有这一性质。最后说明在三维最近邻图上需要控制哪项余量，以及为何一般图上逐点照搬树的上界会失败。

## 两个有限图条件

这里改用未乘窗的振幅。取任意有限零场铁磁单位球面图，$d+e=N$，两块 $A,B$ 维数分别为 $d,e$。写
$$
   q_i=|s_i^A|^2-d/N,\qquad
     \sigma^2=\mathbb E q_i^2,\qquad
     C_{ij}=\sigma^{-2}\mathbb E q_i q_j=H_2(i,j),
$$
其中 $H_2$ 为[二阶球谐传递系数](../plateau/site.md#单点无色圈时间的精确相关算子)。最后的等式由正交不变性及 $q_i$ 是二次球谐得到。置
$$
   K_{ij}=\frac2N
           \widehat{s_i^A\cdot s_j^A}\,
           \widehat{s_i^B\cdot s_j^B},\qquad
   F=q^{\mathsf T}Dq+l^{\mathsf T}q,\qquad p_i=\partial_iF,
$$
帽号为给定全部 $q$ 的平均，$D$ 实对称且逐项非负，$l$ 任意实列。$K$ 是[旋转核](metric.md#旋转核及行和)去掉位置权的形式。$K$ 逐项非负且半正定，后者由两张 Gram 矩阵的逐项积得到。取实权 $h_i>0$，能量写作
$$
             \mathcal E_h(F)=
                       \mathbb E\sum_{ij}K_{ij}\frac{h_j}{h_i}p_i^2 .
$$
它正是 $x_i=h_i(q_i+d/N)$ 的行和能量。用 $\Pi$ 表示到常数及全部 $q_i$ 的线性张成空间的二阶正交投影，置
$$
             W_{ij}=(I-\Pi)(q_i q_j).
$$

考虑如下两条条件，常数 $M<\infty,\ \varepsilon>0$ 均不随图的大小变化。
$$
 \begin{aligned}
   \mathbb E[W_{ij}W_{kl}]
               &\le M(C_{ik}C_{jl}+C_{il}C_{jk}),                  &&\tag{1}\\
   \mathbb E[K_{ij} Y^2]
               &\ge\varepsilon\,\mathbb E K_{ij}\,
                                      \operatorname{Var}Y           &&\tag{2}
 \end{aligned}
$$
其中 $Y$ 遍历 $q$ 的所有仿射函数。在任意满足两条的图上，
$$
   \boxed{\qquad
       \operatorname{Var}F
            \le\mathbb E[p^{\mathsf T}Kp]+2M\operatorname{tr}(D C D C)
            \le \left(1+\frac{M}{2\varepsilon\sigma^4}\right)
                        \mathcal E_h(F).
           \qquad}                                                 \tag{3}
$$
第一步只用 (1)，第二步只用 (2)。

确实对任意确定列 $v$，由旋转分部有
$$
      \operatorname{Cov}(v^{\mathsf T}q,F)=\mathbb E[v^{\mathsf T}Kp],
       \qquad \mathbb E K=\sigma^2 C.
$$
用 $K$ 的 Cauchy 估计，$\operatorname{Var}\Pi F\le \mathbb E[p^{\mathsf T}Kp]$。该项也不超过 $\mathcal E_h(F)$，只须逐对用加权算术平均上界。余下 $W$ 的协方差求和用 $D$ 逐项非负，即得第一步。再取 $s_i^2=(D C D)_{ii}$，按 (2) 有
$$
    \mathcal E_h(F)
        \ge 4\varepsilon\sigma^4\sum_{ij} C_{ij}\frac{h_j}{h_i}s_i^2
        \ge 4\varepsilon\sigma^4\sum_{ij} C_{ij}s_i s_j
        \ge 4\varepsilon\sigma^4\operatorname{tr}(D C D C).
$$
末步用 $D C D$ 半正定和 $C_{ij}\ge0$。

## 在树上投影掉一次读数

现在图是有限树，设每条边强严格正，最后可放宽。树上选任一点为根，沿边依次抽取，孩子条件于父亲的密度相对单球先验正比于边作用的指数。各次归一化与父亲方向无关，故给定某点的自旋时各枝独立。写 $u_e$ 为边 $e$ 上二阶球谐的传递系数，$0<u_e<1$。对一路 $P$ 写 $u_P=\prod_{e\in P}u_e$，空积为一。于是 $C_{ij}=u_{[i,j]}$。

令 $P=[i,j]$，$\mu_3=\mathbb E q_i^3$。对任一顶点 $k$，
$$
            \mathbb E[q_i q_j q_k]
                      =\mu_3 u_P u_{[k,P]} .
$$
这是在三条路相交的顶点条件化。按[树的平衡势](../arrival/tree.md#路径的平衡势)，有支在 $P$ 上的列 $w_P$，使
$$
     (C w_P)_k=u_{[k,P]},\qquad
     w_P^{\mathsf T}C w_Q=
       \begin{cases}
           u_{[P,Q]}, &P,Q\text{ 不相交},\\
           1+\displaystyle\sum_{e\in P\cap Q}\frac{1-u_e}{1+u_e},
                                  &P,Q\text{ 相交}.
       \end{cases}
$$
也可从起点单位质量开始，沿路每加入一条 $a\to b$ 的边 $e$ 时加 $(\delta_b-u_e\delta_a)/(1+u_e)$。故
$$
           \Pi(q_i q_j)
                =\sigma^2 u_P+\frac{\mu_3}{\sigma^2}u_P
                                                 w_P^{\mathsf T}q .
$$

若 $Q=[k,l]$ 与 $P$ 不相交，在短连路的两端条件化。给定 $P$ 上连路端点 $a$ 的自旋，两端 $q_i,q_j$ 的乘积条件均值为 $u_P q_a^2$；另一边同理。将 $q^2$ 在单球上写为
$$
     q^2=\sigma^2+\frac{\mu_3}{\sigma^2}q+Z_4 .
$$
$Z_4$ 是四次球谐，因为 $O(d)\times O(e)$ 不变的二次球谐只有 $q$ 这一维，奇次全消去。写 $\omega=\mathbb E Z_4^2$，$v_e$ 是四次传递，$v_P$ 为沿路乘积。于是
$$
      \mathbb E[W_{ij}W_{kl}]=\omega u_P u_Q v_{[P,Q]} .
$$
由 $0\le v_e\le u_e^2$ 即知 (1)，因为两种跨路配对都给 $u_P u_Q u_{[P,Q]}^2$。因此不相交时保留的是四次传递，投影恰消去常数与二次两项。

若两条路相交，写 $L=P\cap Q$，允许只有一个顶点。在 $L$ 的两端条件化，给出
$$
    \mathbb E[q_i q_j q_k q_l]
      =\frac{u_P u_Q}{u_L^2}
          \left(\sigma^4+\frac{\mu_3^2}{\sigma^2}u_L+\omega v_L\right).
$$
扣掉 $\Pi$ 的内积时，所扣非负，而 $u_P u_Q/u_L^2$ 就是两种跨路配对中沿 $L$ 的同端连接所得的一项。故 (1) 成立。所有推导允许位置重合，边强为零用连续性或分连通分量。一次读数的协方差在固定有限图上严格正定，因为振幅律有满支撑。

## 旋转核偏置一条路径

以下证明树上的 (2)。只需 $i,j$ 连通。以 $K_{ij}/\mathbb E K_{ij}$ 为密度。令 $P=[i,j]$。新振幅律有一个精确构造。

* 在 $P$ 上按相同的各条边强，用 $N+4$ 维铁磁链抽振幅，分块维数改为 $d+2,e+2$。仍从该平方振幅减 $d/N$ 得 $q$。
* 在路径各处挂着的支树仍按原来的条件振幅律抽取，给定路径振幅后相互独立。

确实写 $r_i=q_i+d/N$，$F_p(t)$ 为单位 $p$ 维球面一根实轴在场 $t$ 下的配分，归一使 $F_p(0)=1$。边的角配分是
$$
       F_d(J\sqrt{r_i r_j})\,
                       F_e(J\sqrt{(1-r_i)(1-r_j)}).
$$
给定振幅的角二点在每块中等于相应两端半径乘积再乘沿路各边的 $F'_p/F_p$。由单点矩级数，$F'_p(t)=t F_{p+2}(t)/p$，一维同样。故偏置以后，路上每条边的配分中两个维数各升二，每个路上顶点多出 $r_i(1-r_i)$，把单点 Beta 参数都升一。由于支树积分成与附着点无关的常数，这正给所列构造。$i=j$ 时只用对角项即可。

### 两条链的线性方差

写 $u(J)=H_2^{(N)}(J)$，$\widetilde u(J)=H_2^{(N+4)}(J)$，只在单边计算。随着 $J$ 变化，
$$
      \widetilde u(J)\asymp_N u(J),\qquad
                   1-\widetilde u(J)\asymp_N 1-u(J).
$$
确实两个维数下的系数在严格正有限处都连续且严格介于零和一。在 $J\to0$ 时按角差余弦 $t$ 展开，$H_2=(N\langle t^2\rangle_J-1)/(N-1)$，首项为 $J^2/[N(N+2)]$。在 $J\to\infty$ 时，$\langle1-t^2\rangle_J$ 与 $1/J$ 同阶，用密度 $e^{Jt}(1-t^2)^{(N-3)/2}$ 在 $t\ge0$ 令 $w=J(1-t)$ 即得，$t<0$ 的积分为低阶。两份维数各用一次。

链上任给一列 $u_j\in[0,1)$，自 $0$ 至 $m$，第 $j$ 条边连接 $j-1,j$。以沿路乘积为核的矩阵写 $C_P$。它的逆二次型为
$$
 \begin{aligned}
     b^{\mathsf T} C_P^{-1}b
      &= b_0^2+\sum_{j=1}^m\frac{(b_j-u_j b_{j-1})^2}{1-u_j^2}\\
      &= \tfrac12(b_0^2+b_m^2)
       +\sum_{j=1}^m
           \left[
             \frac{u_j}{1-u_j^2}(b_j-b_{j-1})^2+
                \frac{1-u_j}{2(1+u_j)}(b_j^2+b_{j-1}^2)
           \right].
 \end{aligned}
$$
第一行可由逐边递推一列方差一、独立增量方差 $1-u_j^2$ 的高斯变量验证，第二行展开。故以 $\widetilde u$ 替换 $u$ 后，两份逆二次型逐项可比，常数不随链长变化。取逆再乘上相应单点振幅方差，就得到两条链上所有线性读数的方差双向可比。

### 把支树放回

在原律与偏置律下，给定 $P$ 上的振幅后，任一仿射读数 $Y$ 的条件均值是同一份 $q|_P$ 的仿射函数。这由沿支树传播的二次球谐得到。条件方差是各支树贡献之和，每一项为其附着点振幅 $r$ 的非负二次以下多项式。确实对支树内任两点，先在它们到附着点的两条路首次会合处计算 $\mathbb E[q_iq_j]$，得到常数乘会合点的 $q^2$。再沿余下路用 $q^2$ 的三项分解，减条件均值乘积即可。此计算只要求给定附着点振幅，因为同时旋转各块能把给定振幅的单点方向互相变换。

两种律下的附着点边缘分别为参数 $(d/2,e/2)$ 及 $(d/2+1,e/2+1)$ 的 Beta 律。对 $[0,1]$ 上非负的二次以下多项式，两份积分双向可比。这两种绝对值积分是同一有限维空间上的范数。逐支树相加，再用条件均值的方差比较，得到任意 $Y$ 在两份律下方差双向可比。对偏置律用二次矩大于等于方差，证明 (2)。与 (1) 合并，树上 (3) 的常数只须依赖 $N$。

## 一个长圈破坏逐对的上界

一般图甚至在只有一枚长圈时也不能逐对使用 (1)。取 $2m+2$ 个点组成单圈，$m\ge2$，所有边强为 $J>0$，按环序从零编号。选
$$
               i=0,\quad j=1,\quad k=m+1,\quad l=m+2 .
$$
当 $J\downarrow0$ 时，(1) 的两种二点乘积都是 $O(J^{4m})$，而
$$
           \mathbb E[W_{ij}W_{kl}]
               = N^{-(2m-2)}\operatorname{tr}(U^4)\,J^{2m+2}
                              +O(J^{2m+3}),\qquad
         U=\mathbb E_{\rm 单球}[q\,s s^{\mathsf T}]\ne0 .          \tag{4}
$$

为证，对各条边用独立变量展开。$q$ 对反号不变，故边幂在每点的和必须为偶数，单圈上各边幂奇偶性全同。两点距离为 $b$ 时，二点沿任一路至少付 $2b$ 次，或整圈各付一次，两者至少均为 $2b$。对 $\operatorname{Cov}(q_i q_j,q_k q_l)$，若四点未在同一个支撑连通分量中，出现孤立的单枚 $q$ 时积分为零；只出现两个点对时，若恰按所列两对分开则由独立性协方差为零，跨配时两对至少共付 $4m$ 次。这里可以先把展开支撑外的耦合全置零，保留配分分母。四点连通且各幂为偶时，至少使用 $m+2$ 条边，每条二次。而整圈各用一次的项没有非空真子集满足奇偶性，故配分分母及均值乘积都不影响它。按环序逐点积分，四个点各给矩阵 $U$，其余各给 $I/N$，得到 (4) 的首项。$U$ 与 $A$ 块投影的内积为 $\mathbb E q^2>0$。

扣掉一次读数的投影不改首项。确实若 $b_a$ 为 $a$ 到 $\{i,j\}$ 的距离，则
$\mathbb E[q_i q_j q_a]=O(J^{2+2b_a})$，因为偶幂支撑至少需连接三点，含重合时仍须连接 $i,j$，而 $2+2b_a\le2m+2$。另一对同理。$C^{-1}_{ab}=O(J^{2\,\operatorname{dist}(a,b)})$，由 $C=I+O(J^2)$ 的逆级数及距离三角不等式。两投影的内积因此是 $O(J^{2m+4})$。这证明 (4)，它只否定逐项式，尚未否定按同一非负矩阵 $D$ 的两份权求和以后的方差上界。

## 三维最近邻只需加权的投影余项

取[多尺度二次测试](arc.md#在牛顿平台上只取多尺度二次型)的三维最近邻球面、固定有限 $N\ge3$、偶周期磁化率端点 $\beta_*$、W 和纯牛顿可积二荷纪录。无需取多层平均，只用一档 $s$ 的 $F_s$。在本页未乘窗的 $q$ 上，
$$
  D_{ij}=\frac{s}{2 C_\eta(\alpha m_R)^2}
                \int u(x)\eta_{s,x}(i/R)\eta_{s,x}(j/R)\,dx,
               \qquad C_\eta=G(\eta,\eta) .
$$
则先取偶周期热力学、格距极限，再送 $s\downarrow0$ 时有
$$
 \boxed{\begin{aligned}
   \lim_{s\downarrow0}\limsup_R
          \left|\,\|(I-\Pi)F_s\|_2^2
                -\frac{N a^2}2\iint u(x)u(y)G(x,y)^2\,dx\,dy
          \right|&=0,\\
   \limsup_R\operatorname{tr}(D C D C)&\lesssim s ,
                 \qquad a=\frac{de}{N^2}.
 \end{aligned}}                                                      \tag{5}
$$
对有限图投影不要求热力学极限存在，第一行的最内层可取体积上极限。

确实 $\mathbb E[p^{\mathsf T}Kp]$ 是各跨块平面共同旋转导数的二阶矩和乘 $1/(2N)$，因为转动 $a,b$ 时 $q_i$ 的导数是 $2s_i^a s_i^b$。对转角，$F_s$ 为次数至多四的三角多项式，故导数是九个固定转角下的值的确定线性组合，系数和为零，见[单轴四次测试](../replica/hessian.md#牛顿平台上四次函数的能量趋零)。在这些转角下，$F_s$ 的中心化极限在 $s\downarrow0$ 时都趋于同一个 $a\sum_p P_p(u)$，因为后者在转色下不变。因此 $\operatorname{Var}\Pi F_s\to0$，这一步投影容许使用所有位置依赖于格距的系数。总方差的极限由[局部平方](../coloring/square.md#高斯局部平方的误差)给出。

迹项按两份 $D$ 展开，格距极限是常数乘
$$
        s^2\iint u(x)u(y)
         \left[\operatorname{Cov}
               \big(D_*(\eta_{s,x}),D_*(\eta_{s,y})\big)\right]^2
                                                        dx\,dy ,
$$
此处 $D_*=(1-d/N)\sum_{p\in A}P_p-(d/N)\sum_{p\in B}P_p$。固定 $s$ 时极限可过积分，同[固定窗的联合矩](arc.md#两次梯度与跨块标记)。方括号至多 $C(s+|x-y|)^{-2}$，故得 (5) 第二行。

于是若在这些二次测试上有
$$
        \|(I-\Pi)F_s\|_2^2
             \le M_s\,\operatorname{tr}(D C D C)+o_R(1),
                              \qquad M_s=o(s^{-1}),
$$
就可排除该平台，不需要 (2)。长圈例提示在有圈图中若仍用 (1) 的形式，须处理四个点位于同一枚长圈、两对各自相近的贡献。
