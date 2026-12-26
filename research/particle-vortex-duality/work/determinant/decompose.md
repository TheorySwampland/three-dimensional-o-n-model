# 正留数下任意带号测度的二次极限

**研究推导，待复核。** 续[多点二次极限](../dilution/residue.md)与[整表费用的连续性](../localcost/measure.md)。允许任意符号、任意内部浓度和相互抵消的偶极，甚至可以是非中性的单团。先对整个表按自己的最优值归一。[互离团的单独归一](interaction.md)再给每个团各扣一份时留下的常数。

## 归一和结论

取原 GG 连续齐次磁代价 $A=A(t,\cdot)$，固定物理质量平方平移 $t$。设 $W=w_{t+}>0$。记
$$
       C=e^2/(4\pi^2),\qquad
       \beta_0=(2C)^{-1},\quad\beta=(2CW)^{-1},\qquad
       A_T(v)=T^4 A(T^{-2}v)=\beta_0|v|^2+J_T(v).
$$
本页 $T$ 是放大因子，不是热参数。以 $\nu$ 表紧支实 Radon 测度，令
$$
 \begin{aligned}
     U_\nu(x)&=\int\frac{x-y}{4\pi|x-y|^3}\,d\nu(y),\\
     \mathcal F_{T,\nu}(U_\nu+w)
       &=\beta_0\|w\|_2^2+
            \int[J_T(U_\nu+w)-J_T(U_\nu)]\,dx ,
                   \qquad w\in L^2,\quad\operatorname{div}w=0,\\
     c_{T,\nu}&=\min\mathcal F_{T,\nu},\qquad
     \mathcal G_{T,\nu}=\mathcal F_{T,\nu}-c_{T,\nu}.
 \end{aligned}
$$
其它分布费用无穷。$U_\nu$ 无须平方可积。若它平方可积，则 $\mathcal G_{T,\nu}(v)$ 正是 $\int A_T(v)$ 在 $\operatorname{div}v=\nu$ 下减去最小值。

设 $T\to\infty$，$\nu_T$ 的支撑在共同紧集中，总变差有界，且弱星趋于 $\nu$。则在强缓增分布空间，有共同紧性及变分收敛
$$
 \boxed{\quad
     \mathcal G_{T,\nu_T}(v)
                    \ \xrightarrow{\ \Gamma\ }\
          \begin{cases}
           \beta\|v-U_\nu\|_2^2,&v-U_\nu\in L^2,\
                                      \operatorname{div}v=\nu,\\
           +\infty,&\text{其它}.
          \end{cases}
      \quad}                                                        \tag{1}
$$
两端可以同时减去 $v(F)$，$F$ 为任意实 Schwartz 一形式。若一份可行列 $v_T$ 满足
$\mathcal G_{T,\nu_T}(v_T)-v_T(F)$ 距最小值趋零，则
$$
 \begin{aligned}
    v_T&\longrightarrow U_\nu+C W P_{\rm tr}F,\\
    \sup_v[v(F)-\mathcal G_{T,\nu_T}(v)]
           &\longrightarrow U_\nu(F)+\tfrac12 C W\|P_{\rm tr}F\|_2^2,
 \end{aligned}                                                      \tag{2}
