# 从短表信号比较和真实预测得到有限表的一步近似

**适用范围修订。** [字典序首行下界](../isolation/line.md)排除了球形整表按字典序时所需的真实前史小尾。以下涉及这一前提的推导仅保留作改换观测方式时的中间估计，不能据此取得 XY 的唯一性。双侧的真实条件另见[整表重叠](turn.md)。

**条件定理，待复核。** 在三维临界自由 XY 的[固定表判据](table.md)中取共形基场 $P$，$1/2<\Delta<1$，每个有界径向谱带有限维。下文把所需的 $m+1$ 个一阶余量同时归结为两组条件。一组是较短磁格胞表在两份场律下的分布比较，另一组是两份场律**各自真实**的条件预测。第二组条件在这份字典序整表上已被排除。本推导不需要未观察真自旋给出的分隔，也不需要给定任意最坏远端后比较密度。

## 全部探针先取有界

把[固定表](table.md#选表)中的 $F_0=P_g$ 换成 $F_0=C_{t g}$，$g$ 为非零实向量紧支光滑窗，$t>0$ 充分小。此时 $N(F_0)<0$，由对 $t$ 展开即得。只在 $\mathcal K$ 的 $P$ 邻域中，用一个接近一的确定倍数把 $\mathbb E_Q F_0$ 调到 $\mathbb E_P F_0$。磁窗二阶矩界和紧性使振幅的一阶导数在该邻域及小区间上连续，且离零，故这个选择存在、唯一且连续，基场的单位不变。原来共用的方差单位使局部换元仍为单射。$F_1,\ldots,F_m$ 仍取余弦，和 $F_0$ 组成 $W$ 的求值坐标，$d(Q)=\max_{1\le i\le m}|\delta_Q F_i|$。假设 $d$ 在 $P$ 附近只于 $P$ 为零。

令 $R_F$ 如[插值式 (1)](table.md)，$F=D_{-h} F_i$，$0\le i\le m$，$h>0$ 固定。于是 $R_F$ 是固定有限个余弦之和，且被 $N$、$J_C$（$0<\dim C\le3/2$）、$I_A$（$0<\dim A\le3$）全部消去，维数指径向能量。这里的目标为
$$
                         \delta_Q R_F=o(d(Q)).                       \tag{1}
$$
一旦得到 (1)，[一次缩放的证明](table.md#推导有限维步)保留，只需把其中系数 $\tfrac12$ 换成 $1/N(F_0)$。事实上归一时的振幅位移是一阶的 $-\delta_Q(D_{-h}F_0)/N(F_0)$。因此不收敛仍迫使实际进入方向是维数三的非零响应。

## 两项定量输入

取小常数 $0<\eta<1$，小于[单窗响应 (1)](cosine.md)的余量指数、最低奇层至下一能级的间隔和 $3-2\Delta$。取 $\xi>0$ 为下文 (6) 的指数。选
$$
       \gamma \xi>4,\qquad K> 8(1+\gamma)+2,\qquad
       0<\kappa<\eta/16,\qquad k>K+5
$$
其中 $k$ 为整数。对 $Q\to P$、$Q\ne P$ 置
$$
       d=d(Q),\qquad \epsilon=d^{1/K},\qquad
       M=\lceil \epsilon^{-\kappa}\rceil,\qquad L=\epsilon^{-\gamma}.
$$
格点位置取 $x_i=\epsilon O(i+u)$，$i\in\mathbb Z^3$，$O\in O(3)$，$u\in[0,1)^3$。给每点取同一光滑紧支标量形状 $\psi$ 的双分量信号及读数
$$
 \begin{aligned}
       X_i&=\epsilon^\Delta\Phi(\psi_i),\qquad
       \psi_i(y)=\epsilon^{-3}\psi(O^{-1}(y-x_i)/\epsilon),\\
       Y_i&=X_i+Z_i ,
 \end{aligned}
$$
$Z_i$ 为各点独立的标准双分量高斯。这里在两份律中都使用**基场的** $\Delta$。形状只需有下面的 $k$ 阶再生性质。取 $|x_i|\le L$ 的全部点，按 $i$ 的字典序读取，短前史 $J_i$ 只保留已读取且 $|j-i|_\infty\le M$ 的点。

假设对该尺度有以下两界，对旋转和平移一致。第一界中 $p$ 取[单窗响应](cosine.md)的充分大有限数；第二界中也可只要求 $O,u$ 的平均。

1. 对整数盒 $S=[-M,M]^3\cap\mathbb Z^3$，只用一份短表的信号，要求
$$
       W_{2p}\big(\mathcal L_P((X_i)_{i\in S}),
                          \mathcal L_Q((X_i)_{i\in S})\big)
                                    \le C d\,\epsilon^{-\eta/4}.     \tag{2}
$$
   距离用合并全部实坐标的普通欧氏范数。由场的平移旋转不变性，(2) 对任何平移过的短表及其子表也成立。它不要求给定此前记录。
2. 对 $P,Q$ 分别计算真实条件互信息，要求
$$
       \sum_i\left[
         I_P(Y_i:Y_{<i}\mid Y_{J_i})+
         I_Q(Y_i:Y_{<i}\mid Y_{J_i})\right]=o(d^2).                 \tag{3}
$$
   由[真实预测公式 (4)](score.md)，只需比较两种范围的预测磁化。每项若有 $O(M^{-A})$，取 $\kappa A>2K+3+3\gamma$ 足够。

条件 (2) 还可换成稍弱的只看有噪报告的条件。用[短前史似然](score.md)的 $C_i=\log(q_i/p_i)$，其中 $p_i,q_i$ 都条件于 $Y_{J_i}$，只需
$$
             \|C_i\|_{L^p(P)}+\|C_i\|_{L^2(Q)}
                         \le C d\,\epsilon^{-\eta/4}                \tag{4}
$$
对各处的短表成立。(2) 由[高斯平滑式 (3)](score.md)推出 (4)，只定标到 $d\,\epsilon^{-\eta/4}=o(1)$。下文只用 (3)、(4)。

## 再生与噪声

取一维单位区间指示的三维张量积，作 $k$ 重卷积，再卷积偶的光滑紧支概率密度。其 Fourier 变换在每个非零格频 $2\pi m$ 有至少 $k$ 阶零点，零处为一。乘零处倒数的 $k-1$ 阶 Taylor 多项式，回到实空间相当于有限个微分的实线性组合，得 $\psi$。对 $|\alpha|<k$ 将 $x^\alpha\psi(x)$ 逐整数平移求和，结果为 $\mathbf1_{\{\alpha=0\}}$，直接算周期 Fourier 系数即可。因此
$$
        f_\epsilon(y)=\epsilon^3\sum_i f(x_i)\psi_i(y),
                           \qquad \|f_\epsilon-f\|_\infty=O_f(\epsilon^k).
$$
只计入 $|x_i|\le L$ 已足够，支撑保持在固定紧集。由[统一磁窗界](../../os/field.md)，这也是磁窗的均方根误差上界，对 $P,Q$ 一致。

先对 $F=e^{\mathrm i\Phi(f)}$ 计算，取实部得余弦。令 $\lambda_i=\epsilon^{3-\Delta} f(x_i)$，读出
$$
        F^{\rm obs}(Y)=\exp(\mathrm i\sum_i \lambda_i\cdot Y_i+
                                                   \tfrac12\sum_i|\lambda_i|^2).
$$
$\sum|\lambda_i|^2=O_f(\epsilon^{3-2\Delta})$ 使测试一致有界。积分独立噪声后恰为 $e^{\mathrm i\Phi(f_\epsilon)}$。令 $n$ 是总点数，则 $n\le C\epsilon^{-3-3\gamma}$。由[真实前史的有号余量 (1)–(2)](score.md)，
$$
           \delta_Q F=\sum_i\operatorname{Cov}_P(C_i,F^{\rm obs})
                                                              +o(d). \tag{5}
$$
事实上 $n^2 d^2\epsilon^{-\eta/2}=o(d)$，(3) 给出的平方根同样是 $o(d)$，再生误差 $O_f(\epsilon^k)=o(d)$。式 (5) 允许先对 $O,u$ 平均。

## 两项基场估计

下文用 $s=C_0 M\epsilon$ 为局部球半径，$C_0$ 足够大。$H_{s,x}$ 表按基场归一缩放的局部变量。

* 设 $H$ 支于单位球、中心化、内部 $O(2)$ 不变，空间上不要求不变。对 $R_F$ 有某个 $\xi>0$ 使
$$
             |\langle H_{s,x} R_F\rangle_P|
                    \le C_F\|H\|_2(1+|x|)^{-3-\xi},\qquad 0<s\le1 .  \tag{6}
$$
  只需处理大的 $|x|$。取原点在所有窗之外，必要时将整个构形同时平移一个固定向量，$J_A$ 对平移不变。关于原点作球反演，局部变量送到中心 $y=x/|x|^2$ 附近半径 $C |x|^{-2}$ 的球，普通二阶范数不变。反演后的其余窗固定且离零有隙。低于或等于 $3/2$ 的非真空内部不变态均为标量初级，能量至少 $2\Delta$。这些投影传出小球给 $O(|x|^{-4\Delta})$，在 $y=0$ 处的配对为 $J_A(R_F)=0$，故由点态位置的一阶估计另省 $O(|x|^{-1})$。剩下的内部不变态以某个 $\sigma>3/2$ 为能量下界，直接传播得 $O(|x|^{-2\sigma})$。可取 $\xi<\min(4\Delta-2,2\sigma-3)$。
* 若 $V$ 是单位球中的内部向量读数，按最低磁层投影取标量 $b(V)$，则
$$
  \langle V^a_{s,x} e^{\mathrm i\Phi(f)}\rangle_P
      =s^\Delta b(V)\langle\phi^a(x)e^{\mathrm i\Phi(f)}\rangle_P
                                         +O_f(s^{\Delta+\eta}\|V\|_2).
                                                                    \tag{7}
$$
  这里 $x$ 在固定大球内，$|b(V)|\le C\|V\|_2$。先挖去 $4s$ 小球，普通二阶误差 $O_f(s^{3-\Delta})$，点腿修正乘 $s^\Delta$ 后同阶。余下指数逐二进壳展开，半径 $l\ge4s$ 的差在二阶中为 $O(l^{3-\Delta})$。奇谱扣掉最低磁层后给 $(s/l)^{\Delta+\eta}$，因 $\eta<3-2\Delta$ 可以求和。内部 $O(2)$ 等变性保证最低层只有同一个标量。此为[单窗近腿计算](cosine.md#近区的逐壳计算)的一条腿版本。

## 先撤去局部噪声

记 $D_i=J_i\cup\{i\}$，在 $P$ 下取中心化 $C_i^\circ=C_i-\mathbb E_P C_i$，并写
$$
           U_i=\mathbb E_Z C_i^\circ,\qquad
           V_{ij}=\mathbb E_Z[Z_j C_i^\circ]\quad(j\in D_i).
$$
先固定真磁场，再积噪声。这些变量只读 $B_s(x_i)$ 中的真场。相对基场，$U_i$ 中心化且内部不变，$V_{ij}$ 内部向量等变，因为取向量信号、标准噪声和两份内部不变场律。$U_i$ 的 $p$ 阶范数与 $V_{ij}$ 的二阶范数均为 $O(d\,\epsilon^{-\eta/4})$，由 (4) 和 Hölder 即得。

在 (5) 中积噪声。$D_i$ 外的噪声独立，$D_i$ 内的指数作一次 Taylor，得
$$
 \operatorname{Cov}_P(C_i,F^{\rm obs})
   = \left\langle
        \left(U_i+\mathrm i\sum_{j\in D_i}\lambda_j\cdot V_{ij}\right)
                    e^{\mathrm i\Phi(f_\epsilon)}\right\rangle_P
       +O_f\left(d\,\epsilon^{-\eta/4}\sum_{j\in D_i}|\lambda_j|^2\right).
                                                                    \tag{8}
$$
余项用单个高斯线性组合的四阶矩，且 $\sum|\lambda_i|^2=o(1)$。只对距窗 $s$ 以内的 $O_f(\epsilon^{-3})$ 个 $i$ 有贡献，合计为
$O_f(d\,\epsilon^{3-2\Delta-\eta/4} M^3)=o(d)$。可把 $f_\epsilon$ 换回 $f$，即使只按 $n$ 项累加，代价也不超过 $C_f n d\,\epsilon^{k-\eta/4}(1+M^3\epsilon^{3-\Delta})=o(d)$。

对 (8) 的线性噪声项用 (7)。所有相关 $i$ 都远离大盒边缘。给定 $O$，在 $P$ 下把读数缩放、平移回单位球以后，$V_{ij}$ 的局部规则只与 $j-i$ 有关，因为短前史、两份场律和信号表均按平移对应。尤其其最低层标量 $b_{j-i}$ 不随 $i$ 和 $u$ 改变。将 $f(x_j)$ 换成 $f(x_i)$ 只付 $O_f(s)$。由 (7)，误差总和至多
$$
              C_f d\,\epsilon^{-\eta/4}
                       M^3\epsilon^{-\Delta}s^{\Delta+\eta}
                      =o(d).
$$
最后向 $u$ 均匀平均，$\epsilon^3\sum_i$ 恰给空间积分，线性项成为
$$
        (s/\epsilon)^\Delta\left(\sum_{j\in D_0^{\rm int}}b_j\right)
                   \mathrm i\langle \Phi(f)e^{\mathrm i\Phi(f)}\rangle_P .
$$
$D_0^{\rm int}$ 指内部各点所用的相同偏移表。系数对所有窗相同，所以取实部再对 $R_F$ 的各项线性组合后为零。这里保留了局部似然和重建测试所共用的噪声。直接把两者分别积分会漏掉这一项。

## 恢复空间平均

余下只须估计 $\sum_i\langle U_i R_F\rangle_P$。距大盒边界大于 $s$ 的所有点都使用完整偏移表。先把它们的规则延伸到整格，再减去不属于原表的点并修正边缘点。按 (6) 及 $|x_i|\ge L-s$，这两种误差合计上界为
$$
                      C_F d\,\epsilon^{-3-\eta/4} L^{-\xi}=o(d).
$$
边缘截短过的规则也在 (4) 中控制。绝对可和性使内部规则可以在整格上作位移平均。

对 $u$ 均匀平均，再对 $O$ 在 $O(3)$ 上均匀平均。局部规则的全部旋转由原规则作同一空间旋转给出，故所得量为
$$
                 \epsilon^{-3}\int
                        \langle H_{s,x} R_F\rangle_P\,dx .
$$
这里 $H$ 为单位球中的普通中心化、内部与空间不变的读数，是完整规则 $U_i$ 按 $s$ 作为单位后的旋转平均。$\|H\|_p\le C d\,\epsilon^{-\eta/4}$，与基场非等价的另一份场律只出现在定义 $U_i$ 的短表数值函数中。由[单窗响应 (1)](cosine.md)及 $R_F$ 消去所有有限能插入，
$$
     \left|\epsilon^{-3}\int \langle H_{s,x}R_F\rangle_P dx\right|
        \le C_F d\,\epsilon^{-\eta/4}(s/\epsilon)^3 s^\eta
        \le C'_F d\,\epsilon^{3\eta/4} M^{3+\eta}=o(d).
$$
结合 (5)–(8) 得 (1)。

所有先验只需在有限读数上作格点极限后陈述。在 $Q$ 固定、$\epsilon,M,L$ 固定时，信号表是有限个光滑磁窗，联合弱收敛及高矩界给 $W_{2p}$ 收敛。高斯卷积后密度点态收敛，二阶矩限制和 Jensen 给每个固定有限表的对数密度在绝对值上至多 $C(1+|Y|^2)$，所以 (3)、(4) 中各量也可由格点极限读出。$Q\to P$ 时所需的是随尺度变化的定量上界，并未从逐个有限表收敛得到。
