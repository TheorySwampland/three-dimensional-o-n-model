# 任意有限分量的随机分区与全体桥的同时控制

研究推导，待复核。有限无自环图，零场铁磁单位球面，整数 $N\ge2$。把[圆周带号最优分区](../../../ising-to-o-n/work/xy-cft/kelvin/bond.md)的删桥和降低边强放在同一随机演化中。每一步仍是各向同性的 $N$ 分量模型。终点不要求逐张恢复原边，取平均时能控制任意多条指定配对路径的共同测度。

## 有号源分区

记图参数为 $Q=(q,J)$，各点平方半径 $0\le q_i\le1$，作用为 $\sum_{i<j} J_{ij}s_i\cdot s_j$，$|s_i|=\sqrt{q_i}$，$0\le J\le J^0$。写
$$
      z_i=s_i^1+\mathrm i s_i^2,\quad
      F_Q(i,j)=\langle z_i\bar z_j\rangle_Q,\qquad
      H_{Q,\psi}(f,f)=\langle z_\psi^2\bar z_f^2\rangle_Q .
$$
对实表按双线性延伸。以 $Q_0$ 为给定初图，下标零与星分别表示初图和随机终图。给任意非负实表 $g,h$，取 $f=g-h$。则存在同一随机参数 $Q_*\le Q_0$ 和顶点分区 $D,D^c$，使

