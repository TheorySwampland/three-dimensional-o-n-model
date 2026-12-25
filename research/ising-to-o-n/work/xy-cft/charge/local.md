# 依观测精度选取参考协方差的作用范围

承接[混合观测](mixed.md)。在自由态的磁化率端点 $\beta_\chi$ 假设有非零全格距极限，$a_r^2=\langle s^1_0s^1_{re_1}\rangle$ 正则变化，$1/2<\Delta\le3/4$。取[一臂改进](soft.md)的 $\theta=(1-\delta)/2$，令
$$
 Z_d(r)=r^d a_r^2,\qquad
 \Xi(r)=1+\sup_{1\le l\le r}(l/r)^\zeta\mathcal T_l^{\,1-\delta},
 \qquad 0<\zeta<2(1-\Delta).
$$
这里 $\mathcal T_l$ 一直是**单份自由侧壁标准柱**的固定端曲率。

## 结论

考虑边长至少 $10r$ 的周期长方体，或单份标准柱删去两端固定面后分别加相应的非负纵场。也可取普通自由子图及非负纵场。用 $D$ 表示观测表，要求它与场的支撑及另行给定的真自旋记录 $V$ 均相距至少 $4r$。$V$ 也可为空或经过额外独立通道。$d=3$ 时 $D$ 任意，$d=2$ 时它只占固定多个时间层。给出
$$
               Y=\sqrt\lambda\,s_D+N,\qquad
             0\le \lambda\le t_0/Z_d(r),
$$
其中 $N$ 为独立标准高斯，$t_0$ 固定。$J$ 只同时旋转 $Y$ 各点的两个分量。则

$$
 \boxed{\qquad
 I(Y:V)+ I_J(Y,V)\le
   C\frac{|D|}{r^d}\left[\Xi(r)+\Lambda_d(r)\right] .
 \qquad}                                                           \tag{1}
$$

