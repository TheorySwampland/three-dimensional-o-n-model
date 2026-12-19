# 无限长周期柱的压强与整块预测

三维最近邻铁磁 XY，$\beta_\chi\le\beta\le\beta_m$，取零场无限体积自由态。令
$$
 a_0(m)=m^3(p_{\infty,m,m}-p_\infty)
$$
为一张边长 $m$ 的周期截面上真空绝对首值的偏差，见[单个固定荷](absolute.md)。这里没有把第三个方向也取成有限周期。以下推导使用[平移不变态的分类](../../continuity/state.md)和[从近处的反射范数控制远处的预测](../../continuity/prediction.md)，结论以这些输入成立为前提。

## 结论

任取正偶数 $r$，中心化的实局部观测量 $F$ 支在 $[-r/4,r/4]^3$。记 $M_F(r)^2$ 为将 $F$ 关于距中心 $r$ 的六张坐标面分别反射后，与原 $F$ 配对所得期望的最大值。则
$$
 \boxed{\quad M_F(r)^2\le C\sqrt{a_0(2r)}\,\|F\|_4^2 .\quad}             \tag{1}
$$
常数与支撑内的点数无关。整面 Markov 性使左侧也等于六个远半空间预测的二阶矩的最大值。

特别地，记 $G(x)=\langle s_0\cdot s_x\rangle$，$X_r=\sum_{|x|_\infty\le r}G(x)$。有
$$
 \boxed{\qquad r^3 G(4r e_1)\le C\sqrt{a_0(2r)}\,X_r .\qquad}           \tag{2}
$$
从而若 $a_0(2r)$ 沿某列的所有固定二进倍数都趋于零，则该列的自旋二点函数只能有纯接触极限。下文还说明固定荷绝对首值的边界情形。

## 两次切分保留整条带

转动坐标使达到 $M_F(r)$ 的面为 $x=r$，另两坐标为 $t,y$。先在 $x,y$ 周期边长 $L$、$t$ 无限长的柱上取平稳真空律。$L$ 沿指定整数的倍数趋于无穷。用 $P$ 表示该有限截面的归一化转移，$\psi$ 为正单位真空向量，$H_t=\log\operatorname{Tr}P^{2r}$。记 $\mu$ 为 $0\le t\le r$ 全部自旋的联合律，$\tau$ 为 $t$ 周期 $2r$ 时同一部分的律，则
$$
 D(\mu\Vert\tau)\le H_t.                                               \tag{3}
$$
事实上给定首尾层 $u,v$ 后两者的内部条件律相同，端层密度依次为
$$
 \psi(u)P^r(u,v)\psi(v),\qquad
 e^{-H_t}P^r(u,v)^2 .
$$
在第一律下 $\psi(u)\psi(v)/P^r(u,v)$ 的期望为一，故 Jensen 给出 (3)。

在 $t$ 周期体系中沿 $x$ 方向保留 $k=L/(2r)$ 个条带 $[2ir,(2i+1)r]$，接续的首末间隙均按周期计。每个条带先保留全部 $t,y$。令 $Q$ 为沿 $x$ 的归一化转移，$H_x=\log\operatorname{Tr}Q^{2r}$。以 $\sigma$ 表示把每条的 $x$ 方向各自闭合成周期 $2r$ 后所得条带边缘的直积。原周期律的条带联合边缘记为 $\eta$。有
$$
 \log\int (d\eta/d\sigma)^2\,d\sigma
       =2k H_x-2\log\operatorname{Tr}Q^L\le 2k H_x .                  \tag{4}
$$
确实，各条的端层若为 $u_i,v_i$，两种联合密度的共同部分是 $\prod_i Q^r(u_i,v_i)$。未归一化的剩余因子分别为 $\prod_i Q^r(v_i,u_{i+1})$ 和 $\prod_i Q^r(v_i,u_i)$。取前者全密度的平方除以后者，因 $Q^r$ 对称，只剩 $\prod_i Q^r(v_i,u_{i+1})^2$。积分及归一化给出 (4)。

