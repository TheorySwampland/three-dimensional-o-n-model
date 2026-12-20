# 任意有限分量的重叠指数矩与双向访问差

取任意有限零场铁磁单位球面图，$2\le N<\infty$。边权非负、无自环，允许不连通，所有自旋自由积分。令 $G_{ij}=\langle s_i^1s_j^1\rangle$。对两个独立副本 $s,s'$ 及 $h_i\ge0$ 置
$$
 B^2=\sum_{ij}h_i h_j G_{ij}^2,\qquad
 O=\sum_i h_i s_i^1 {s_i'}^1,\qquad W=\sum_i h_i s_i\cdot s_i'.
$$
则有只依赖 $N$ 的常数 $C_N,c_N>0$ 使
$$
 \boxed{\quad
 \log\mathbb E e^{tO}\le \log\mathbb E e^{tW}
 \le C_N t^2 B^2\quad (|t| B\le c_N).\quad}                          \tag{1}
$$
特别地[访问差 (1)](visitresponse.md)中余下的尺度 $L$ 对所有有限 $N\ge4$ 都满足 $L\le C_N B$。这里获得的是与二阶矩相称的固定指数矩半径，没有得到整个高斯极点以内的最优行列式上界。

## 四腿足够的压强微分

以下先在任一有限铁磁球面图上取逐项非负的对称矩阵 $H$，允许非零对角。设
$$
 Q=\sum_{ij}H_{ij}s_i\cdot s_j,\quad
 P(t)=\log\mathbb E e^{tQ},\quad
 G_t(i,j)=\mathbb E_t s_i^1s_j^1,\quad
 b_t^2=\operatorname{tr}(H G_t H G_t),\quad m_t=P'(t).
$$
此处 $\mathbb E_t$ 表示加权 $e^{tQ}$ 后归一的平均，取 $t\ge0$。每条无向边增加 $2tH_{ij}$，对角只改变归一因子，所以 $G_t$ 仍是零场铁磁图的单分量二点。$m_t=N\operatorname{tr}(H G_t)\ge0$。以下假设 $H\ne0$，则由单分量非退化有 $G_t$ 正定和 $b_t>0$。

由[四腿比较 (1)–(2)](../continuity/cut.md)，任意四个标签、任意分量有
$$
 0\le \mathbb E_t s_i^\alpha s_j^\beta s_k^\gamma s_l^\delta
 \le 2\big[G_t(i,j)G_t(k,l)+G_t(i,k)G_t(j,l)+G_t(i,l)G_t(j,k)\big].
                                                                         \tag{2}
$$
确实由正链权把四腿全部改为第一色只会增大。此时矩是三种配对系数之和，四腿比较对其中任意两个给出不超过相应两个二点乘积之和的两倍。相加除二即得 (2)。因此
$$
 0\le m'_t=P''(t)=\operatorname{Var}_t Q
 \le\mathbb E_t Q^2\le 2m_t^2+4N^2 b_t^2.                           \tag{3}
$$
这一步保留 $m_t^2$，不需要两个点积的截断关联满足常数倍的跨组配对上界。

令 $A_t=H G_t H$，其元素非负。沿用[无迹二次场的平方和微分](tensorpressure.md)的思想，利用迹的循环性得
$$
 (b_t^2)'=2\operatorname{Cov}_t(F_t,Q),\qquad
 F_t=\sum_{ij}(A_t)_{ij}s_i^1s_j^1 .
$$
这里 $F_t$ 只用当前 $t$ 下的系数。由 (2)
$$
 \mathbb E_t F_t^2
 \le 2\left[(\operatorname{tr} A_tG_t)^2+2\operatorname{tr}(A_tG_tA_tG_t)\right]
 \le 6b_t^4.
$$
末步将第二迹写为实对称矩阵 $G_t^{1/2}H G_t^{1/2}$ 的四次幂迹。该矩阵可有负特征值。于是
$$
 |b_t'|\le \sqrt6\, b_t\sqrt{m'_t}.
$$
取 $u_t=m_t+N b_t$。由 (3) 得 $u_t'\le C u_t^2$，其中 $C$ 可取绝对常数。特别地 $t u_0\le1/(2C)$ 时 $u_t\le2u_0$，从而
$$
 0\le P(t)-t m_0\le 8 t^2 u_0^2.                                    \tag{4}
