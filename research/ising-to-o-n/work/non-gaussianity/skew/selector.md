# 按每枚圈自己选色的估计与开桥识别

**研究推导，待复核。** 采用[相同振幅的重抽](quenched.md)的三维最近邻零场球面、固定有限整数 $N\ge3$、周期磁化率端点、W 及纯牛顿的可积二荷纪录。以下先在有限图证明，任意非负边强即可。用这个版本可以将[任意小开区内的响应](drift.md)改为两种试验在总变差下分离的问题。判据仅涉及一份正的剩余总量密度。

## 红色密度

在[无色真空](../insert/sample.md#真空圈的大小)中，每圈独立按自身记录 $T$ 以概率 $p(T)$ 涂红，否则涂蓝。记录可含整圈步列和实际时间。先假设 $0\le p\le1-\epsilon$，$\epsilon>0$，在各点的充分短零步圈上有统一正下界。单色条件强度不要求是半整数。记总表为 $\mathbf1$，$\mu_R$ 是全圈未分色的一阶强度，含 $\kappa=N/2$。以 $\mathbb E_0$ 表原试验。

另给一份有固定配对的普通桥表 $\Gamma$，端窗非负，总质量 $Z_\Gamma>0$，联合测度 $d\Pi_\Gamma$，全部实际时间 $S$。先走这批桥，再在 $\mathbf1-S$ 上抽无色真空，按同一规则涂色。下文 $\mathbb E_\Gamma$ 已除以 $Z_\Gamma$。两份试验都只交出
$$
                 A=\mathbf1-\sum_{\gamma\ \rm 蓝} T^\gamma .
$$
因此在开桥试验中，$A$ 为红色总量加 $S$。第一份试验等价于无桥的第二份。

分别记 $D,E$ 为红、蓝 Poisson 总量密度，把充分大的共同指数衰减 $e^{-s\cdot T}$ 的影响照[分色鞅](../cascade/thinning.md#有限图的鞅)还原。在正表上有密度，因为各色都可先提出每点一份正强度的短零步圈。其总量相对于相应 Gamma 律有密度，因它等于给定没有长零步圈后的总量。此密度在正半轴正，可在大于区间上限的总量处分成独立小强度的若干份再卷积。其余实际时间向量在零点的任一邻域有正质量，故两色密度几乎处处正。常数可调使 $D*E=B_\kappa$。边界外密度取零。记 $d\mathcal R_\Gamma$ 是[普通桥表的裸权](../traceaxis/active.md#普通链的绝对时间)，已包含端窗，未乘余图配分比。则开桥试验相对于无桥试验在 $A$ 上的密度为
$$
     \boxed{\qquad
          W_\Gamma(a)
            =\frac1{Z_\Gamma}\int
                     \frac{D(a-S)}{D(a)}\,d\mathcal R_\Gamma.
              \qquad}                                              \tag{1}
$$
确实第一份 $A$ 的密度正比于 $D(a)E(\mathbf1-a)$，第二份把第一因子改成带裸桥的卷积后再归一。余下蓝圈给定 $A$ 只取总量 $\mathbf1-A$ 的条件律，在两份试验及另给出全部桥以后都一样。因此给出蓝圈全表不比给出 $A$ 更能区分两个试验。

## 有限图的平方下界

取任意有限权向量 $w$，记 $\ell(T)=w\cdot T$。下列函数只读 $A$，
$$
   B_w(A)=\mathbb E_0\!\left[
            w\cdot\mathbf1-\sum_{\gamma\ \rm 蓝}
                      \frac{\ell(T^\gamma)}{1-p(T^\gamma)}
                                   \ \middle|\ A\right].
$$
在 $\Gamma$ 试验内，先给出桥与未染色的余图真空，方括号内的量均值是 $\ell(S)$，方差为各圈 $p\ell^2/(1-p)$ 之和。由条件 Jensen，对两试验均有
$$
  \boxed{\quad
        \mathbb E_\Gamma|B_w(A)-\ell(S)|^2
           \le \mathbb E_\Gamma\sum_{\gamma\ \rm 余图真空}
                      \frac{p(T^\gamma)}{1-p(T^\gamma)}
                                     \ell(T^\gamma)^2 .
             \quad}                                                \tag{2}
$$
并有 $\mathbb E_\Gamma B_w(A)=\mathbb E_\Gamma\ell(S)$。故当 $\mathbb E_\Gamma\ell(S)\ne0$ 时，
$$
   \boxed{\quad
       \operatorname{Var}_0 W_\Gamma
          \ \ge\
        \frac{(\mathbb E_\Gamma\ell(S))^2}
             {\displaystyle\int\frac{p(T)}{1-p(T)}\ell(T)^2d\mu_R(T)} .
             \quad}                                                \tag{3}
$$
此处即使 $p$ 在全部长圈上为零也可用，$W_\Gamma$ 的方差允许无穷。不同窗的相应矩阵版只需在 (3) 里取任意实线性组合。上述第二试验也可改成全体桥加权后归一的混合律，权只依赖桥本身。

## 开桥与空表的区分

在本页的三维极限中给定一枚非负非零光滑紧支窗 $v$，令 $w_i=v(i/R)/m_R$。取 $0<p_0<1$，红色概率可取下列任一种，
$$
       p(T)=p_0e^{-c\ell(T)}
             \qquad\text{或}\qquad
       p(T)=p_0\mathbf1_{\{\ell(T)\le 1/c\}},
                \qquad c\ge1.
$$
对任意固定非空桥表 $\Gamma$，取各端窗有非零极限，先送周期体积及格距，再送 $c\to\infty$。记 $\Gamma_*$ 为归一化参考布朗桥表，$L_*$ 为全部桥对 $v$ 的实际时间，参考势核 $\alpha G$。有
$$
  \boxed{\begin{aligned}
        \limsup_R\mathbb E_\Gamma|B_w(A)-\ell(S)|^2
                 &\lesssim_{p_0,v} c^{-1/2},\\
        \liminf_R\operatorname{Var}_0 W_\Gamma
                 &\gtrsim_{\Gamma,p_0,v} \sqrt c ,\\
        \liminf_{c\to\infty}\liminf_R
           \|\operatorname{Law}_\Gamma(A)-\operatorname{Law}_0(A)\|_{\rm TV}
                 &\ge\Pr_{\Gamma_*}\{L_*>0\}.
  \end{aligned}}                                                     \tag{4}
$$
首式对空表也成立。若至少一枚端窗支在 $\{v>0\}$，则总变差趋一，$W_\Gamma\to0$ 在空表律下依概率，尽管 $\mathbb E_0W_\Gamma=1$。

确实 (2) 右边在每个固定 $c$ 的极限由[普通桥和指定圈](../saturation/loop/palm.md#指定真空表)给出，和空表时相同，即
$$
            \kappa\int \frac{p(\tau)}{1-p(\tau)}
                                        \tau(v)^2\,d\mathcal L_*(\tau).
$$
按[参考谱](../cascade/spectrum.md#参考谱与单圈量)这个积分为 $O(c^{-1/2})$。又 $\mathbb E_\Gamma\ell(S)$ 趋向严格正的参考均值，首两行成立。测试事件 $B_w(A)>d$，先取 $R$ 极限再令 $c\to\infty$，由首式第二试验的下极限概率至少为 $\Pr_{\Gamma_*}(L_*>2d)$，第一试验概率则趋零。令 $d\downarrow0$ 即可。总变差等于 $1-\mathbb E_0\min(1,W_\Gamma)$，给出最后的断言。

在红色概率固定为 $p_0$ 乘上述截断时，读出的是**一张逐点剩余表**。无须知道哪些圈是长圈，甚至不需要知道蓝表里有几个圈。若要读出 $\{v>0\}$ 上的整份开桥占用，可在 (2) 中改用支在其中的任意光滑紧支 $w$ 窗，红色概率仍按原 $v$ 定义。其误差由 $|w|\le C_w v$ 和同一估计控制。

## 两种实际径向配分

第一种红色概率 $p_0e^{-c\ell}$ 对应
$$
               D(a)=\mathrm{const}\ e^{-c w\cdot a} B_{p_0\kappa}(a).
$$
这由 Poisson 强度的线性指数倾斜直接得到。特别取 $p_0=1/N$ 时，(1) 是一根 Ising 轴在给定振幅 $a$ 上，把指定开桥的实际时间乘 $e^{c\ell(S)}$ 后的总权，再除以未倾斜的原图桥质量。若只在某个固定占用区间 $d\le\ell(S)\le b$ 取桥，$0<d<b$，且参考概率严格正、区间端点没有原子，(4) 在这种限制下仍成立。直接用原来的两访误差上界除以限制事件概率即可。特别用 $Z_\Gamma$ 的原归一化时，这部分正权在无桥实验依概率趋零，其均值却趋于严格正的区间概率。故不能对所有 $c$ 直接使用一致可积性。

还可以用点集 $Q_R$ 删边。令 $p_0=1/N$，对所有零步圈及步列不访问 $Q_R$ 的圈取 $p=p_0$，其它取零。则 $D$ 是一根 Ising 轴删掉所有与 $Q_R$ 相接的边后的径向配分。此时 (1) 中的指定桥仍允许访问这些点，只有用作分子余图和分母的配分不含这些边。

取 $Q_R$ 为独立点集，点 $i$ 以 $c\,v(i/R)/m_R$ 的概率选入，逐个固定 $c$ 取充分大图。试验中同时交出 $Q_R$。仍有 (4) 的全部结论，首两行把 $Q_R$ 也放入平均，第三行在 $(Q_R,A)$ 的联合分布上比较。事实上对任何用了边的圈 $T$，因为 $0\le T_i\le1$，
$$
      \Pr\{\text{未访问 }Q_R\mid T\}
               \le\exp\left(-c\sum_{i:T_i>0}w_i\right)
               \le e^{-c\ell(T)} .
$$
零步圈在平方和上只付 $O(\sum_i w_i^2)$，也可直接用
$e^{-c\ell(T)}\ge e^{-c\max w_i}$。因此在 (2)、(3) 的上界或分母对独立点集平均后，仍可用第一种概率下的同一估计。两个试验先取同一随机点集，故联合密度比仍是 (1)。

本页的识别是 W 要求的性质。要推得矛盾，仍须证明至少一个这样的有界区间开桥权不会向罕见的剩余表集中。
