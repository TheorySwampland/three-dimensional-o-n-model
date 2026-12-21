# 无色配对图的平衡律与两种颜色的熵

采用[固定无限访问密度的变分原理](../../phase-diagram/variational.md)的点记录。以下还需要在**不限定**无限访问密度时识别每一份平衡律。固定有限正整数 $N$，写 $s=\log\beta$，$p(s)$ 为三维零场的每点体压强。下文为研究证明，待复核。

## 平衡律唯一

每条格边的副本按 $1,\ldots,k_e$ 编号，每点把入射的全部半边两两配对，$2n_x$ 为点度数。两端对同一格边使用同一份编号。令 $\mu$ 遍历平移不变相容记录律，要求 $\mu[n_0\log(2+n_0)]<\infty$。记
$$
 \begin{aligned}
   k(\mu)&=\mu n_0,& i(\mu)&=\mu n_0^\infty,&
   c(\mu)&=\mathbb E_\mu\sum_{L\ {\rm 有限环}} n_0(L)/\ell_L,\\
   D_N(a)&=\prod_{j=0}^{a-1}(N+2j),&
   b(\mu)&=\mathbb E_\mu\sum_{a=1}^3\log(k_{\{0,\mathbf e_a\}}!).
 \end{aligned}
$$
$n_x(L)$ 计环在点上的配对次数，$\ell_L$ 是环长，$n_x^\infty$ 只计双向无限路径的配对。以 $h(\mu)$ 表示每点 Shannon 熵率，定义
$$
 \mathcal F_s(\mu)=h(\mu)+s k(\mu)+(\log N)c(\mu)
                        -\mu\log D_N(n_0)-b(\mu),\qquad
 \mathcal D_s(\mu)=p(s)-\mathcal F_s(\mu).
$$
令 $\Pi_s$ 为偶周期真空图的局部极限。有
$$
   \boxed{\qquad \mathcal D_s(\mu)\ge0,\qquad
                   \mathcal D_s(\mu)=0\ \Longleftrightarrow\ \mu=\Pi_s .
          \qquad}                                                     \tag{1}
$$
特别 $\Pi_s$ 平移遍历。这里没有断言在无穷格给定外部配对的所有条件平衡态都相同。

