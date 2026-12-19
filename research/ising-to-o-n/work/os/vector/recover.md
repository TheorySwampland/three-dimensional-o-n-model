# 单轴平方记录与线性长波

固定三维零场最近邻单位球面铁磁，$0<\beta<\infty$，平移遍历态 $\nu$ 的磁化为 $me$，其中 $m>0$，$|e|=1$。对每一单位轴 $v$，置
$$
 V_i=v\cdot s_i,\qquad q_i=V_i^2,\qquad
 \mathcal Q_v=\sigma(q_i:i\in\mathbb Z^3).
$$
记 $Z_R(F)=R^{-5/2}\sum_{x\in Q_R}(F\circ\tau_x-\nu F)$。下列恢复使用**全格**记录，不限制为同一个盒中的观测。

## 定理

对 $N\ge4$、$c=v\cdot e>0$，
$$
 \boxed{\quad
  \nu\operatorname{Var}(Z_R(V_0)\mid\mathcal Q_v)\longrightarrow0 .
 \quad}                                                               \tag{1}
$$
恢复函数可以取为对所有 $v$ 通用的同一个递增泛函。令 $M_i(q)$ 是耦合 $\beta\sqrt{q_iq_j}$ 的 Ising 正边界无限态在 $i$ 的磁化乘 $\sqrt{q_i}$。则
$$
 \nu(V_i\mid\mathcal Q_v)=M_i(q),\qquad
 Z_R(V_0)-Z_R(M_0(q))\longrightarrow0\quad\text{于 }L^2(\nu).
$$
换 $v$ 为 $-v$ 即覆盖 $c<0$。若 $c=0$，$V_i$ 对整个记录条件均值为零，且 $Z_R(V_0)$ 的极限方差严格正。

更一般地，取任意二维平面 $P$，也用 $P$ 表示其投影，记
$$
 r_i=|Ps_i|^2,\qquad \mathcal R_P=\sigma(r_i:i\in\mathbb Z^3).
$$
则任一横轴 $Z\in P\cap e^\perp$ 及任一只用该轴、整体反号下为偶的局部多项式 $F$ 满足
$$
 \boxed{\quad \nu\operatorname{Var}(Z_R(F)\mid\mathcal R_P)=O_F(1/R).\quad}   \tag{2}
$$
若 $Pe\ne0$，取 $v=Pe/|Pe|$，则 (1) 在条件记录换为 $\mathcal R_P$ 后仍成立，此时恢复函数是相应平面齐向磁化乘实际半径。

## 单轴的条件符号律

以下识别适用于 $N\ge3$ 和 $c>0$。取一条同时垂直于 $e,v$ 的单位轴 $Z$，置 $P=\operatorname{span}(v,Z)$。由[条件圆周](../../embedding/charge-axis.md)，给定全部 $P^\perp$ 坐标后，剩余角是耦合 $\beta\sqrt{r_i r_j}$ 的齐向 XY，齐向选 $v$。我们证明再给定所有 $Z$ 坐标后，$V_i$ 的符号是耦合 $\beta\sqrt{q_iq_j}$ 的 Ising 正边界态。

