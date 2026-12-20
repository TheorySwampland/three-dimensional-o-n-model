# 只留一根轴的场比较与四阶亏损

取[任意分量球面 Lee–Yang 定理](cone-source.md#实铁磁图)中的实图和任意有限 $N\ge2$。写 $s_i=(X_i,V_i)$，$X$ 轴无场，$V_i\in\mathbb R^{N-1}$ 上允许任意实场和负半定二次项。还允许逐点乘有限多个严格正的 $1+v\cdot V_i$，$|v|<1$，见[平移双曲二次式](charge-face.md#余轴的仿射因子)。以下量都在**同一个**有这些单点权的模型中计算。令 $K_{ij}=\langle X_i X_j\rangle$，对非负非零 $f$ 写
$$
  M=\sum_i f_i X_i,\quad U=\langle M^2\rangle,\quad p_i=(Kf)_i,\quad
  D=U^2-\langle M^4\rangle/3,\qquad C_i=\operatorname{Cov}(M^2,V_i).
$$

## 两个比较

有 $K_{ij}\ge0$ 及
$$
 \boxed{\qquad
    \|\operatorname{Cov}(s_i,s_j)\|_{\rm op}=K_{ij},\qquad
    D\ge0,\qquad \sum_{i:f_i>0}\frac{f_i}{p_i}|C_i|^2\le 2D .
 \qquad}                                                             \tag{1}
$$
对第一式允许把任意有限多点的 $V_i$ 精确固定。也可只固定其任意若干正交投影，方向可随点变。第二项及最后的估计对连续极限在分母正的指标上保留。在固定全部 $V_i$ 后每点只剩一个符号。

第一式将[实平面场的三分量比较](../dimer-hit/cubic/planar-qubit.md)推广到余维一，特别可直接用于[有限符号块 (4)](../os/vector/patch.md#一次固定平面外坐标)。最后的估计与[正交观测的二次型 (2)](../large-charge/conditionplane.md#一个带外场的二次型)相比，常数从一变成二，但可以观测整组 $N-1$ 个坐标，包括圆周模型。

### 锥方向的实 Rayleigh 比较

用 $h_i=-\mathrm i x_{i0}$ 为 $X$ 源，$x_i'$ 为 $V$ 源，记实多项式逼近为 $P$。对任意两个闭锥方向 $a,b$，在非零实基点
$$
                           D_aD_b\log P\le0 .                        \tag{2}
$$
确实先把两方向取在开锥中，只引入这两个方向上的标量变量。第一变量的对数导数在它取实值、第二变量取上半平面值时虚部非正，由关于第一变量的根均在闭下半平面可见。第二变量从正虚方向趋向零，得 (2)。实特化不恒零由基点保证。再取方向极限即可。这里和下文的对数导数均按局部分支理解。

令所有 $x_{i0}=0$。在点 $i,j$ 取方向 $(1,v),(1,w)$，其余点速度为零，$v,w$ 可在单位球中任取。将 (2) 传至配分，$X$ 整体反号使交叉项消失，得到
$$
                  \operatorname{Cov}(v\cdot V_i,w\cdot V_j)\le K_{ij}.
$$
这也证明 $K$ 逐项非负。$X$ 分量本身取到等号的算子范数。固定投影时在相应点用负平方势逼近，有限图中直接取极限。具体地，单点先验在给定投影值后剩余坐标均匀分布在相应球面，其半径连续，到边界取点质量。将各单点先验分别归一后，其余因子有界连续且正。

### 实根处的权重

先取 $f$ 严格正。固定实空间场，让 $x_{i0}=t f_i$。在没有仿射因子时，逼近 $P$ 在这些变量上是偶的实根多项式，$t=0$ 处非零（取充分靠后的逼近），且 $t$ 的次数达到总次数。最高次项直接来自各个单点的最高次幂。

若使用仿射因子，在[乘权公式](../longitudinal-zero/symbol.md#每个点单独消去一个波算子)中暂时不给辅助变量取零，而将每个用于平移二次式的辅助变量都取为 $\epsilon t e_0$，$\epsilon>0$，其余参数不变。于是所有时间速度都正，时间方向的最高项不消失，共同反转时间变量的偶性仍在。先在包含辅助点的整个变量表上计算下列各式，随后送 $\epsilon\downarrow0$。在这一极限前不使用随机变量解释，仅用实根性质和全时间偶性。之后再取[乘权极限](../longitudinal-zero/symbol.md#闭包)。

设 $\rho>0$ 遍历正根，重数为 $m_\rho$，下式的 $i$ 遍历全部变量块，辅助点的速度也记入 $f$。对 $D_{i0}\log P$ 和 $\nabla_{x'_i}\log P$ 作为 $t$ 的有理函数，记在 $+\rho$ 的留数分别为 $w_{\rho i}$ 和 $b_{\rho i}$。有
$$
      |b_{\rho i}|\le w_{\rho i},\qquad
      \sum_i f_i w_{\rho i}=m_\rho .                                  \tag{3}
$$
事实上每个方向 $(1,v)$ 的对数导数在上半平面虚部非正，同 (2) 的证明。实极点只能为简单极点且留数非负。令 $v$ 取整个单位球即得第一式，第二式由关于 $t$ 的对数导数给出。在 $-\rho$ 处两种留数分别为 $w_{\rho i},-b_{\rho i}$。没有多项式部分，因为每个分子次数低于分母。

用下标 $P$ 表示由对数导数定义的对应量。由单变量展开和 (3)，
$$
 \begin{aligned}
 U_P&=-\partial_t^2\log P|_0=2\sum_\rho m_\rho/\rho^2,\\
 D_P&=-\tfrac13\partial_t^4\log P|_0=4\sum_\rho m_\rho/\rho^4,\\
 p_{Pi}&=-\partial_t D_{i0}\log P|_0=2\sum_\rho w_{\rho i}/\rho^2,\\
 C_{Pi}&=-\partial_t^2\nabla_{x'_i}\log P|_0
                               =4\sum_\rho b_{\rho i}/\rho^3.
 \end{aligned}
$$
对任意向量表 $g$，辅助点上取零，Cauchy 给
$$
 \begin{aligned}
   \big|\sum_i g_i\cdot C_{Pi}\big|^2
      &\le 16\left(\sum_{\rho,i}\frac{f_i w_{\rho i}}{\rho^4}\right)
               \left(\sum_{\rho,i}\frac{|g_i|^2 w_{\rho i}}{f_i\rho^2}\right)\\
      &= 2D_P\sum_i\frac{p_{Pi}}{f_i}|g_i|^2.
 \end{aligned}                                                        \tag{4}
$$
按上面所述顺序取极限，得到真正的自旋量，辅助点不再出现。若部分 $f_i=0$，取这些点 $g_i=0$ 后令相应的 $f_i$ 趋零即可。其余点 $p_i\ge K_{ii} f_i>0$。代 $g_i=f_i C_i/p_i$ 就证明了 (1)。

## 同时记录所有正交坐标

取任意零场有限球面铁磁图，$U=1$，初始 $D=d$。在所有 $f_i>0$ 的点，用[带噪记录 (3)–(4)](../large-charge/conditionplane.md#同时观测所有格点)的布朗观测，现取 $V_i$ 的全部 $N-1$ 个坐标。令 $p_i(t)$ 为在已经读到的记录 $\mathcal F_t$ 下计算的 $p_i$，置
$$
   \delta=\frac1{\sum f_i^2},\qquad
   \lambda_i(t)=\frac1{\delta+p_i(t)/f_i},\qquad
   dL_i=\sqrt{\lambda_i(t)}V_i\,dt+dB_i .
$$
$B_i$ 是独立的标准布朗运动。对每个 $T>0$，
$$
 \boxed{\begin{aligned}
    \operatorname{Var}\mathbb E[M^2\mid\mathcal F_T]
                            &\le (e^{2T}-1)d ,\\
    \mathbb E\Big|\sum_i g_i\cdot V_i-
       \frac1T\sum_{i:f_i>0}\int_0^T
                     g_i\cdot\frac{dL_i}{\sqrt{\lambda_i(t)}}\Big|^2
                            &\le 2/T\qquad (|g_i|\le f_i).
 \end{aligned}}                                                       \tag{5}
$$
这里用同一份记录，$g$ 是任意事先指定的实向量表。后验是 (1) 允许的线性和负平方权，故后验 $U_t$ 的鞅平方变差率为 $\sum_i\lambda_i |C_i(t)|^2\le 2D_t$。由 $\mathbb E D_t=d+\operatorname{Var}U_t$ 积分得第一式。第二式用 $\sum f_i^2/\lambda_i=1+U_t$ 和 Itô 等距。过程构造、似然归一和鞅微分均同所引证明。

也可在每点只作一次二元报告。在第 $i$ 点选定单位向量 $v_i$，独立指数钟响时读 $Y_i\in\{-1,1\}$，给定自旋时其均值为 $c\,v_i\cdot V_i$，$0<c<1$。未响点的瞬时速率取 $\lambda_i(t)$，随已知记录更新，已响点关闭。等待本身不给自旋附加似然，报告只乘仿射权。一次报告导致的 $U_t$ 条件增量二阶矩为
$$
          \frac{c^2 (v_i\cdot C_i(t-))^2}
               {1-c^2\langle v_i\cdot V_i\rangle_{t-}^2}.
$$
故 (5) 第一行仍成立，只把指数 $2T$ 换成 $2c^2T/(1-c^2)$。允许让同一点多次报告，每次噪声独立，各向量可在报告前按已有信息确定。总强度仍被点数乘 $1/\delta$ 控制，无爆炸。两个观测结论都不保证去掉噪声后对整个正交投影仍有同一预测界。