**证明。** 非负性及极限律达到零，直接用[变分式 (1)](../../phase-diagram/variational.md)取门槛零。该页用的熵紧性及边界拼接只要求 $N\ge1$，不需要有序性。$\Pi_s$ 的存在与无标记局部经验读数的体积指数集中用[体内局部重建的第一、二节](../../phase-diagram/bulk.md)。在那里换温及极限的步骤均可省去，直接用本温度的周期图。具体地，对有限窗中规定全部接触边重数及内部配对的一项指标 $G$，在相隔充分远的一批平移上，用该文 (2) 把各个联合矩换成有界连续正交不变的局部自旋函数的联合矩。其单项收缩见[加场再撤场](../../phase-diagram/infinite.md#一加场再撤场)。每个剩余类上的经验平均集中证明只用所有平移不变自旋 Gibbs 态在这种函数上同值且其平移遍历分量均纯，见[球面分类](../../continuity/sphere.md)、[平面拼接](../../continuity/glue.md)及[单分量情形](../../continuity/scalar.md#单分量相图)。环面边长不必满足额外整除条件，可丢掉固定厚度的缝。因此 $\Pi_s$ 唯一确定，并且在周期律 $\Pi_{s,L}$ 下对每个 $\epsilon>0$，
$$
       \Pr\big(|\bar G-\Pi_s G|>\epsilon\big)
               \le \exp(-a_{G,\epsilon}L^3)
$$
对充分大偶数 $L$ 成立。$\bar G$ 是全环面平均，$a_{G,\epsilon}>0$。

若 $\mathcal F_s(\mu)=p(s)$，从 $\mu$ 截取边长 $L$ 的单盒，按[出盒段拼接](../../phase-diagram/variational.md#二把平移不变图的出盒段接为一条返回游走)中的 (6)–(7) 重接为环面图，记输出律 $\widetilde\mu_L$。这里只取一盒，保留内部的有限环，不要求接成的那条环达到某个门槛。熵和对数权的损失都是 $O_\mu(L^2)$，故
$$
            L^{-3}D_{\rm KL}(\widetilde\mu_L\Vert\Pi_{s,L})
                   \le p(s)-\mathcal F_s(\mu)+o(1)=o(1).
$$
经验读数偏离的概率在输出律下也趋零，用事件与补集上的二元相对熵下界即可。重接只影响边界层，故 $\widetilde\mu_L\bar G\to\mu G$，得到 $\mu G=\Pi_s G$。这些指标决定全部局部律。熵率对二元混合仿射，其余各项也仿射，故若 $\Pi_s$ 能按平移不变事件非平凡分解，两个分量都达到零，违反唯一性。

## 有限环留下的图

把全部无限路径删去，每条边保留的副本按原编号的次序压紧，所得律记作 $\mu^{\rm f}$。这是一份平移不变记录律，且 $k(\mu^{\rm f})=k(\mu)-i(\mu)$。记
$$
                       d_s=i(\Pi_s).
$$
有 $k(\Pi_s)=p'(s)$，由可微性和仿射支撑即可。对 $N\ge2$ 还可读出
$$
 \boxed{\quad d_s=3\beta\,\nu(X_0X_{\mathbf e_1}-Y_0Y_{\mathbf e_1}),
         \qquad d_s>0\ \Longleftrightarrow\ m_*(\beta)>0 .\quad}       \tag{2}
$$
$\nu$ 为选向 $X$ 的平移遍历态，$Y$ 是任一垂直轴。$N\ge3$ 直接见[无限路径密度 (1)](../../phase-diagram/infinite.md)。为说明同一用法覆盖 $N=2$，在任一边 $xy$ 上标记一个属于有限环的副本，删除它，将两端换成同轴标签。有限环的 $N$ 倍和副本阶乘给 $N\beta$，留下从 $x$ 到 $y$ 的有限标签路。先限环长再取周期极限，固定长度的权由[删路公式](../../phase-diagram/return.md#抽掉一条带标签的路)及局部收缩传递。由[横向有限路的总和 (2)](../arm/transverse.md#结论)，有限环部分的平均边重数即 $N\beta\nu(Y_xY_y)$。总边重数均值是 $\beta\nu(s_x\cdot s_y)$。同样按[原点开环](../../phase-diagram/maximum.md#四转为单条游走)计返回路径，
$$
          \mathbb E_{\Pi_s}\frac{2n_0^\infty}{N+2n_0}
              =1-N\nu(Y_0^2)=\nu(X_0^2-Y_0^2)\ge m_*(\beta)^4 .
$$
末步见[单点谐波下界](../../embedding/charge-axis.md)。无磁化时内部对称使两差均为零。这给出 (2)。下文的图变分式也用于 $N=1$，不在该分量上把 $d_s$ 与自发磁化等同。

## 涂色与忘色

取两份联合平稳的记录 $B,R$，各自符合上述矩条件，各边分别编号。约定 $R$ 上只有双向无限线，不要求 $B$ 只有有限环。令 $\omega$ 是联合律，也用 $B,R$ 代表各自的律。定义
$$
 \begin{aligned}
     a_t(\omega)
        &=h(R\mid B)+t k(R)
                  -\mathbb E_\omega\log D_{N+2n_0^B}(n_0^R)-b(R),\\
     h(R\mid B)&=h(B,R)-h(B).
 \end{aligned}                                                       \tag{3}
$$
在每条边将两批编号按等概率交错，各自内部顺序不变，各边选择条件独立，最后忘掉颜色。所得记录律记为 $\mu$。则
$$
 \boxed{\qquad
       \mathcal F_s(\mu)=\mathcal F_s(B)+a_s(\omega),\quad
       \mu^{\rm f}=B^{\rm f},\quad
       i(\mu)=i(B)+k(R).
       \qquad}                                                       \tag{4}
$$

确实，交错增加的每点熵为
$\sum_{j=1}^3\mathbb E\log\binom{k_{\{0,\mathbf e_j\}}^B+k_{\{0,\mathbf e_j\}}^R}{k_{\{0,\mathbf e_j\}}^R}$，直接在有限盒按接触边求和再除以体积。这个量恰被合并时增加的边阶乘项抵消。知道颜色时可用保序压紧恢复两图及交错。忘色不损失熵率，因为在一盒中只需另给跨界半边的颜色，所有完整的内环必是蓝色，其余颜色沿配对传播即可恢复。所补熵至多为跨界副本的期望数乘 $\log 2$。点分母用 $D_N(n+m)=D_N(n)D_{N+2n}(m)$。最后有限环全部来自 $B$，给出其余两式。

反过来，从任一 $\mu$ 按有限、无限拆为 $B$ 和 $R$，分别保序压紧。此时
$$
          \mathcal F_s(B)+a_s(\omega)\ \ge\ \mathcal F_s(\mu).        \tag{5}
$$
因为原交错的条件熵至多为等概率的值。特别从 $\Pi_s$ 拆开时，(1)、(4) 迫使 (5) 取等，并有
$$
               a_s(\omega)=\mathcal D_s(\Pi_s^{\rm f}).              \tag{6}
$$

还有一条删减时用到的比较。若保留 $R$ 而在 $B$ 中只留有限环，所得联合律记为 $\omega'$，则
$$
                         a_t(\omega')\ge a_t(\omega).                 \tag{7}
$$
点分母逐项变小，条件熵率不会降低。对后一句，盒内原蓝图连同跨界半边是否属于无限线的比特已足以确定盒内的 $B^{\rm f}$。因此以 $B^{\rm f}$ 的盒记录作条件，熵至多比以原蓝图作条件少表面积阶。除以体积即得所需方向。