再把条带的时间限制回 $[0,r]$，记 $\mu$ 下这些条带的总相关熵为 $C_L$，即联合律相对各自边缘直积的相对熵。用数据处理和
$$
 D(\nu\Vert\sigma)\le
 2D(\nu\Vert\eta)+\log\int(d\eta/d\sigma)^2\,d\sigma
$$
得到 $C_L\le2H_t+2k H_x$。该熵不等式可将熵的变分界用于 $\mathbb E_\nu\log(d\eta/d\sigma)$，而总相关熵不超过相对于任一乘积律的相对熵。这是[热迹的条带论证](../../ising-ii/thermal.md)的经典版本，此处只切一次空间方向，保留另一方向的全长及整段时间。

由压强沿任一周期长度不增和固定其它边长后的热力学极限，
$$
 \begin{aligned}
 \lim_{L\to\infty} H_t/L^2
 &=2r(p_{2r,\infty,\infty}-p_\infty)\le a_0(2r)/(2r)^2,\\
 \lim_{L\to\infty} H_x/L
 &=(2r)^2(p_{2r,2r,\infty}-p_{\infty,2r,\infty})
 \le a_0(2r)/(2r).
 \end{aligned}
$$
所以
$$
                 \limsup_L r^2 C_L/L^2\le C a_0(2r).                 \tag{5}
$$

## 沿条带逐块预测

以下先取有界连续 $F$。把相邻两条带分成一组，条带记录记为 $A,B$，共 $k/2$ 组。总相关熵至少为各组内互信息之和。固定充分大偶整数 $K$，令 $L$ 为 $4Kr$ 的倍数。每组中沿 $y$ 在 $y_j=j Kr$ 放置 $J=L/(4Kr)$ 对镜像观测，$0\le j<J$。位置中心的 $t$ 坐标为 $r/2$，$x$ 坐标分别是相邻两条的中心。第一个观测 $F_j$ 是原 $F$ 的平移，第二个 $G_j$ 是关于两中心间整面的镜像，故分别只用 $A,B$。在有限柱律下也各减去自己的均值。设 $\mathcal P_j$ 为 $G_0,\ldots,G_{j-1}$ 的记录，$I_j=I(A;G_j\mid\mathcal P_j)$。链式法则给出 $\sum_j I_j\le I(A;B)$。

用保持 $(A,\mathcal P_j)$ 和 $(G_j,\mathcal P_j)$ 两个边缘、且给定 $\mathcal P_j$ 后独立的律作比较，所得相对熵为 $I_j$。Cauchy 与平方根密度距离界给
$$
 \left|\mathbb E F_jG_j-
 \mathbb E[\mathbb E(F_j\mid\mathcal P_j)\mathbb E(G_j\mid\mathcal P_j)]\right|
 \le 2\|F_j\|_4\|G_j\|_4\sqrt{I_j}.                                  \tag{6}
$$
具体地，把两密度差分为平方根之差与平方根之和的乘积。平方根之差的平方积分至多为相对熵，而在两种律下 $F_j^2 G_j^2$ 的期望均至多为 $\|F_j\|_4^2\|G_j\|_4^2$。

记 $D=Kr/2$。过 $y_j-D$ 及其对置面作周期反射。当前两个块均在正侧，以前的所有记录均在负侧。任一当前观测 $V=F_j,G_j$ 都有
$$
 \|\mathbb E(V\mid\mathcal P_j)\|_2^2\le \mathbb E[V\,\vartheta V].   \tag{7}
$$
在有限时间周期时，可条件在这两张整面上用两侧独立及反射对称。也可对任一负侧有界连续测试用反射 Cauchy，另一反射范数至多为测试的普通二范数。后一证明先让时间周期趋于无穷，再由测试稠密即得 (7)，无需交换无限记录与时间极限。