$$
$P_{\rm tr}$ 为二阶空间的无散正交投影。若 $\nu_T$ 在每次放大中都是有任意有限面积增长常数的中性表，取[真实磁点阵](../current/transport.md#结论)，将 $y$ 坐标放大到 $Ty$，压强速度从 $L^3$ 改为 $L^3/T$，则 (1) 正是先取每个固定 $T$ 的原格极限、再送 $T$ 的自身归一大偏差率。对任何已有[同一整表费用](../localcost/measure.md#费用)作固定 $T$ 极限的实现也一样。这里的共同紧性指减掉最优值后的费用，不对未归一配分作界。

## 固定放大因子

由[恒源二次项](../guard/equality.md#结论)及[共轭的全域梯度界](../guard/physical.md#平行四边形)，
$$
 \begin{gathered}
   \beta_0|v|^2\le A_T(v)\le\beta |v|^2,\qquad
          \operatorname{Lip}(\nabla A_T)\le2\beta,\\
   A_T(v)\to\beta|v|^2,\qquad \nabla A_T(v)\to2\beta v
                                   \quad\text{局部一致}.            \tag{3}
 \end{gathered}
$$
梯度收敛可用凸差商夹逼。对固定 $T$，由[大密度的斜率](../localcost/growth.md#结论)，
$$
        |\nabla J_T(v)|\le K_T\min(|v|,1+\sqrt{|v|}).
$$
$U_\nu$ 由[平方反比卷积估计 (3)](../localcost/measure.md#coulomb-场和紧支化)全空间一致弱 $L^{3/2}$，即 $|\{|U_\nu|>b\}|\le K b^{-3/2}$。无须中性。支撑球的固定扩大以外改用 $K|x|^{-2}$。故 $\nabla J_T(U_\nu)\in L^2$，梯度 Lipschitz 即给出 $\mathcal F$ 中差值的绝对收敛。将其视为 $w$ 的函数，它凸且连续可微，导数在无散方向上的代表元是
$$
                     \nabla A_T(U_\nu+w)-2\beta_0 U_\nu \in L^2.
                                                                    \tag{4}
$$
在支撑球的固定扩大内，积分差的绝对值至多 $K_T(1+\|w\|_2+\|w\|_2^{3/2})$。在球外用 $J_T\ge0$，余下负部由 $U_\nu$ 的尾部平方和控制。故 $\mathcal F$ 有正二次下界减常数，存在极小场。

这些结论也可从光滑卷积近似源传递。具体地，$\nu_j\to\nu$ 弱星，支撑及总变差有共同界时，$U_{\nu_j}\to U_\nu$ 于局部 $L^1$，用平方反比核的一次积分截断即可。以同一 $w$ 读数时，$\mathcal F_{T,\nu_j}-\mathcal F_{T,\nu}$ 在有界二阶范数球上一致趋零。确实将积分差写为沿 $s w$ 的导数积分，$0\le s\le1$。两份 $\nabla J_T(U+s w)$ 的差在每个有界球内依测度趋零，由 Lipschitz 界可知。其平方受
$$
          K_T(1+|U_\nu|+|U_{\nu_j}|+|w|)
$$
控制，一致可积，故在球内依二阶范数趋零。球外直接以 $K|x|^{-2}$ 控制梯度差，再用 Cauchy 即可。由固定 $T$ 的共同强制性，极小值收敛，极小场的任何弱极限给出一份极小场。以上各步未假定 $\nu(\mathbb R^3)=0$。

## 选择一个具有统一界的极小场

存在极小场 $m=m_{T,\nu}$ 满足下列估计，$K$ 对全部 $T$ 一致，允许依赖总变差共同上界，
$$
 \boxed{\begin{aligned}
      |\{|m|>s\}|&\le K s^{-3/2},\\
      \int_{B_r(x)} |m|^2&\le K/r
           \quad\text{若 } B_{3r}(x)\cap\operatorname{supp}\nu=\varnothing,\\
       \operatorname{curl} h&=0,\qquad h=\nabla A_T(m),\qquad
              \beta_0 |m|\le |h|\le 2\beta |m|.
 \end{aligned}}                                                       \tag{5}
$$
最后一行对所有极小场都由 (4) 及 (3) 成立，使用 $h\cdot m\ge A_T(m)$。旋度按分布读，$U_\nu$ 是梯度。

先设 $\nu$ 有紧支光滑密度。此时 $U_\nu,m,h\in L^2$，写 $h=-\nabla\phi$，$\phi\in L^6$，由全空间梯度闭包和 Sobolev 得到。将 $\phi$ 截在 $[-k,k]$ 作散度方程的测试函数，得
$$
     \int_{|\phi|<k}|m|^2
       \le\beta_0^{-1}\int_{|\phi|<k} m\cdot h
       \le\beta_0^{-1} k\|\nu\|_{\rm TV}.
$$
测试属于齐次一阶二次 Sobolev 空间，由光滑密度与平方场可直接逼近。对同一截断函数用 Sobolev 不等式，梯度平方积分至多 $Kk$，故
$$
       |\{|\phi|\ge k\}|\le K k^{-3},\qquad
       |\{|m|>s\}|\le K(k^{-3}+ks^{-2}).
$$
取 $k=\sqrt s$。第二个估计只需在不遇源的 $2r$ 球中，以 $\eta^2\phi$ 作测试，$\eta$ 是内球为一、支在 $2r$ 球的光滑切口，$|\nabla\eta|\le K/r$。得
$$
    \beta_0\int\eta^2 |m|^2
      \le 2\int |\eta m|\,|\phi|\,|\nabla\eta|,
        \qquad
    \int_{B_{2r}}|\phi|^2\le K r.
$$
后一式由势的弱三次界按层积分。得 (5)。

一般源取总变差不增的光滑卷积，固定 $T$ 后按上一节取一份极小聚点。第一行的界可用等价形式 $\int_E |m|\le K|E|^{1/3}$ 传递，先对有界可测集用 $U_{\nu_j}$ 的局部一次收敛和无散修正项的弱收敛。第二行只需从充分细的卷积后在 $2r$ 球中做上述检验，按下半连续性传递。此步骤没有把一般奇异测度直接作用于不连续的 Sobolev 代表。

取 $\nu_T$ 对应的这些极小场 $m_T$。由 (5)，各紧集上任取 $1<p<3/2$ 有一致 $L^p$ 界。且 $h_T-2\beta m_T\to0$ 于局部 $L^1$。确实 $|m_T|\le B$ 时用 (3)，其余部一次积分至多 $K B^{-1/2}$。任何弱极限 $m_*$ 都满足
$$
            \operatorname{div}m_*=\nu,\qquad
            \operatorname{curl}m_*=0.
$$
$m_*-U_\nu$ 因此调和，又是弱 $L^{3/2}$ 场，其在半径 $r$ 球上的平均至多 $K/r^2$，送 $r\to\infty$ 可知为零。由弱三半次界在大球外结合 Schwartz 窗的共同快降，在球内用有界窗集的预紧性，得到
$$
                   m_T\longrightarrow U_\nu
                                  \quad\text{于强缓增分布}.          \tag{6}
$$

## 无散偏差

对 $v=m_T+u$，$\operatorname{div}u=0$ 且 $u\in L^2$，由 (4) 的极小性，
$$
 \begin{aligned}
      \mathcal G_{T,\nu_T}(v)
          &=\int B_T(m_T,u),\\
      B_T(z,u)&=A_T(z+u)-A_T(z)-\nabla A_T(z)\cdot u,\\
      0\le B_T(z,u)&\le \beta |u|^2,\qquad
      B_T(z,u)\ge c |u|^2-K |z|^2 .
 \end{aligned}                                                       \tag{7}
$$
最后两式由 (3) 和 Young 给出。积分中的单项可能不可积，(7) 是从 $\mathcal F$ 的有限增量和平方可积的 (4) 逐点合并得到。

取固定 $K_0$ 使 $|u|>K_0 |z|$ 时 $B_T(z,u)\ge c' |u|^2$。因此每个有限费用的 $u$ 都是两份场之和，第一份的二阶范数至多 $K\sqrt{\mathcal G_{T,\nu_T}}$，第二份的模被 $K_0|m_T|$ 控制。由 (5)，
$$
                 |v(F)|\le K_F\big(1+\sqrt{\mathcal G_{T,\nu_T}(v)}\big).
$$
于是有界倾斜费用列仍有有界未倾斜费用，在每个有界球上一次积分一致绝对连续，又在无穷远只需用同一快速衰减检验。按 (6) 的紧性证明加上弱二阶球的紧性，知其在强缓增分布中相对紧。

若 $v_T\to v$ 且费用有界，置 $u_T=v_T-m_T$。任取紧支光滑向量测试 $z$，不要求无散。以 $z$ 为支撑平面的基点，
$$
 \mathcal G_{T,\nu_T}(v_T)
       \ge \int\left\{
            B_T(m_T,z)+
               [\nabla A_T(m_T+z)-h_T]\cdot(u_T-z)\right\}.
$$
常数项和一次项系数分别以 $\beta|z|^2$ 和 $2\beta|z|$ 控制，依测度趋于 $\beta|z|^2$ 和 $2\beta z$，由 (3) 及 (5) 即得。$u_T$ 的局部一次积分一致绝对连续，可先换成极限系数。因此
$$
     \liminf_T\mathcal G_{T,\nu_T}(v_T)
             \ge 2\beta(v-U_\nu)(z)-\beta\|z\|_2^2 .
$$
取上确界得 (1) 的下界，散度由分布收敛给出。反之取 $v_T=m_T+u$，$u$ 为固定平方可积无散向量。由 (7)，紧区按依测度收敛与同一可积控制，再用 $u$ 的平方尾，得费用趋于 $\beta\|u\|_2^2$。这给出恢复列并证明 (1)、(2)。

## 回到第一重坐标

设分布源在第一重坐标为 $(x\mapsto Tx)_\#\nu_T$，场 $V(y)=T^{-2}v(y/T)$。相应 Coulomb 场也是 $T^{-2}U_{\nu_T}(y/T)$。在[整表定标公式 (1)](../localcost/measure.md#费用)的中性情形，分别取 $V$ 和该 Coulomb 场作差，再乘 $T$，恰为本页 $\mathcal F_{T,\nu_T}(v)$。先作该差后无穷处不再需要三半次扣除的独立可积性。若源为平方可积梯度的散度，也可直接沿原始密度积分变换变量。归一时，所有与 $v$ 无关的减项均消去。

在固定 $T$ 已有速度 $L^3$ 的归一场大偏差时，改读
$$
                 Y(F)=\frac{1}{T L^3}J_N(F(\,\cdot\,/(TL)))
$$
即得速度 $L^3/T$ 和函数 $\mathcal G_{T,\nu_T}$。对开集用 (1) 的恢复列，对闭集用 (7) 的紧性和下极限，得到所称顺次的大偏差。若原固定 $T$ 还给实倾斜式，则两次极限给 (2) 的压强及其倾斜后的二次率。小密度与格距的任意同时变化需要另证。