固定平面外的环境，在有限盒中角度取齐向边界，外面令 $q_i=r_i$。盒内给定平方幅度 $q$ 后，两符号系独立。第一系是耦合 $\beta\sqrt{q_iq_j}$ 的正边界 Ising，第二系是耦合 $\beta\sqrt{(r_i-q_i)(r_j-q_j)}$ 的自由 Ising。按[幅度格条件](cluster.md#振幅单调差与正链权)，$q$ 在给定任一固定外幅度的正边界角盒中正关联。随盒增大，伸到全格的 $q$ 律随机递减。确实，在大盒中把小盒外所有 $q_i$ 限到 $[r_i-\epsilon,r_i]$ 是递增条件，令 $\epsilon\downarrow0$。此时外侧第二系的幅度为零，但第一系的外符号还在波动。再把这些外符号全钉正。这个步骤也使 $q$ 律随机增大，因为在给定 $q$ 的第一系中，指定符号同时取正的概率是符号乘积均值的非负线性组合，按 Griffiths 关于 $q$ 递增。此后小盒内正好就是所取齐向角盒的幅度律。

对固定 $i$，第一系的有限盒正边界磁化乘 $\sqrt{q_i}$ 记作 $M_{i,L}(q)$，写成全格 $q$ 的函数，仅看内盒及一层相邻点。它是连续递增函数，随 $L$ 增大逐点递减至 $M_i(q)$。令 $\pi_L$ 是上述角盒平方幅度律，$\pi$ 是它的极限。于是
$$
 \int M_i\,d\pi\le \int M_{i,L}\,d\pi_L
 \le \int M_{i,l}\,d\pi_L \quad(L\ge l).
$$
先令 $L\to\infty$ 再令 $l\to\infty$，得到齐向 XY 的单点第一坐标均值恰等于 $\int M_i\,d\pi$。在无限态中给定全部第二坐标，第一坐标符号由 DLR 服从相应的 Ising Gibbs 态，逐个环境被其正边界态随机支配。刚才的平均等号和 $q_i>0$ 几乎处处迫使几乎每个环境下所有单点磁化均有等号。由单调耦合两律相同。这个证明无需从有限盒条件核直接交换条件化和弱极限。

所以给定整份 $v^\perp$ 的符号律只依赖 $q$。特别地 $V$ 和 $v^\perp$ 条件于 $\mathcal Q_v$ 独立。此处及以下所谓独立均指整个格点过程。

## 条件波的证明

先用二维平面。因给定全部 $P^\perp$ 后的条件圆周只依赖 $r$，所以 $P$ 与 $P^\perp$ 两部分在给定 $\mathcal R_P$ 后独立。取另一条横轴 $T\in P^\perp\cap e^\perp$。记 $F_T$ 为将 $F$ 中的 $Z$ 换为 $T$。由[两次横向反号](shear.md#横向表示的限制)，
$$
 \nu|Z_R(F)-Z_R(F_T)|^2=O_F(1/R).
$$
对左侧给定 $\mathcal R_P$，它至少是两项条件方差期望之和，得到 (2)。特别地 $V_i^2=r_i-Z_i^2$ 给
$$
 \nu\operatorname{Var}(Z_R(V_0^2)\mid\mathcal R_P)=O(1/R).
$$
若 $Pe\ne0$，以 $v=Pe/|Pe|$ 作平面内纵轴，[给定环境的径向分部积分](conditional.md#在给定环境中分部积分)和随后的条件双和证明逐字适用。所用的均值是 $mc>0$，条件齐向方向正是 $v$，半径 $\sqrt{r_i}$ 由 $\mathcal R_P$ 给定，块最大相关和高斯支配也适用于任意方向。得到该记录上的线性恢复。

对于单轴，取 $P=\operatorname{span}(v,Z)$ 如上。给定 $v^\perp$ 的信息比给定 $\mathcal R_P$ 更多，而给定 $v^\perp$ 的第一轴符号律恰只依赖 $q$。所以
$$
 \nu\operatorname{Var}(Z_R(V_0)\mid\mathcal Q_v)
 =\nu\operatorname{Var}(Z_R(V_0)\mid v^\perp)
 \le\nu\operatorname{Var}(Z_R(V_0)\mid\mathcal R_P).
$$
这证明 (1)。$c=0$ 时用轴反射和[转动 Ward 下界](../../continuity/ergodic.md#五格点-ward-下界)即得定理末述的区别。

## 随取向的保序性

固定正交轴 $X=e$、$Y\perp e$，置 $v=cX+\sqrt{1-c^2}\,Y$，$0\le c\le1$。则 $q$ 的全格律随 $c$ 随机递增。同样，把 $v$ 与一条固定的同时垂直于 $X,Y$ 的轴 $Z$ 组成平面时，$r$ 的律也随机递增。事实上给定 $X,Y$ 平面外的坐标，只需比较同一个条件 XY 的两个取向。在 $v$ 和 $u=\sqrt{1-c^2}X-cY$ 两轴中，有限齐向角盒的外边界两幅度比例为 $c,\sqrt{1-c^2}$，符号均正。给定盒内幅度，第一系外边场随 $c$ 增，第二系外边场随 $c$ 减。两个 Ising 配分函数乘积在增加 $c$ 后的比值关于盒内每个 $q_i$ 递增，由 Griffiths 对场和耦合的比较即可。再用幅度正关联并送盒极限。半径 $r_i=q_i+Z_i^2$ 只多给定的固定项。任意不在这条圆弧上的取向只须利用固定 $e$ 的旋转对称。

式 (1) 把可能的纵向波限制在整份平方记录中，尚不说明必须与 $Z_R(q_0)$ 共线。特别地，知道一个保序函数能从无噪全格记录恢复，不能据此直接从加噪低频观测恢复。

## 二阶转动给恢复精度的限制

现在取 $X$ 为磁化轴，$Y$ 为任一横轴。给定任一记录 $\mathcal A$，要求它在每个格点独立地旋转 $X,Y$ 平面时都不变。也允许记录由独立噪声及这样的不变量组成。令 $\bar X_R=|Q_R|^{-1}\sum_{Q_R}X_i$。则
$$
 \boxed{\quad
  \nu\operatorname{Var}(\bar X_R\mid\mathcal A)
      \ge c_\beta m^2/R^2 .
 \quad}                                                               \tag{3}
$$
所以[单个横轴的恢复](replace.md#给定一个横向坐标)不应加强为均方根误差 $o(1/R)$。在该应用中只须让 $Y$ 垂直于被记录的轴。

固定非零的光滑 $g$，紧支在 $(-1,1)^3$ 内。令 $D$ 为以角速度 $a_i=R^{-1/2}g(i/R)$ 旋转各自旋的无穷小变分。记 $H$ 为一切涉及旋转点的 Gibbs 指数之和，$P=e^H$，
$$
 S=P^{-1}D^2P=(DH)^2+D^2H .
$$
逐个有限区条件积分得 $\nu(S\mid\mathcal A)=0$，以及
$$
 \nu(S\bar X_R)=\nu(D^2\bar X_R)
   =-m |Q_R|^{-1}\sum_{Q_R} a_i^2 .
$$
这一式也适用于任意有界的记录测试，因变元替换使它不变，无需求测试函数的坐标偏导。边作用仅依赖相对角，故
$|D^2H|\le\beta\sum_{ij}(a_i-a_j)^2\le C_\beta$。再由分部积分，
$$
 \nu((DH)^2)=-\nu(D^2H),\qquad
 \nu((DH)^4)=-3\nu((DH)^2D^2H).
$$
于是 $\|S\|_2\le C_\beta$。用条件中心化和 Cauchy 即得 (3)，其中 $g$ 可固定成在原点非零，使所有 $R\ge1$ 均适用。

### 对任意符号的平方格林核下界

更精确地，记 $d$ 为每边取一次定向的格点差分，$G=(d^{\mathsf T}d)^{-1}$ 为三维无质量格林核。仍取上述记录。对任意有限支撑的实权 $b$，有
$$
 \boxed{\quad
 \nu\operatorname{Var}\left(\sum_i b_i X_i\ \middle|\ \mathcal A\right)
 \ \ge\ \frac{m^2}{2\beta^2+\beta}
          \sum_{i,j}b_i b_j\,G(i,j)^2 .
 \quad}                                                               \tag{4}
$$
右端取逐项平方。只要有确定的单点磁化均值和零场 Gibbs 律，这一步无需有限图可逼近性或 $N$ 的较大下界，$N\ge2$ 即可。

写 $\partial_i$ 为第 $i$ 点的单位角速度导数，彼此交换。对任意实对称有限支撑矩阵 $B$，取
$$
 S_B=\sum_{ij}B_{ij}S_{ij},\qquad
 S_{ij}=P^{-1}\partial_i\partial_jP=H_iH_j+H_{ij},
$$
其中下标表示相应偏导，$H$ 只需包含所有接触支撑的键。同理 $\nu(S_B\mid\mathcal A)=0$，与被测和的配对为 $-m\sum_i b_i B_{ii}$。由两次分部积分，
$$
 \nu(S_{ij}S_{kl})
 =\nu(\partial_i\partial_j S_{kl})
 =\nu(H_{ik}H_{jl}+H_{il}H_{jk}-H_{ijkl}).
$$
事实上中间展开中的 $H_{ijk}H_l,H_{ijl}H_k$ 各再分部积分一次都给 $-H_{ijkl}$ 的期望。因每条边上只出现相对角，$H''=d^{\mathsf T}W d$，其中 $W$ 为绝对值至多 $\beta$ 的实对角阵。四阶导则是 $\sum_e W'_e d_e^{\otimes4}$，$d_e$ 表示差分矩阵第 $e$ 行，$|W'_e|\le\beta$。故
$$
 \begin{aligned}
 \nu(S_B^2)
 &\le 2\beta^2\|d B d^{\mathsf T}\|_{\rm HS}^2+
       \beta\sum_e |(d B d^{\mathsf T})_{ee}|^2\\
 &\le (2\beta^2+\beta)\|d B d^{\mathsf T}\|_{\rm HS}^2 .
 \end{aligned}
$$
在含 $b$ 支撑的有限盒取零外值 Dirichlet 格林矩阵 $G_D$，置 $B=G_D\operatorname{diag}(b)G_D$，外面补零。于是
$$
 \sum_i b_i B_{ii}=\|d B d^{\mathsf T}\|_{\rm HS}^2
                 =\sum_{ij}b_i b_j G_D(i,j)^2.
$$
用条件中心化的 Cauchy 不等式再增大盒子，得 (4)。这项下界在立方体均匀平均上为 $R^{-2}$ 阶，并不迫使通常纵向自由场的 $R^{-1}$ 阶方差系数非零。

### 观测既有边的带噪半径

对[带噪中点的径向观测](../../embedding/association/radial.md)，即令任意一批最近邻边各给出一次
$$
 R_e=\left|\gamma_e+\sqrt{\eta_e}(s_i+s_j)\right|,
 \qquad 0<\eta_e\le\beta ,
$$
其中 $\gamma_e$ 是相互独立的标准 $N$ 维高斯，(4) 仍成立，只把分母换成 $2C^2+C$，可取
$C=3\beta+\sqrt{\beta N}$。此处允许观察全格每条最近邻边。也允许再加入上述逐点不变记录，或只观察与自旋独立选取的一部分边。

确实，按带噪中点的条件密度，增广图上的边指数为
$$
 (\beta-\eta_e)s_i\cdot s_j+
       \sqrt{\eta_e}R_e\,v_e\cdot(s_i+s_j),
$$
辅助点 $v_e$ 是单位方向。取定边的次序，让 $v_e$ 与 $s_i$ 同时转动，不改变 $R_e$。这使第一条辅助边的变分为零，第二条的角差正好是原格点上的角差。因而上节二阶和四阶导的每边系数绝对值都至多
$D_e=\beta-\eta_e+\sqrt{\eta_e}R_e$，未观测边取 $\beta$。在联合律下 $\|D_e\|_2\le C$。对任意两边用 $\nu(D_e D_f)\le C^2$，上节 Hilbert–Schmidt 估计和后续结论照常适用。所有分部积分都只改变有限个点及其邻边的辅助方向，条件于记录亦可进行。

特别是对有序态，即使利用所有这些边的带噪半径，中心化纵向块平均的估计均方根也不能为 $o(R^{-1})$。