当 $L\to\infty$ 时，周期柱律的局部极限是平移不变 Gibbs 态，故在所取温区是自由态。此处用[态的分类](../../continuity/state.md)及[磁化阈值](../../continuity/onset.md)。给定 $r,K$，(7) 右端的局部测试在平移后与 $L$ 和 $j$ 无关。于是其上极限至多为 $M_F(D)^2$，对于反射后的 $G_j$ 也一样。由[远预测界](../../continuity/prediction.md)有 $M_F(D)^2\le (C/K)M_F(r)^2$。

平均所有组和所有 $j$ 的 (6)。记录数为 $L^2/(16K r^2)$，$\sum I_j\le C_L$，故由 (5)、(7) 及 Cauchy，
$$
 M_F(r)^2\le (C/K) M_F(r)^2+
            C\|F\|_4^2\sqrt{K a_0(2r)} .
$$
取充分大固定 $K$ 吸收第一项即得 (1)。对固定支撑用连续函数作 $L^4$ 逼近即可放宽到所有所述观测。

## 自旋与固定荷的后果

取 $F=\sum_{|v|_\infty\le\lfloor r/4\rfloor}\cos\theta_v$。由 Wick 上界 $\|F\|_4^2\le C r^3 X_r$。镜像块中任一点与原块中任一点的格距一范数不超过 $4r$。由[轴向与离轴比较](../../infrared/scale.md)每对点的点积关联至少为 $G(4r e_1)$，故 (1) 给出 (2)。固定比例壳层上使用轴向上界和 (2)，再用[滑动红外](../../infrared/scale.md)比较固定倍数的 $X$，即得开头的接触断言。

若对某个固定整数 $q\ge1$ 只有 $\limsup a_q(n)\le0$，且曲率仍无界，取[绝对首值估计](absolute.md)式 (1) 的二进列 $n$。对每个固定整数 $j$ 仍有 $a_{2q}(2^j n)\ge-o(1)$，因为该估计中的 $nu$ 及 $u^2/(nG)$ 同时趋零。由荷的凸性，
$$
 0\le a_0(2^j n)\le 2 a_q(2^j n)-a_{2q}(2^j n)\longrightarrow0 .
$$
因此所有固定比例尺上的 (1) 都退化到零，尤其自旋极限只能是纯接触。上述推导尚未排除这种同时退化，也没有无条件证明临界点的单荷绝对首值不等式。

## 临界的尺度和与有限荷门槛

同一估计给出两个量化结果。以下固定 $\beta=\beta_\chi$，尺度和仅取二进尺寸。由 (2) 及离轴比较，
$$
 \log\frac{X_{2m}}{X_m}
 \le \frac{X_{2m}-X_m}{X_m}
 \le C\frac{m^3 G(m e_1)}{X_m}
 \le C\sqrt{a_0(m/2)}                                                     \tag{8}
$$
对 $m\ge8$ 成立。最后一步取 $r=m/4$，用 $X_{m/4}\le X_m$。对全部比例也有 $\log(X_{2m}/X_m)\le C$。由临界下界 $X_m\ge c m$ 及望远镜求和，
$$
 \sum_{4\le n\le L}\min\{1,\sqrt{a_0(n)}\}\ge c\log L-O(1).
$$
故**只用无限长柱**的压强偏差，也有正下密度的二进尺寸使 $a_0(n)$ 离零有统一距离。

再固定任意正整数 $q$，记 $b_n=\max\{a_q(n),0\}$。对小的 $u>0$ 写 $R=1/u$，$T=R^3 g_\beta(1/R)$。若 $T\ge1$，则
$$
 \boxed{\quad
 T\le C_q\sqrt R\exp\left(C\sum_{R/(4T)\le n\le R}\sqrt{b_n}\right).
 \quad}                                                                  \tag{9}
$$
为证此式，由[绝对首值证明](absolute.md)中的凸共轭界及整数凸性，对所有 $n$ 有
$$
 a_0(n)\le 2b_n+C_q\left(\frac nR+\frac{R}{nT}\right).
