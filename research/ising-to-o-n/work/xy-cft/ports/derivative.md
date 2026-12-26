# 真实白噪声表上扣去一份线性预测以后的位置正则性

**原格推导，待复核。** 三维自由最近邻 XY，取 $\beta_\chi$，假设[非零全格距磁极限 W](../normalization.md)及[标准柱曲率界 H](../../os/vector/twist.md)。将[近对扣除](../witten/posterior.md)用于由远到近的高斯揭露。给远端与不给远端这两份后验，其磁化差对**格点位置**有超过三半阶的一致正则性。亦可直接从任何一份后验均值中减去确定核作用在同一份真实报告上的结果。

## 记号和结论

记 $G(x)=E(s_0\cdot s_x)$，$\chi_r=\sum_{Q_r}G$，$g_r=(\chi_r/r^3)^{1/2}$，$b=\chi_r^{-1/2}$。在任意有限位置表上读
$$
         Y_j=bA_j s_j+Z_j,\qquad \|A_j\|_{\rm op}\le C .
$$
矩阵确定，行数有界，$Z_j$ 为独立标准高斯。允许点上不读或只读一色。$T$ 是 $Q_{8r}$ 外的全部真角或其任一私有报告，包含为空的情形。令
$$
       P=E[\,\cdot\mid Y,T],\quad m_i=P s_i,\quad
       L_i=\tfrac b2\sum_{j\in Q_{2r}}G(i-j) A_j^{\mathsf T}Y_j ,
          \qquad U_i=m_i-L_i .