* 两侧之间没有有效边，即 $J_{ij}^*\sqrt{q_i^*q_j^*}=0$ 于跨边。$F_*(i,f)$ 在 $D$ 上非负、在 $D^c$ 上非正。
* 有号二次型满足 $\mathbb E F_*(f,f)\ge F_0(f,f)$。
* 对任意固定多组带编号的正负腿及其指定配对，取[绝对时间 (4)](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#普通链的绝对时间)的共同路径测度 $\Pi_Q$。路径保留步列及每次停留，所有路径在同一图上扣量。作为正测度有
$$
          \boxed{\qquad \mathbb E\Pi_*\le\Pi_0 .\qquad}           \tag{1}
$$
因此对任意非负外腿有 $\mathbb E F_*(i,j)\le F_0(i,j)$。多腿同号矩与异号矩也都按未归一的指定配对逐项成立。

特别地，记 $\delta_a=F_0(a,a)-\mathbb E F_*(a,a)$，则
$$
   \boxed{\qquad
        0\le \delta_g,\delta_h,\qquad
        \delta_g+\delta_h+2\mathbb E F_*(g,h)\le 2F_0(g,h).
          \qquad}                                                  \tag{2}
$$
例如 $g=w_++w_-$ 时，$F_0(w_+,w_-)-\mathbb E F_*(w_+,w_-)$ 在零和 $\delta_g/2$ 之间。若还用两窗间的普通路径测试，丢掉任何特定步列和时间事件的质量都至多为这一下降量。

## 连续降边和整条桥的跳跃

在当前图选非负表 $\psi$，支撑在一点或一条正边的两端。沿每条所用边降强度，速率为
$$
                 -\dot J_{ij}=\frac4N\psi_i\psi_j .
$$
同时按 $d\Pi^Q_{\psi\psi}$ 的率抽一条普通复桥，整条扣去它的绝对时间，即 $q\mapsto q-T$。总跳率 $F_Q(\psi,\psi)$ 有界。先用固定的 $\psi$，运行时间以所有边强保持非负为限。记生成元为 $\mathcal L_\psi$。

对任意组指定路径 $\Gamma$ 上的非负有界测试 $A$，只用步列和绝对时间。写 $P_A(Q)=\int A\,d\Pi_Q$，$T_i(\Gamma)$ 是全部路径在 $i$ 的总时间，$n_{ij}(\Gamma)$ 是经过该边的总步数。则
$$
   \boxed{\quad
       \mathcal L_\psi P_A
        =-\frac2N\int A\left[\sum_i\psi_i^2 T_i(\Gamma)+
                2\sum_{i<j}\psi_i\psi_j\frac{n_{ij}(\Gamma)}{J_{ij}}
                             \right]d\Pi_Q .
       \quad}                                                      \tag{3}
$$
不使用的边省去。事实上令
$$
             H(q,J)=Z(q,J)\prod_i q_i^{N/2-1}.
$$
路径的密度是每步的 $J_{ij}/2$ 连乘，再乘 $H(q-T,J)/H(q,J)$ 和时间指示。先读跳桥和先读 $\Gamma$ 结果相同，故跳部为
$$
     \int A\left[F_{q-T,J}(\psi,\psi)-F_{q,J}(\psi,\psi)\right]d\Pi_Q .
$$
由整体旋转，
$$
      F_Q(\psi,\psi)
            =\frac2N\sum_i\psi_i^2 q_i+
                      \frac4N\sum_{i<j}\psi_i\psi_j\partial_{J_{ij}}\log H(q,J).
$$
因此跳部恰抵消连续降边在配分比上产生的两项，余下为 (3)。在固定的有限图上步列和可逐项微分，见下文连续性说明。单点的情形与[时间衰减 (6)](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#时间衰减)相同。只读一点或一条边的变动时，(3) 也可直接积分为原测度乘
$$
  \exp\left(-\frac{2t}N\sum_i\psi_i^2 T_i\right)
      \prod_{ij:\,\psi_i\psi_j>0}
            \left(\frac{J_{ij}(t)}{J_{ij}(0)}\right)^{n_{ij}} .
$$
这里 $\psi$ 预先固定。对依赖过去的选择只用 (3) 的不增性。

另一方面，对任意实表 $f$，
$$
   \boxed{\qquad
      \mathcal L_\psi F_Q(f,f)=-\frac1N H_{Q,\psi}(f,f)
                    \ge-\frac2N F_Q(\psi,f)^2 .
         \qquad}                                                   \tag{4}
$$
对角标记由[绝对时间一访 (5)](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#普通链的绝对时间)给出 $\int T_i\,d\Pi_{ff}^Q=H_{Q,i}(f,f)/2$。对异点标记，也可直接将 $\langle|z_\psi|^2|z_f|^2\rangle$ 的配对分组核对常数。设 $P$ 表示固定两对 $\psi,\psi$ 及 $f,f$ 的单实色指定路径权，$B$ 是固定两对 $\psi,f$ 的权。则
$$
 \begin{aligned}
  \int F_{q-T,J}(f,f)\,d\Pi_{\psi\psi}^Q&=4P,\
  \langle |s_\psi|^2 |z_f|^2\rangle_Q&=2N P+4B,\
  H_{Q,\psi}(f,f)&=8B .
 \end{aligned}
$$
第一式由两条路径先后扣量，后两式按外腿的双线性收缩。连续部分是 $-(2/N)\operatorname{Cov}_Q(|s_\psi|^2,|z_f|^2)$，与跳部相加即为等式。末步为[活动端比较 (1)](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#一访的矩阵)的非负 $\psi$ 版本，直接在该证明中把负荷 $\bar z_x$ 换成 $\bar z_\psi$ 即得。具体地，$\langle\exp(\bar z_\psi+\sum v_i z_i)\rangle$ 在正象限的对数 Hessian 半负，$v=0$ 处一阶项为 $F_Q(\psi,\cdot)$，二阶导数正是 $H_{Q,\psi}/2$。

## 取极值时只用有限步的闭包

考虑从初图出发，作有限次上述固定参数演化，允许每次只在当前状态的某个可测子集上进行。取所得终态律的弱闭包，它是紧集。这里零半径点直接删去，等价于保留零自旋。

给出所需连续性细节。对固定步列，先把每个点的停留时间写为当处 $q_i$ 乘标准单纯形上的时间。总质量带每处访问次数相应次幂的 $q_i$，余下密度含 $N/2-1\ge0$ 次幂的剩余比例。故每个连续有界测试的积分连续至零半径。所有步列余尾一致小，因为固定图上配分比一致有界，$m_i$ 次停留的体积至多 $1/m_i!$，步列的个数至多指数增长。乘总步数后仍然一致可和。逐边导数也可直接对步因子求导而不除以零边。由此对固定 $\psi$ 和固定时长，在所用边强有足够余量的闭区域上，演化将连续函数变为连续函数。可按有界总率对跳数展开，也可用同一上界的 Poisson 时钟逐次决定是否真的扣量。

对 $\varepsilon>0$，在此闭包上最大化
$$
             \mathbb E\left[F_Q(f,f)-\varepsilon\sum_i q_i\right] .
$$
取最大律支撑中的任一点。若某个正半径点有 $F_Q(i,f)=0$，或某条有效边两端的这两个响应异号，可取上述 $\psi$ 使 $F_Q(\psi,f)=0$，且 $F_Q(\psi,\psi)>0$。由 (4)，所优化函数在此点的生成元严格正，因为跳桥至少扣了一次正时间。固定这份 $\psi$，在该点附近作一段共同的充分短演化，有严格正的期望改进。取边界零质量的更小开球，只有落在球内时才追加这一步。通过有限步律逼近最大律，由上段的连续性和球边界零质量，追加后的律仍在闭包内。矛盾。故最大律几乎处处在每个有效连通分量上全为严格同号。

按正号分量选 $D$，零半径点任意放置。令 $\varepsilon\downarrow0$，将图参数和分区一起取弱极限。跨边及弱符号条件闭，初图自身是可选律，故得到所述有号不等式。(3) 在每次演化都控制全部非负路径测试，连续有界测试传极限即得 (1)，再按正测度延拓。展开 $F_*(g-h,g-h)$ 得 (2)。

## 在两块振幅上逐样本降量

任取整数 $d,e\ge1$，$d+e=N$。给 $Q$ 后按真实无场条件抽第一块平方半径表 $r$，第二块为 $q-r$，记此律为 $\rho_Q$。有一个耦合，将初表 $r_0\sim\rho_{Q_0}$ 和上述终态放在一起，使
$$
  \boxed{\begin{aligned}
       &\mathcal L(r_*\mid Q_*,D)=\rho_{Q_*},\\
       &r_*\le r_0,\qquad q_*-r_*\le q_0-r_0,\\
       &\mathbb E[r_0(i)\mid Q_*,D]=(d/N)q_0(i)\qquad(\text{所有 }i).
       \end{aligned}}                                                \tag{5}
$$
允许先确定同一终态律再对各分块分别耦合。

具体地，先对有限步过程作如下提升。用相同的边强漂移，跳桥可以取在第一块或第二块。第一块的率为 $d/N$ 乘当前 $d$ 维图的桥测度，第二块的率为 $e/N$ 乘对应桥测度。桥的规范对任一维数均为单实色两腿权的两倍，一维也适用。每次将整条桥的扣量只从它所在的块减去。令 $Q$ 仍指两块合并的参数。

核对只读合并历史后的滤波。假设在无跳时段开始，给定合并历史的 $r$ 分布为 $\rho_Q$。沿该段两块总率恰为
$$
          \frac2N\sum_i\psi_i^2 q_i+
                 \frac4N\sum_{i<j}\psi_i\psi_j\partial_{J_{ij}}
                    \log[Z_d(r,J) Z_e(q-r,J)] .
$$
条件于这段未跳，乘上无跳因子等价于将两个配分换到新的边强，另一个因子不依赖 $r$。故条件分布仍为新参数的 $\rho$，无跳概率按合并图的总率计算。跳时用[两块卷积 (2)](../../../ising-to-o-n/work/non-gaussianity/traceaxis/color.md#一份公共的底层测度)，任一块的桥测度在当前振幅上平均正是合并图的桥测度；给定合并路径及时间，扣量后的振幅条件律都等于 $\rho_{q-T,J}$。因此合并过程正是原过程，给定其全部历史，各次跳的块号是独立的 $\operatorname{Bernoulli}(d/N)$，与末表独立。沿无跳段的滤波也说明后续历史不会再改变以前的块号分布。特别地，
$$
            r_0=r_*+\sum_{\rm jump} B_j T^{(j)}
$$
在有限步时成立，$B_j$ 为第一块的指示。结合 $\rho_{Q_*}$ 的单点均值 $d q_i^*/N$，得到 (5)。最后对紧集上的联合律取相同子列的极限，$Q\mapsto\rho_Q$ 弱连续由球面先验立即得到，故 (5) 保留。这里没有用两块的格条件。

取 $d=2$，写 $K_0^r,K_*^r$ 为初、末两张角图的复二点，含端点半径。给定整份提升后，Ginibre 给 $K_*^r\le K_0^r$ 逐项成立。由于给定末图及分区后再读末表恰给 $F_*$，有
$$
 \boxed{\qquad
      \mathbb E\sum_{i\in D} h_i K_0^r(i,h)
                        \le \delta_h+\mathbb E F_*(g,h)
                        \le 2 F_0(g,h).
              \qquad}                                               \tag{6}
$$
事实上初、末角图的差在 $D$ 上的贡献至多为全体差，再对末图用 $F_*(i,h)\le F_*(i,g)$。在 $N=2$ 直接取 $r=q$ 即可。

式 (1) 对真正的球面路径逐条有效，式 (6) 中分区仍可与初始振幅相关。尚不能把该式左侧的角核直接换成确定性的 $F_0$。与[固定振幅后的分区](separator.md)相较，这里保留了同一份合并图上未染色的终点，因而既可用原有的各向同性配对，也能对任意一个分块使用 (5)。
