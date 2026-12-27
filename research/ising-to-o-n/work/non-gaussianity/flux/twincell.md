# 每个分离小盒只读一处

**研究推导，待复核。** 使用[双本和实验](twinscan.md)的几何、零场及两份输入。三维 $N=3,4$，原温度偶周期热力学极限，$\rho=1+\eta,\ 0<\eta\le1/100$。这次不用[逐坐标比较](twinbit.md)。按[逐点取位](../reconnect/bit.md)重新构造测量。每个小盒保留一点，不同盒之间留出同阶空带。对异常点对还可以在其周围挖孔。

## 一个没有自适应选择的实验

取 $D/\tau\to0,\ \tau\to0$。令
$$
    n=R^3,\quad b=b_R,\quad Y=n b^2,\qquad
       m=\left\lfloor(Y/\tau)^{1/3}\right\rfloor .
$$
可取 $\tau\ge R^{-1/2}$，送到零的速度任意慢。下文只用 $m=o(R)$，这由 $Y\lesssim R$ 即得。以边长 $3m$ 的周期立方网格，只留每胞中心边长 $m$ 的格盒。网格平移选到所留的 $I_0\subset I$ 具有 $\# I_0\gtrsim n$。每个小盒 $C$ 独立均匀选一格 $J_C$，若在 $I_0$ 中就读一枚符号。给定两个样本及点位，各符号独立且满足
$$
         \Pr(\xi_j=\pm1\mid U)=\tfrac12(1\pm\theta U_j),
          \qquad 0<\theta\le1/(2\sqrt2).
$$
这里 $U=(q+q')/\sqrt2,\ V=(q-q')/\sqrt2$。全部点位和实际符号为 $\mathcal O$。不要求 $(I_0\cap C)$ 填满小盒。不同读点的距离至少 $2m$。