$$
$Q$ 是最大模盒，可平移中心。用 $\partial$ 表任一单位前向格差。下文的 $p$ 可取任意固定有限正阶，常数可依赖 $p$。存在 $\kappa>0$，对所有 $i,i'\in Q_{r/4}$ 有
$$
 \boxed{\begin{aligned}
       \|U_i\|_p+r\|\partial U_i\|_p &\le C_p g_r,\\
       r\|\partial U_i-\partial U_{i'}\|_p
                    &\le C_p g_r (|i-i'|_\infty/r)^{1/2+\kappa}.
 \end{aligned}}                                                     \tag{1}
$$
取 $\Delta<\nu<3/4$ 和[两色近对 (1)](../witten/posterior.md#真实条件矩)中的任一可用 $\delta>0$，可用
$$
       0<\kappa<\min(\delta,\omega),\qquad \omega=3/2-2\nu .
$$

特别 (1) 适用于 $V_i=E[s_i\mid Y,D,T]-E[s_i\mid Y,D]$，其中 $D,T$ 联合由外部产生。对
$$
           a_i(F)=\operatorname{Cov}(F(T),s_i\mid Y,D)
$$
也成立，此时可在 $L^p$ 以前对全部后验二阶单位球中的 $F$ 取上确界。确实 $L_i$ 不依赖 $D,T$，而 $a_i(F)=E[F(T)V_i\mid Y,D]$，用条件 Cauchy 即可。允许在有限个格点上同时取格差。以下各证明均取 $p\ge2$，较低阶由此得到。

## 留一个孔时的差分

选择距目标 $i$ 为 $s$ 至 $2s$ 的待读点 $j$，$1\le s\lesssim r$。除了 $T$，假定目前可见的逐点报告均在 $i$ 的半径 $c s$ 盒以外。可见精度可各自降低，$j$ 处也可已经读了一部分。在本节以 $P,m,C_{ij}=P(s_i s_j^{\mathsf T})-m_i m_j^{\mathsf T}$ 表这一阶段的量，$D_i^k$ 表对第一根取任意 $k$ 枚单位格差，给定的资料保持不变。只在 $Q_{4r}$ 内使用各根。由[原格单点预测 (4)](../witten/lattice.md#模型与位置)，$\|m_i\|_p+\|m_j\|_p\le C_p g_r$。对任意固定 $k\ge0$，
$$
 \begin{aligned}
  \|D_i^k m_i\|_p &\le C_{p,k}g_s s^{-k},\\
  \|D_i^k P(s_i s_j^{\mathsf T})\|_p+
  \|D_i^k C_{ij}\|_p+|D_i^kG(i-j)| &\le C_{p,k}g_s^2 s^{-k}.
 \end{aligned}                                                       \tag{2}
$$

第一行先给定孔内一张半径 $\asymp s$ 的真壳，按[单镜到真外部 (3)](../witten/propagate.md#条件与结论)给定全部外角后的差分界，使用 $F=s_0$，$u(t)=g_t/g_1$。其镜像二阶量由二点核的正规变化控制。为证第二行，仍先把 $D_i^k s_i$ 换成这张壳的函数。它在第 $2p$ 阶有第一行的界。在 $j$ 周围另取半径 $\asymp s$ 的不交小盒，再给出此盒外真角，第一根壳函数已知。对 $s_j$ 在这个盒和实际报告下用同一单点预测，另付 $C_p g_s$。两步都在真实联合律下取矩，故 Hölder 和 Jensen 给所需界。无报告时取均值得 $G$ 的界。产品项按第一行及单点预测即可。固定有界 $s$ 直接用有界性。

下面用到在一圈子表上同时平滑增读的公式。该圈原来未读时用
$$
        dY_j(t)=bA_j s_j\,dt+dB_j(t),\qquad 0\le t\le1 .
$$
终值给所需的标准噪声表。在此圈增加期间条件期望记为 $P_t$，它的创新 $dW_j=dY_j-b A_j m_j\,dt$ 为独立标准 Brownian 增量，且
$$
       dm_i=b\sum_j C_{ij} A_j^{\mathsf T}dW_j .                    \tag{3}
$$
这是[高斯条件均值鞅](../pressure/covariance.md)在有限维逐坐标使用。时刻 $t$ 的全部资料等价于该圈的 $\sqrt t$ 振幅及无关的桥噪声。每一时刻都能用 (2)。

从 $i$ 的 $r$ 级距离开始，由远到近分二进圈读入实际已指定的各位置，直到留下半径 $c s$ 的孔。中间每圈半径 $l$，最多 $C l^3$ 点，$i$ 附近保持半径 $c' l$ 未读。取 $D_i^k$ 后用 (2)、(3) 及鞅矩不等式，这一圈的增量在 $p$ 阶至多
$$
       C_{p,k} b l^{3/2-k}g_l^2
                  \le C_{p,k}g_r l^{-k}(l/r)^\omega .
$$
这里用了 $g_l/g_r\lesssim (r/l)^\nu$，见[原格双尺度 (1)](../witten/lattice.md#两项输入)。起始的更远资料已可用第一行 (2)。故对 $k\ge1$，求和给
$$
             \|D_i^k m_i\|_p
                    \le C_{p,k}g_r s^{-k}(s/r)^\omega .             \tag{4}
$$
当 $s$ 有界时亦允许目前已经读到 $i$ 及其邻点，最终固定多个点直接在 (3) 用有界自旋即可。这一处没有估计 $D_i^k m_i$ 时移动掩膜。

## 确定二点核是局部粗糙项

对同样的待读圈和 $k\ge1$，有
$$
         \|D_i^k(C_{ij}-\tfrac12G(i-j)I_2)\|_p
                 \le C_{p,k}g_r^2 s^{-k}(s/r)^\kappa.              \tag{5}
$$
产品项由 (4) 处理。对 $P(s_i s_j^{\mathsf T})-\tfrac12G(i-j)I_2$，在 $i$ 的半径 $c_1 s$ 内以[两色近对 (1)](../witten/posterior.md#真实条件矩)取到零阶界 $C g_r^2(s/r)^\delta$。$s\asymp r$ 时用 (2) 即可。高阶 $a>k$ 用 (2) 的 $C_a g_s^2 s^{-a}$。两者插值，取 $a$ 充分大便得 (5)。

给出插值细节。在半径 $c_1 s$ 内的函数上，若零阶和全部 $a$ 阶格差的 $L^p$ 范数至多 $A,B$，则 $k$ 阶格差至多
$$
                     C_a(\ell^{-k} A+\ell^{a-k}B)
$$
对 $1\le \ell\le c_a s$ 的整数成立。可用每个方向长度 $\ell$ 的前向平均算子，取三方向之积的 $a$ 次幂为 $Q$。$D^k Q$ 的算子一阶绝对和至多 $C_a\ell^{-k}$，而 $1-Q$ 为总平移不超过 $3a\ell$ 的一阶差平均。用 $1=[1-(1-Q)^{a-k}]+(1-Q)^{a-k}$ 即得。这里选 $\ell$ 接近 $c_a s(s/r)^{(2\nu+\delta)/a}$，得到幂次 $\delta-k(2\nu+\delta)/a$。该长度不足一时直接用零阶界乘 $2^k$ 也够。$s$ 有界而 $i$ 本身已读时，用近对界和 (4) 的末句。零阶的协方差差则只用 $C g_r^2$，因为尚有 $m_i m_j^{\mathsf T}$。

## 在同一份实际表上收尾

在 $Q_{2r}$ 外先读所有报告，内部按到 $i$ 的距离由远到近读。仍用 (3)，同时从均值中扣除已读到的 $L_i$。在每圈的增量有
$$
    dU_i=b\sum_j(C_{ij}-\tfrac12 G(i-j)I_2)A_j^{\mathsf T} dW_j
       -\tfrac{b^2}{2}\sum_j G(i-j)A_j^{\mathsf T}A_j m_j\,dt .
$$
对这一圈 $s$，用 (5) 及 (2) 得，$k=1,2$ 时
$$
 \begin{aligned}
       \|D_i^k\Delta_s U_i\|_p
          &\le C_p b s^{3/2-k}g_r^2(s/r)^\kappa
                    + C_p b^2 s^{3-k}g_s^2g_r\\
          &\le C_p g_r s^{-k}(s/r)^{3/2+\kappa}.                  \tag{6}
 \end{aligned}
$$
末步用 $3-2\nu=3/2+\omega$。$k=0$ 时右侧把 $\kappa$ 换成零即可。初始均值的各阶差分已有 (2) 在 $s\asymp r$ 的界。求和给 (1) 第一行。

若 $l=|i-i'|_\infty\le c r$，先将距 $i$ 至少 $C l$ 的各圈共同读入。在 $i$ 到 $i'$ 的格路径上，对这些圈用 (6) 的 $k=2$ 乘 $C l$。在余下区域分别以 $i,i'$ 为中心按远近次序读完。两处终值都是同一张表的条件期望，与次序无关。故余下只须用两次 $k=1$ 的界从 $s\lesssim l$ 求和。两部分均至多
$$
              C_p (g_r/r)(l/r)^{1/2+\kappa}.
$$
较大 $l$ 用第一行，这就证明了 (1)。

(1) 还给 $U_i/g_r$ 在单位坐标下任意 $C^{1,\alpha}$ 格范数的全部固定阶矩，$\alpha<1/2+\kappa$。确实对 $r\partial U_i/g_r$ 在逐级二分网格上估计近邻增量，每级 $2^{3j}$ 对只付 $2^{3j/p}$，取更高固定阶后求和即可。同样适用于归一化的 $V$ 和对全部终端测试取上确界的响应。这不要求对内部每份白噪声单独成立的一致常数。

## 两个推广

在固定物理比例的格距上极限中，(1) 第二行可用任意
$$
                       0<\kappa<D_2-2\Delta .
$$
具体先固定 $|i-i'|_\infty/r\to\lambda>0$，左边除以 $g_r$ 的上极限至多 $C_p\lambda^{1/2+\kappa}$，$C_p$ 与 $\lambda$ 无关。因为 $D_2<3/2$，可使 $\omega>\kappa$。在 $s/r$ 有正下界的各圈，(5) 的插值改用[固定物理比例的近对 (1)](../witten/rate.md#结论)，可取任意小的插值损失。这里先在固定比例紧区间上取上极限即可，若常数不统一便取比例收敛的子列。靠近两点的圈可先只读到半径 $\epsilon r$，尾端以原格 (6) 取 $k=1$ 得到 $C_p\epsilon^{1/2+\kappa_0}g_r/r$，某个固定 $\kappa_0>0$，最后令 $\epsilon\downarrow0$。没有把固定比例界用于趋零的可变比例。

另外可给任意有限线性表
$$
            Y=b A s+Z,\qquad \|A\|_{\ell^2\to\ell^2}\le a.
$$
令 $a>0$，所有位置取该表的输入与 $Q_{2r}$ 的并，未使用的列补零。此时 (1) 适用于
$$
       m_i-\tfrac b2\sum_{j\in Q_{2r}} G(i-j)
                 [A^{\mathsf T}Y+b(a^2I-A^{\mathsf T}A)m]_j .       \tag{7}
$$
的确先读 $Y^*=ba s+Z^*$，再取 $Y=A Y^*/a+\zeta$，其中 $\zeta$ 是独立高斯，协方差为 $I-AA^{\mathsf T}/a^2$。高斯回归给
$$
             E[Y^*\mid T,Y]=
                    [A^{\mathsf T}Y+b(a^2I-A^{\mathsf T}A)m]/a .
$$
将 (1) 在 $Y^*$ 下的结论按 $T,Y$ 取条件期望即可。(7) 中多保留了一项用实际条件均值算出的卷积，对非局部矩阵并未直接把它删去。局部线性表上的高阶消矩和信息费用另见[两次更新相减](../replica/response.md)。