$\Lambda_d$ 是[四步卷积的二进和](mixed.md#定理)，除了 $d=2,\Delta=3/4$ 外一致有界。常数不含观测表所在盒与 $r$ 的比值。式 (1) 还允许 $J$ 在相距至少 $4r$ 的多个区域中给出不同角速度，速度绝对值均不超过一。

## 固定端的增长精度

令 $R$ 是标准柱曲率的纪录，$T=\mathcal T_R\ge1$，取 $D$ 距两端至少 $cR$。给出体积报告，精度 $\lambda=t/X_R$，$X_R\asymp Z_3(R)$ 为全格零场点积盒和。任取 $2\Delta<p<2$，$1\le t\le R^{3-p}$，有
$$
         \boxed{\quad I_J(Y)\le C_p (|D|/R^3)
                            t^{3/(3-p)} T^{1-\delta}.\quad}         \tag{2}
$$
这里没有在场支撑上取导数。恰因两端同角，旋转全部观测与改变共同端角是同一个试验。证明只须在 (1) 取 $r\asymp c_1R t^{-1/(3-p)}$，$c_1$ 足够小，若右端有界则取 $r=1$。由正则变化，$t X_r\le C_p X_R$，故 (1) 适用。这把[全局匹配的精度代价](../pressure/lock.md#一精度可以增长)从 $t^6$ 降至任意略大于 $t^{3/(3-2\Delta)}$ 的幂。

在[两枚二值端标](report.md)的试验上，角为 $\pm T^{-1/2+\rho}$，$0<2\rho<\delta$。于是假想 $T\to\infty$ 时，对任意

$$
                  0<\gamma<(1-2\Delta/3)(\delta-2\rho)
$$

均可先取 $p$ 充分靠近 $2\Delta$。在 $t=T^\gamma$ 的**全部中段**报告后，端标均值的后验平方期望仍为 $O(T^{-\kappa})$，其中 $\kappa=\delta-2\rho-3\gamma/(3-p)>0$。这由 [Hellinger 平方估计](../pressure/lock.md#一精度可以增长)直接代入 (2) 得到。若只观测厚度为 $O(r)$ 的完整分隔带，$|D|/r^3\lesssim(R/r)^2$，上面的 $\gamma$ 范围还可放宽到 $\gamma<(3-2\Delta)(\delta-2\rho)/2$，相应取 $\kappa=\delta-2\rho-2\gamma/(3-p)$。这里取 $\gamma$ 还须使 $T^\gamma\le R^{3-p}$，由 $T\le C R$ 及严格的上界可保证。

## 参考的构造

以 $\mathcal G$ 表示删去硬端之后、保留全部普通边的原图。用直径 $\le r/4$ 的立方体作平方和为一的非负光滑分割 $\varphi_k$，每点落在固定个支撑中，格点 Lipschitz 常数为 $C/r$。在每个支撑外加半径 $r/2$ 的缓冲，和 $\mathcal G$ 相交取自由子图；相应单分量零场协方差为 $G_k$。只需考虑与 $D$ 相交的支撑。设
$$
       G(i,j)=\sum_k\varphi_k(i)\varphi_k(j)G_k(i,j),\quad
                  A=G\otimes I_2 .
$$
这是 $D$ 上的半正定矩阵，作用范围至多 $r/4$，并与上述 $J$ 对易。用 $g_{ij}$ 表示全格自由单分量二点，所用位移均在普通坐标盒中取得。由 $0\le G(i,j)\le g_{ij}$ 和行和，$\|A\|\le C Z_d(r)$。对 $M=\mathbb E s_D s_D^{\mathsf T}$，由原纵场非负及 Ginibre，
$$
                         \operatorname{Tr}AM\ge\operatorname{Tr}A^2.
                                                                    \tag{3}
$$
确实，两色相加只读点积，而每个缓冲盒的自由点积都可增边增场到原图。这里用未条件化的 $M$。

取 $\Delta<b<1$ 满足 $2b<d$ 及 $2(b-\Delta)>\zeta$。由正则变化和[一臂上界](soft.md#一臂与软场)，在距给定正边界 $s\le r$ 的点上有
$$
        m_i\le C a_r (r/s)^b \sqrt{\Xi(r)}.                         \tag{4}
$$
靠近侧壁可补齐缺点。若 $s$ 有界则由单点上界得到。将半径与 $r$ 成固定比例、包含 $i,j$ 且留有固定比例余量的盒外全部固定到第一轴，保留原有的侧壁缺点，得到
$$
         \mathbb E s_i\cdot s_j
                   \le 2g_{ij}+C a_r^2\Xi(r)
                         \qquad (|i-j|\le 3r/4).
$$
因两点积在带场图上至多为撤场二点加均值之积。由[四步卷积](mixed.md#平滑分块及四步卷积)，固定根后只需三步求和，故
$$
       \operatorname{Tr}(A^4+A^3 M)
          \le C\frac{|D|}{r^d}Z_d(r)^4
                        [\Lambda_d(r)+\Xi(r)].                     \tag{5}
$$
其中第二个迹中 $A^3$ 的支撑在距离 $3r/4$ 内，均值项每根只付 $C a_r^2\Xi(r) Z_d(r)^3$。

## 局部重叠

如[给定远端后的对齐](mixed.md#条件化后再对齐)，给定 $V$ 后抽两份独立的 $S,S'$，$S=s_D$。令 $0\le u\le 3t_0/Z_d(r)$。对每一个 $i\in D$，选半径 $r_0\asymp c_2 r$ 的小盒，$c_2$ 固定充分小，$d=2$ 时调整时间半长以避开所选层。先在多余的普通格点仍缺失的原图上取此盒。把该盒中的自由单分量二点限制到所选位置，记为 $\widehat G_i$。则每个竖边在重叠增压导数中的贡献至多
$$
 C a_r^2 \Xi(r)+2u(\widehat G_i^2)_{ii}
                        +C u^3(\widehat G_i^4)_{ii}.               \tag{6}
$$
这是[局部竖边计算](subtraction.md#重叠中只保留一次穿层的项)，其中均值上界使用 (4) 代替全纪录。具体地，几何级数保留离盒边权 $(r_0/s)^b$，$s$ 是到外面固定点的距离；按[离边加权行和](posterior.md#两个周期切口)，$d-2b>0$ 即可。仅估均值时可补足侧壁缺点。若 $r$ 有界，所需结论直接用观测信号有界，故可假设 $r$ 足够大。

对二次项，有 $\widehat G_i(i,j)\le G_k(i,j)$，只要 $\varphi_k(i)>0$，因小盒完全位于该缓冲盒内。故以 $l_{ij}=1+|i-j|$ 有
$$
    \widehat G_i(i,j)-G(i,j)
       \le C(l_{ij}/r)^2 g_{ij} \qquad(j\text{ 在小盒内}).
$$
这一步直接由平方分割，免去比较两张无穷图。因 $d+2-4b>0$，平方差正部按距离求和得
$$
 \sum_{i\in D}(\widehat G_i^2)_{ii}
         \le \operatorname{Tr}G^2+C (|D|/r^d)Z_d(r)^2 .
$$
四次项由 (5) 的同一逐根求和上控。积分 (6)，在 $u\le3\lambda$ 有
$$
 \log\mathbb E[e^{u S\cdot S'}\mid V]
 \le\tfrac12 u^2\operatorname{Tr}A^2
                +C\frac{|D|}{r^d}[\Lambda_d(r)+\Xi(r)] .
$$
这里先取 $V$ 为真角表。对每张表用[后验双抽样](posterior.md#一般报告)再平均，结合 (3)、(5)，即得报告对 $\mathcal N(0,I+u A)$ 的平均条件相对熵上界。由于 $u\|A\|\le C_{t_0}$，再用[匹配参考的旋转估计](../pressure/rotation.md)没有额外精度损失。这证明 (1)。

若 $r=2^k$，$\Xi(r)$ 可用 $1+C\sum_{l=0}^{k-4}2^{-\zeta l}\mathcal T_{2^{k-l-4}}^{1-\delta}$ 上控。事实上 $s\in(2^{k-l-1},2^{k-l}]$ 时，用[片与环带比较](../../lee/spectrum.md#较短柱体与纪录半径)把标准柱第一端拆成有界多片，半径取 $2^{k-l-4}$。故较早的峰值只以几何权进入 (1)。