$$
由零刚度 $T=o(R)$。令 $m_0$ 是不小于 $R/T$ 的最小二次幂，$m_1$ 是不小于 $R$ 的最小二次幂。对 $m_0\le m<m_1$ 求和 (8)，上式右端括号开方后的各项分别由几何级数控制，得
$$
 cR\le X_{m_1}\le C_q X_{m_0}
          \exp\left(C\sum_{R/(4T)\le n\le R}\sqrt{b_n}\right).
$$
再用 $X_{m_0}\le C(R/T)^2$ 得 (9)。

因此若 $a_q(n)\le0$ 对充分大二进 $n$ 成立，则 $g_\beta(u)=O(|u|^{5/2})$。更一般地，若 $\limsup a_q(n)\le0$，则对每个 $\epsilon>0$ 有 $g_\beta(u)=O_\epsilon(|u|^{5/2-\epsilon})$，因为 (9) 的尺度和为 $o(\log R)$。这些结论需要所写的单荷假设，并未由临界性独立得到。若对同一固定荷有严格负的上极限，[绝对首值判据](absolute.md)已直接给出三次上界。

## 允许荷随尺度增加

式 (9) 可取常数对荷一致。保留 $T=R^3 g_\beta(1/R)\ge1$，对每个 $1\le q\le R$ 都有
$$
 \boxed{\quad
 T\le C\sqrt R\,q^{5/2}\exp\left(
 C\sum_{q^2R/(2T)\le n\le R/q}
       \min\{1,\sqrt{(a_q(n))_+}\}\right).
 \quad}                                                               \tag{10}
$$
若 $T\le q^3$ 这是直接的。否则取不小于 $q^2R/T$ 和 $R/q$ 的最小二次幂分别作 $m_0,m_1$。对 $m_0\le m<m_1$，在 (8) 中用 $n=m/2$ 及
$$
 a_0(n)\le 2(a_q(n))_+
             +\max\{2qn/R,4q^2R/(nT)\} .
$$
最大值开方后的二进和有绝对上界。其余项可截在一，因为每个 $\log(X_{2m}/X_m)$ 一致有界。结合 $X_{m_1}\ge cR/q$ 与 $X_{m_0}\le Cq^4R^2/T^2$，得到 (10)。

特别地，若沿某列 $T\ge R^{1/2+\delta}$，取 $0<\eta<2\delta/5$ 及 $q=\lfloor R^\eta\rfloor$。则在 (10) 的求和区间内，至少有 $c_{\delta,\eta}\log R$ 个二进尺寸使
$$
 a_q(n)\ge c_{\delta,\eta}>0 .
$$
这是对过快发散的一条无条件必要约束，同时也适用于这些尺寸上从一到 $q$ 的每个正荷。

## 可另读一荷能隙

在周期截面上写 $x_n=n E_1(n)$。由[凸共轭比较](../../large-charge/conjugate.md)证明中的式 (3)，在化学势 $E_1(n)$ 处截面增压为零，故
$$
 g_\beta(E_1(n))\le a_0(n)/n^3 .
$$
若 $x_n\ge n/R$，用超二次界从 $1/R$ 比到 $E_1(n)$。因此总有
$$
 x_n\le n/R+2\sqrt{a_0(n)R/(nT)}.                                     \tag{11}
$$
若存在 $0<\alpha\le1$ 使充分大的二进尺寸满足 $a_0(n)\le C x_n^\alpha$，则不需要单个荷的符号假设也能推出 $T\le C'\sqrt R$。事实上在 $R/(2T)\le n\le R$，由 (11) 分别按右端两项中较大的一项估计，得到
$$
 a_0(n)\le C'\big[(n/R)^\alpha+
                     (R/(nT))^{\alpha/(2-\alpha)}\big].
$$
两项开方后都能沿这个区间作二进求和，再用 (8) 即可。固定荷 $a_q(n)\le0$ 蕴含 $a_0(n)\le n E_q(n)\le4q^2 x_n$，故包含于此条件。临界模型的一荷比较假设尚未证明。
