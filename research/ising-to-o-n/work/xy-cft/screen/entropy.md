# 匹配观测下单道薄壳的熵损失

**研究推导，待复核。** 在[匹配自由环](matched.md)中只给真实报告 $Y$，记 $\mu=P(\sigma\mid Y)$。没有附加的外端自旋或混合标签。以 $L=s/a$、$R=s/r$ 表半径的原格步数和报告宽度数，先固定后者送格距趋零。取标准柱曲率一致有界及该文的二点条件。以下证明[单种匹配检验](../smoothing/average.md)的一项充分条件，尚缺其对数 Sobolev 常数的界。

## 薄壳上的量

取 $m\asymp L$ 道连续立方切口，位于 $Q_9\setminus Q_3$，层号 $h_i$ 与切口编号 $t=1,\ldots,m$ 同[角能量构造](lattice-bath.md#所用能量与结论)。取 $K\asymp L/R$，大到跨过所选切口的每张报告支撑层号跨度严格小于 $K$。固定一张切口 $t$，令 $J_t$ 为跨过它的报告下标。原格自旋记为 $s_i$，报告磁窗为 $X_j=\sum_i c_{ji}s_i$。$I_t$ 取切口上下两层与 $J_t$ 这些磁窗支撑的并。定义
$$
 \mathcal E_t(g)= E_\mu\inf_{v}
  \left\{\sum_{i\in I_t}
    \left|\partial_{\theta_i}g-
      s_i'\cdot\sum_{j\in J_t} c_{ji} v_j^{\pm(i)}\right|^2
   +K^{-1}\sum_{j\in J_t}(|v_j^-|^2+|v_j^+|^2)\right\}.             \tag{1}
$$
$\pm(i)$ 在 $h_i\le t$ 为负侧，在 $h_i>t$ 为正侧。每个构形上对二维向量取下确界。只用 $\mu$ 在 $I_t$ 的边缘。记 $C_t$ 为下式在实光滑函数上的最小常数，
$$
    \operatorname{Ent}_\mu(g^2)
       = E_\mu\Big[g^2\log\frac{g^2}{E_\mu g^2}\Big]
            \le C_t\mathcal E_t(g),\qquad g=g(\sigma_{I_t}).
                                                                         \tag{2}
$$
此处用**一道**切口及其跨度不超过 $2K+1$ 的邻域。有限维光滑函数可取 $C^1$ 稠密的可数族，常数可测。下面条件足够，
$$
     \boxed{\qquad
       \frac1{\log R}\sum_{t=1}^m \frac1{K+C_t}
                   \longrightarrow\infty\quad\text{于概率}.\qquad}    \tag{3}
$$
概率取匹配实验的全部位置、宽度和报告数值，按原来的两次极限且对所需物理尺度一致。例如取一张独立均匀随机切口，只要 $C_t=o_{\Pr}(L/\log R)$ 就够，因对任意给定小常数，至少半数切口达到相应界的概率趋于一，而 $K\log R/L\to0$。

## 对数导数有界的辅助记录

对一张报告写 $X=U+V$ 分别为两侧的磁量。沿用
$p(w)=c\exp(-\sqrt{1+|w|^2})$。要在[高斯精度分解](lattice-bath.md#一张报告的分解)之外取得有界的辅助得分，可以用一维 Green 函数。令 $k$ 为两坐标独立、每个坐标为两个尺度 $\tau$ 的一维 Laplace 随机数之和的密度，即每个因子为
$$
       \frac{1+|x|/\tau}{4\tau}e^{-|x|/\tau}.
$$
取
$$
       q=(1-\tau^2\partial_1^2)^2(1-\tau^2\partial_2^2)^2p .
$$
$p$ 每阶导数由该阶常数乘 $p$ 控制。固定 $\tau>0$ 充分小，则 $p/2\le q\le2p$ 且 $|\nabla q|\le Cq$。微分项积分为零，$q$ 为概率密度。由一维 Laplace 密度的 Fourier 变换知 $k*q=p$，$k$ 本身也有有界对数导数。

给定 $y,\sigma$，每张报告独立抽一个 $D$，密度为 $k(D)q(y-X-D)/p(y-X)$，在所有切口共用。切口上另给 $T=U+D$。此时原报告与辅助记录的似然为
$$
                     k(T-U)q(y-T-V) ,
$$
给定 $T$ 后精确分开。记 $Z^-,Z^+$ 分别为固定 $T,y$ 时，**辅助记录条件密度**对 $U,V$ 的对数导数。两者有一致常数上界，给定 $\sigma$ 后均值为零。一张窗的两向量可相关，不同窗条件独立。约定给定 $Y$ 后的期望都在 $\mu$ 及这些额外随机数上进行。

## 每层的正预测密度

以 $B=A_-$ 表内端真记录。令 $B_t$ 为本切口全部 $T_j$，$U_t$ 包含第 $t$ 层自旋和 $B_t$。再取[高斯消边](../pressure/diffusion.md#二活动切口的精确能量)
$$
    W_e=\sqrt{\beta\alpha}\,s_i+
                      \sqrt{\beta/\alpha}\,s_k+N_e,\qquad 1\le\alpha\le2
$$
覆盖切口所有边，$i,k$ 分别在负侧与正侧，$N_e$ 独立标准高斯。置 $D_{t,\alpha}=(B_t,(W_e)_e)$。同窗的 $T_j$ 向右经过一层，只增加这一层对它的磁量。因此有
$$
     B-U_t-D_{t,\alpha},\qquad B-D_{t,\alpha}-U_{t+1},
$$
第二条对更远层和 $A_+$ 也成立。理由同[连续切口的预测](lattice-bath.md#连续的切口预测)，给定 $B_t$ 后只余最近邻边跨越，给定 $W_e$ 后它们也消去。

对内端取值 $b$，令 $f$ 为 $D_{t,\alpha}$ 在给定 $B=b$ 时相对于不给定的密度，令 $p_t^b$ 为 $U_t$ 上相同的密度。写
$$
    q_t^b=E[p_t^b\log p_t^b],\qquad
    q_j^b=D_{\rm KL}(P(A_+\mid B=b,Y)\Vert P(A_+\mid Y))
                                        \quad(j>m).
$$
在固定格距上各量对几乎处处的 $b$ 良好。因两区有正距离，可先给定 $B$ 邻层，改变 $B$ 的权比在确定正上下界之间，允许常数依赖有限图和 $Y$。$f$ 及 $p_t^b$ 同样有这样的界。按预测顺序，
$$
           q_t^b\ge E[f\log f]\ge q_{t+1}^b .
$$

沿消边参数变动有精确式
$$
        \partial_\alpha E[f\log f]
              =\frac1{2\alpha} E[f|\nabla_W\log f|^2].              \tag{4}
$$
事实上 $B_t$ 不依赖 $\alpha$。$W$ 的信号为 $M_\alpha$，两份联合密度关于 $\alpha$ 的导数各为其乘 $E[M'_\alpha\mid D_{t,\alpha}]$ 后对 $W$ 的负散度，给定 $b$ 的一份用相应条件均值。对相对熵分部积分得 $f\nabla_W\log f$ 与两漂移差的内积。给定 $D_{t,\alpha}$ 后 $B$ 不影响任一正侧自旋，故两漂移之差等于两份信号条件均值之差除以 $2\alpha$，即 $\nabla_W\log f/(2\alpha)$。信号在固定格图有界，高斯尾使分部积分合法。

## 投回真实自旋

固定 $t,b,\alpha$，置 $P=E[f\mid\sigma]$。$P$ 只读 $I_t$，且
$$
              q_{t+K}^b\le E[P\log P]\le E[f\log f].
$$
这是因为 $U_{t+K}$ 和 $D_{t,\alpha}$ 已无公用的额外随机数，给定原角后独立。将 $P$ 投到 $U_{t+K}$ 恰得 $p_{t+K}^b$。末尾不足 $K$ 层时改用 $A_+$。

对 $P$ 作角微分，边报告用平移微分，窗辅助记录用 $Z_j^\pm$。在 (1) 取
$$
                 v_j^\pm=\frac{E[f Z_j^\pm\mid\sigma]}{2\sqrt P} .
$$
余下只计边项。由 Cauchy、每点边数至多六及 (4)，
$$
     \int_1^2 E_\mu\sum_{i\in I_t}\left|\partial_{\theta_i}\sqrt P-
          s_i'\cdot\sum_{j\in J_t}c_{ji}v_j^{\pm(i)}\right|^2 d\alpha
                           \le C_\beta(q_t^b-q_{t+1}^b).             \tag{5}
$$
具体地，每个边项除去有界的链式系数后为
$E[f\nabla_{W_e}\log f\mid\sigma]/(2\sqrt P)$，平方至多 $E[f|\nabla_{W_e}\log f|^2\mid\sigma]/4$。$P$ 至少为 $C^1$，可用光滑逼近代入 (2)。

至于 $v$，给定原角后以 $f/P$ 对全部辅助随机数加权。原条件下向量 $Z=(Z_j^-,Z_j^+)_{j\in J_t}$ 的每个线性组合 $u\cdot Z$ 均满足
$\log E[e^{u\cdot Z}\mid\sigma]\le C|u|^2$，由独立和各块有界中心化得到。对任意单位 $u$ 用相对熵变分、优化实倍数，得
$$
       |E[f Z\mid\sigma]|^2
                  \le CP E[f\log(f/P)\mid\sigma].
$$
故
$$
       E_\mu\sum_{j,\pm}|v_j^\pm|^2
                 \le C(E[f\log f]-E[P\log P])
                 \le C(q_t^b-q_{t+K}^b).                            \tag{6}
$$
常数与本切口窗数无关。代入 (2)、(5)、(6)，再按 $P(db\mid Y)$ 积分。记 $Q_t=I(B;U_t\mid Y=y)$，$t>m$ 用外端替换 $U_t$。则对每张实际表有
$$
        Q_{t+K}\le C C_t
           \left(Q_t-Q_{t+1}+\frac{Q_t-Q_{t+K}}K\right).             \tag{7}
$$
这里 (2) 甚至只需对上述正密度的平方根按 $b,\alpha$ 积分后成立。

## 从熵到总变差

令 $w_t=1/(K+C_t)$。将 (7) 乘 $w_t$，取任意连续区间 $[u,v]$ 求和。由 $Q$ 递减，各相邻差在第二项至多计 $K$ 次，故
$$
           \left(\sum_{u\le t\le v} w_t\right) Q_{v+K}
                         \le 2C(Q_u-Q_{v+K}).
$$
从头每次取最短区间使权和超过 $2C$，再跳过至多 $K$ 个指标。每段至多付 $2C+2$ 权重，$Q$ 至少折半。因而
$$
      I(A_-;A_+\mid Y=y)
           \le C Q_1 \exp\left(-c\sum_t w_t\right).                 \tag{8}
$$

初始熵满足 $\limsup_{a\to0} E_Y Q_1\le C_A(1+R^3)$。取 $Q_{5/2}$ 外全部原角为 $H$，则 $U_1$ 在给定 $Y$ 后是 $H$ 的降级。故
$$
     E_Y Q_1\le I(A_-;H\mid Y)
             \le I(A_-;H)+I(\sigma;Y).
$$
在 $A_-$ 与 $H$ 间删一张固定比例的立方切口，由[删边比较](../smoothing/collar.md#两次拆边的同点相乘)，未删边的联合律受删边后的乘积概率的常数倍支配，故第一项有常数上界。此处只用有限原格图上的比较，曲率可按增边单调性放回标准柱。第二项先给出独立位置与宽度，取全噪声为参考。单份报告的相对熵至多 $E|X_j|$，因 $\log p$ 为一阶 Lipschitz。由自由二点增边比较及二点极限，各项有统一上极限。期望数为 $O_A(R^3)$。

由 (3)、(8) 及 Markov 不等式，最末条件互信息依概率趋零。总变差有界，按 Pinsker 即得平均条件总变差趋零。相比[慢函数判据](matched.md)，这里只有单张真实后验上的薄壳边缘。代价是 (2) 属于熵不等式。此处尚未由临界 XY 的先验估计推出 (3)。