取 $Q^{\mathcal O}_{jk}=x_{jk}^{2\rho}\mathbb E[V_jV_k\mid\mathcal O]/b^2$，用[段平均](stripmass.md#结论)但仅对 $I_0$ 中的 $j,k$ 求和，分母仍用 $n,nt$。则某档
$$
     t\lesssim_{\theta,\eta}\tau^{1/(12\eta)},\qquad
      \tfrac12 t^{1/2+14\eta}\le r\le C,\qquad T=t^{-1+54\eta}
$$
有
$$
      \boxed{\quad
        \mathcal M_{t,r}\big(Q^{\mathcal O}_{jk}
                       \mathbf1_{\{Q^{\mathcal O}_{jk}>T/2\}}\big)
                 \gtrsim_{\theta,\eta}\tau^{-1/2}t^{6\eta}.
            \quad}                                                  \tag{1}
$$
同一结论允许每对只保留该段末面及以前的符号。再删去每对附近任意 $k_0$ 个小盒的符号，门槛可改为 $3^{-k_0}T/2$，下界不变。小盒可依赖点对和随机点位。特别可以删掉两点周围半径 $c m\log^{1/3}(1/t)$ 内所有符号，只将门槛改为 $t^{-1+55\eta}$，其中 $c=c_\eta>0$。

## 用同一全序减速

对 $I_0$ 按面递增，同一面用任意预定次序。每格到达以前只给出同盒更早位置是否被选中。实现时按全序揭晓这些选点指示，不预知后来选择。若同盒早已有选中位置，称该格关闭。对任一未关闭的 $j$，它被选中的条件概率 $p_j$ 至少 $1/m^3\ge\tau/Y$。

在[各列速率 (1)](twinscan.md#先验和速率)中，将活跃列 $j$ 限制到 $I_0$，行 $i$ 及行和中的位置仍取遍 $I$，每列使用到达该点以前的矩。$l=1$ 计入该面**全部**行，包括更早的点。不论关闭与否均计算相同的 $T_{jl}$ 和 $\lambda_j$。只有选中该点时，才以 $\lambda_j/p_j$ 的概率使用符号。此决定在读取符号值以前作出，否则不看。各步只保留已用的符号和此前选点、筛选信息。故后验仍只多出相应的 $1+\theta\xi_j U_j$ 因子。关于 $(q,-q')$ 的格条件成立，见[逐点过滤](../reconnect/bit.md#逐点过滤)。关闭可在同盒其他点上发生，普通后验矩始终用整个已读历史。

读第 $j$ 格时，任意两个读数的后验均值鞅增量的条件协方差为
$$
       d_j\operatorname{Cov}_{<j}(L,U_j)
                    \operatorname{Cov}_{<j}(M,U_j),\qquad
       d_j=\mathbf1_{\{j\text{ 未关闭}\}}
                   \frac{\theta^2\lambda_j}{1-\theta^2\widehat U_j^2}.
                                                                    \tag{2}
$$
这就是[颜色位 (2)](../reconnect/bit.md#逐点过滤)，因过去所见到的选点指示给定以后，未来选点与信号仍条件独立。$R_{ij}=\widehat{V_iV_j}$、$a_i^P=\widehat{P^- V_i}$ 是非负鞅。

由此[交叉费用 (5)](twinscan.md#不同时刻的一份交叉费用)和[截至本面 (6)](twinscan.md#所需的列平方和)仍成立，将时间积分及该面活跃位置求和换成逐点和，$\lambda_j$ 换成 $d_j$，常数可依赖 $\theta$。明确地，最大相关平方至多 $C_\theta\tau$ 由[一位过滤](../reconnect/bit.md#逐点过滤)末尾的对偶估计，同一证明只需 $d_j\sum_i R_{ji}\le C_\theta\tau$。换回 $a^P$ 的误差用每格到达前的 $a_i^P-v_i^P$，对应交叉变差的系数改为 $\mathbf1_{j\prec i}$。于是
$$
 \begin{aligned}
     \sum_j\mathbb E d_j a_j^F a_j^G &\le 2D+C_\theta\tau^2,\\
     \sum_{i,P}\mathbb E\sup_{s\le e_i}|a_i^P(s)-h_i|^2
                              &\le C_\theta\sqrt\tau\,Y .
 \end{aligned}                                                      \tag{3}
$$
$e_i$ 取整面结束。第二行正是本面全计的用途。

每个小盒内，若有 $u$ 个待访问位置，未关闭位置数的期望为 $u-u(u-1)/(2m^3)\ge u/2$。在均匀随机待访问点上，未关闭的概率至少一半。条件于未关闭，$d_j\asymp_\theta\lambda_j$，故由 (3)，$\tau/(Y\lambda_j)$ 依概率趋无穷。分母前三项除以 $Y$ 后的总平均仍有界，因为原图行和可用整个盒上界。因此即使用所有列，不分是否关闭，仍有
$$
   \tau^{1/4}\sum_l t^{-\eta/2} B_t\longrightarrow\infty,\qquad
        B_t=\frac{1}{\sqrt n\,Y}\sum_{j\in I_0}\mathbb E T_{jl}.
                                                                    \tag{4}
$$
这里无须关闭点也发生强减速。

## 只用一次行和付漂移

取 (4) 中满足 $B_t\ge\tau^{-1/4}t^\eta$ 的档。时段、行表及 $z_{Pi}$ 同[无序对密度](twinmark.md)，$\mathcal U_B$ 可给出在段末以前 $I$ 中的全部无序对，未启用点也可给出。每列 $v_j$ 仍用 $K_{ij}^P/T_{jl}$，带上相应的档限制。在段 $B$ 中到 $j$ 格为止累加
$$
                W_j=\sum_{k\in B,\ k\preceq j}v_k U_k .
$$
向量的分量按 $P,i$ 编号。$v_j$ 在是否采用本次符号以前决定，给定这一步以前的历史时全部系数已知。按 (2)，在本步前后计算 $P^-V_i$ 与 $W_j$ 相应分量的后验协方差。每步先加新项，其与 $P^-V_i$ 的协方差给 $v_{Pi,j} K_{ij}^P$。随后更新给漂移
$$
          -d_j K^P_{ij}\operatorname{Cov}_{<j}(W_{j,Pi},U_j).
$$
对漂移的第二因子，直接有
$$
   \begin{aligned}
       |\operatorname{Cov}_{<j}(W_j,U_j)|_{\ell^2(P,i)}
                         &\le\sum_{k\in B} R_{kj}(<j),\\
       \sum_B\sum_{j\in B}\mathbb E d_j
           |\operatorname{Cov}_{<j}(W_j,U_j)|_{\ell^2(P,i)}^2
                         &\lesssim_\theta \tau t^\gamma n Y_t .
   \end{aligned}                                                     \tag{5}
$$
第一行用列长及 $|\operatorname{Cov}(U_k,U_j)|\le R_{kj}$，第二行用速率分母中的段行和，再用 $R$ 的鞅性与薄层初值。同样的估计对[连续和报告](twinmark.md#向量和及漂移)也可直接用，免去兄弟段拆分。漂移的第一因子仍由本档及相邻档的列平方和截断。故[段末公式 (2)](twinmark.md#一个固定的段)保持，$W$ 取此离散版本。

其余估计只在段末给定一份历史后进行。[幅度截断](stripband.md)在完整行表 $I$ 内作消矩平均，列则可在 $I\setminus I_0$ 上补零。[分离格柱](stripcross.md)中固定柱的原图先验矩用整柱上界，删点只减少常数包络。于是[同一薄层 (1)](stripmass.md#结论)对段末的 $R_{jk}$ 成立，位置只在 $I_0$ 求和。段末历史仅为该面以前及本面的点位、符号与独立随机数的函数。按[正密度的嵌入](twintail.md#证明)给出 (1)。

## 挖孔

在给定点位与保留的符号以后，每个另加的符号对先验乘以一份比例介于 $1/2$ 与 $3/2$ 的权。因为被预测的是[原图正密度](twintail.md#原图上的正测度)，删前的条件均值逐点至多为删后的 $3^{k_0}$ 倍。以删前事件中的 $Q^{\mathcal O}$ 为权，放大到删后事件，再条件回去，即给出门槛降低的结论。两点各自半径 $a m$ 内至多涉及 $C(1+a)^3$ 个小盒，取 $a=c_\eta\log^{1/3}(1/t)$ 即可。读点数少的区域并非由相关性好坏选定。当前还没有在孔外的其余所有读点上给出远对矩上界。