$$
这对一般 $H$ 也成立，但 $m_0$ 可能远大于 $N b_0$。关键应用正好有 $m_0=0$。

## 独立系统之间的任意核

把两份零场有限铁磁系统视为不交并，允许图和耦合不同，单分量协方差分别为 $G,G'$。取任意实矩阵 $D$，按行列在两系统上编号，$|D|$ 逐项取绝对值。取
$$
 H=\tfrac12\begin{pmatrix}0&|D|\\|D|^{\mathsf T}&0\end{pmatrix},\quad
 G_0=\begin{pmatrix}G&0\\0&G'\end{pmatrix},\qquad
 b_0^2=\tfrac12\operatorname{tr}(G |D|G' |D|^{\mathsf T}).
$$
$Q=\sum_{ij}|D_{ij}|s_i\cdot s_j'$，由独立性 $m_0=0$。式 (4) 即在 $|t|N b_0\le c$ 给出 $\log\mathbb E e^{t Q}\le8 N^2 t^2 b_0^2$，负参数由整体反转第二份自旋得到。任意固定两个分量的 $\sum D_{ij}s_i^\alpha{s_j'}^\beta$ 的指数矩不超过该上界中的点积指数矩，因为可分别旋转到第一轴，按偶阶展开取绝对值，所有坐标矩由正配对非负，保留第一色的项只是点积展开的一部分。点积本身也可用带符号的 $D$。取 $D=\operatorname{diag}(h)$，两系统相同，即证 (1)。在固定小参数处使用 $e^{|x|}\le e^x+e^{-x}$，再由凹幂 Jensen 缩小参数，得到 $L\le C_N B$。

## 磁场亏损的统一推论

按[一条链与同图两条链](visitresponse.md)的记号，$\langle M_X^2\rangle=1$，$f\ge0$，$d=1-\langle M_X^4\rangle/3$。$p_i$ 是同窗两端系统的一条开放链访问 $i$ 的概率，$a_i,b_i$ 是同窗四端系统中恰有一条、两条都访问的概率。定义
$$
 R_i=p_i-(1-d)\left(\frac{a_i}{2}+\frac{N+2}{N+4}b_i\right).
$$
由该文 (1)–(2) 及本页 (1)，对任意有限 $N\ge2$ 和任意实 $h$，
$$
 \boxed{\quad
 \left|\sum_i h_i R_i\right|^2
 \le C_N d\sum_{ij}|h_i h_j|G_{ij}^2 .\quad}                          \tag{5}
$$
先对 $h\ge0$ 使用两种相反倾斜，$N=2,3$ 时直接用该文的相对估计。一般权分正负两部分即可。特别地，对任意有限集合 $D_0$ 取 $h_i=1_{D_0}(i)R_i$，
$$
 \sum_{i\in D_0} R_i^2\le C_N d
 \left\|(G_{ij}^2)_{i,j\in D_0}\right\|_{\ell^2\to\ell^2}.
$$
相对于[独立相遇的一泡界](wirebubble.md)，这里一泡前面直接出现四阶亏损，且没有对数损失。代价是左侧为单链和同图两链的补偿差。不能用 $p_i$ 或 $b_i$ 单独替换 $R_i$。

在三维周期磁化率端点的[任意分量构造](../continuity/endpoint.md)中，先固定 $D_0$ 和窗取热力学极限。$R_i$ 可完全通过[拆点公式](visitresponse.md#四枚外腿的拆点恒等式)中的四、六腿矩读取，无须假设整条路径收敛。再让非负光滑磁窗按宏观尺度 $R$ 增长，取 $D_0=Q_R$。平移不变性把算子范数控制在 $\sum_{Q_{2R}}G_{0i}^2$ 以内。因此若补偿差的平方和沿一列占这一普通泡图的固定比例，即有一致正亏损，并由[四点刚性](../dimer-hit/rigidity.md)推出非高斯重构。XY 也可取 $\beta_\chi$ 自由态。有限图结论 (1)–(5) 不使用临界性。临界格点下尚未得到这一比例下界。
