# 按正交磁化率取根的振幅律与整条冻结温度曲线

研究推导，待复核。三维最近邻三分量，$b\in\mathcal D_3,\ m_*(b)=0$。按 $\pi_b$ 读 $r=|X|$，记表律为 $\lambda$。本页取一份有根的表律，保留冻结临界点 $b$，并让每个符号逆温和每个非负场满足同一个无边界项的分部等式。

## 记号和结论

给定 $r$，用耦合 $t r_i r_j$、场 $h r_i$ 的 Ising 正极限，记
$$
    U_i(t,h)=\langle\sigma_i\rangle,\qquad
    M_i(t,h)=r_i U_i(t,h),\qquad
    G_{ij}(t,h)=\langle\sigma_i\sigma_j\rangle,\qquad
    G^b_{ij}=G_{ij}(b,0).
$$
给定同一记录，在半径 $\sqrt{1-r_i^2}$ 的正交圆周图用原参数 $b$ 和零场自由极限，记一根实际坐标的二点为 $H_{ij}$。定义
$$
    W_R(r)=\sum_k e^{-|k|_1/R} H_{0k},\qquad
    d\nu_R=\frac{W_R}{\lambda W_R}\,d\lambda .
$$
对 $\nu_R$ 在 $R\to\infty$ 时的任意弱极限 $\nu$，均有以下结论。$U,M,G$ 省去参数时都在 $(t,h)$。所有 $0\le t,h<\infty$ 同时满足
$$
 \boxed{\quad
    b\,\nu\left[U_0\sum_{j\sim0} r_j(G_{0j}-G^b_{0j})\right]
        =(t-b)\,\nu\sum_{j\sim0}r_j(U_j-G_{0j}U_0)
                                     +h\,\nu(1-U_0^2) .
       \quad}                                                        \tag{1}
$$
这里始终对同一个 $\nu$ 取积分。$\nu$ 不要求平移不变。

在 $b\le t\le b+1,\ 0\le h\le1$ 有
$$
 \boxed{\qquad
   \nu\left[U_0\sum_{j\sim0} r_j(G_{0j}-G^b_{0j})\right]
                         \asymp_b (t-b)\nu U_0+h .
           \qquad}                                                   \tag{2}
$$
左侧每条边均为非负。特别对任意 $t>b$ 有 $\nu U_0(t,0)>0$，而在 $h=0$、$t\downarrow b$ 的有序分支上，以单位符号磁化加权后，本点星的边二点增量为**线性温差阶**。

在 $\nu$ 几乎每份记录上，所有格点的冻结零场磁化临界点仍是 $b$，端点无磁化。对任意 $t<b$ 的 $\chi_i(t)=\sum_j r_i r_j G_{ij}(t,0)$，有
$$
             \nu\chi_i(t)\le \lambda\chi_i(t)<\infty,\qquad
             \nu\sum_{j\sim0}\chi_j(t)\ge\frac1{b-t}.                \tag{3}
$$
故这个取根律下的磁化率在弱侧趋向临界时也有定量发散。

## 极限保留冻结阈值

由[条件圆周识别](mass.md#无磁化发散点)，$\lambda H_{ij}=\pi_b(Y_i Y_j)$。因此 $\lambda W_R\to\infty$，由[切面下界](../../../ising-to-o-n/work/continuity/cut.md#切面)甚至至少是 $c_b R$。$W_R$ 随 $r$ 不增，$\lambda$ 有格条件，所以 $\nu_R\preceq\lambda$，从而 $\nu\preceq\lambda$。在给定表后，符号磁化及单位符号二点都随 $r$ 不减。故在 $b$ 时由[原表上的端点](order.md#压强与逐记录结论)有 $U_i(b,0)=0$ $\nu$ 几乎处处，在 $t<b$ 时[弱侧衰减](decay.md#结论)给出 (3) 第一部分及逐边指数上界。

另一方面 $M_i(t,0)$ 是连续有限正边界均值的递减极限，故上半连续。对 $t>b$，由[插入后的统一下界 (1)](insertion.md#结论)得 $\nu_R M_i(t,0)\ge c_{b,t}>0$，所以极限也有这个下界。还可得到逐份有序。事实上[权比 (2)](insertion.md#任意立方盒的权比)给出每个固定立方盒内 $\nu_R$ 对 $\lambda$ 边缘的密度上界，传至 $\nu$ 后不变。因此该页[强簇接通](insertion.md#用带权记录接通强符号簇)的有限盒估计和沿二进尺度接通的论证可以直接用于 $\nu$。这里相邻两层接通只需对失败概率求和。由此 $\nu$ 几乎处处在全格自由图有无穷簇。$\nu$ 在各有限盒对 $\lambda$ 绝对连续，各 $r_i>0$，故用正边界支配及沿边 Griffiths 就有所有点正磁化。温度取可数稠密集再用单调性即可。

## 取根后的分部公式

令 $f_i$ 是同一有界表函数移到 $i$ 的读数。先取光滑局部函数，要求 $r_i=0$ 时 $f_i=0$。则
$$
   \boxed{\qquad
       \nu\left[\partial_{r_0} f_0+
                b\sum_{j\sim0}r_j(G^b_{0j}f_0-f_j)\right]=0 .
                  \qquad}                                            \tag{4}
$$
与[两种条件符号的互伴随](../../../ising-to-o-n/work/embedding/association/adjoint.md#角与位置一起变化)相比，此处一侧用原温的正交平面，按其发散的行和取根，另一侧可在全部温度上使用。

先在原周期图上保持 $r$ 的单点先验 $dr_i$。表密度正比于符号配分 $Z_X(r)$ 乘圆周配分 $Z_\perp(r)$，均用 $b$。给定 $i,k$，有
$$
 \begin{aligned}
        \partial_{r_i}\log Z_X
                 &= b\sum_{j\sim i} r_j G^b_{ij},\\
       \partial_{r_i}(Z_\perp H_{ik})
                 &=-r_i Z_\perp
                         \left(b\sum_{j\sim i}H_{jk}+\mathbf1_{i=k}\right).
 \end{aligned}                                                       \tag{5}
$$
第二式可先对该点的平面平方长度求导。给定其余角，若该点的实际平面向量为 $v$，所受总场为 $a$，则
$2\partial_{|v|^2}\int v e^{a\cdot v}\,d\theta/(2\pi)
=a\int e^{a\cdot v}\,d\theta/(2\pi)$。
由单角指数级数逐项可见。$k=i$ 时先用 $H_{ii}=(1-r_i^2)/2$ 对其求导，也得到 (5)。

在 $i=0$ 对 $f_0 Z_X Z_\perp H_{0k}$ 分部。零端由 $f_0$ 消失，一端由 $H_{0k}$ 消失。送周期至全格后得
$$
 \lambda\!\left[H_{0k}\left(
           \partial_{r_0} f_0+b\sum_{j\sim0}r_jG^b_{0j} f_0\right)\right]
     =\lambda\!\left[r_0 f_0\left(
                 b\sum_{j\sim0}H_{jk}+\mathbf1_{k=0}\right)\right].
                                                                    \tag{6}
$$
这里条件二点和两块条件二点乘积都可传极限。具体地，用任何固定盒内该两端的自由图下界，先传入全格。这些自由图均值在 $\lambda$ 平均后增至真实全格均值，见[条件图识别](mass.md#无磁化发散点)，因此有界差在均值上趋零，乘其它有界读数也可。

将 (6) 按 $e^{-|k|_1/R}$ 求和并除以 $\lambda W_R$。右边第一项按 $j$ 平移，权至多改变 $e^{\pm1/R}$ 倍，第二项趋于零。于是对 $\nu_R$ 有 (4)，误差 $O_b(\|f_0\|_\infty/R)$。在 $\nu$ 几乎处处，$b$ 的符号 Gibbs 规格唯一。故 $G^b_{0j}$ 在这些表上连续，确实取趋于该表的任意序列，任意对应 Gibbs 态子列极限都满足同一规格。因此可用弱收敛得到 (4)。

(4) 还允许 $f_i$ 关于其余表只要求可测有界，在给定其余表时关于 $r_i$ 光滑、前两阶导数有一致上界，且 $f_i|_{r_i=0}=0$。事实上先取 $f_0$ 等于一份光滑的 $r_0$ 函数乘其余坐标的连续局部函数。把每个 $r_j f_j$ 的积分视为对平移后 $\nu$ 积分 $r_0 f_0$，故由单调类，第二个因子可以换成任意只读 $r_{\ne0}$ 的有界可测函数。由此允许按其余表作有限可测分组，逐组使用不同的 $r_0$ 函数。对所述一致两阶导数界下的函数族，在 $C^1$ 中可用有限网作一致逼近，即得结论。

## 温度与场

令 $f_i=U_i(t,h)$。正极限在改变一处入射强度和本点场时按有限重权变化，由有限正边界式取极限即可。因此
$$
     \partial_{r_i}U_i
            = t\sum_{j\sim i} r_j U_j+h
                        -U_i\left(t\sum_{j\sim i}r_j G_{ij}
                                                       +h U_i\right).
$$
将它代入 (4)，即得 (1)。

在 (2) 的范围内，$1-U_0^2\ge c_b>0$，且 $U_j-G_{0j}U_0\ge0$ 由 Griffiths。以下用到，对 $\nu$ 的任意非负连续局部测试，将某一处振幅重抽到固定紧内区间后，可用单点比较。事实上 $\lambda$ 给定其余表时本点条件密度与均匀律两侧可比，$W_R$ 在把一处坐标换到任一固定紧内区间时有[固定倍数下界](weight.md#另一平面的测试)。故对 $\nu_R$，给定其余表时落入该区间的概率有一致下界。先对其余表的连续局部测试使用再传至 $\nu$，即得同样结论，可选闭子区间并用单调类。对正号磁化乘积的比较则直接用给定表后的星形重权，如[短路上的比较](weight.md#在短路上移动)。

由 $M_i\ge c_b r_i^2 M_j$ 及该局部比较，邻点 $\nu M_i,\nu M_j$ 互为固定倍数，且 $\nu U_i\asymp_b\nu M_i$。特别
$\nu\sum_{j\sim0}r_j(U_j-G_{0j}U_0)\le C_b\nu U_0$。反向只需在 $r_0$ 较小时保留。确实对 $r_0$ 从零积分上式，且其它磁化随 $r_0$ 不减，得到
$$
             U_0\le r_0\left[t\sum_{j\sim0}M_j+h\right] .
$$
另由单点更新 $G_{0j}\le C_b r_0$，于是取 $r_0\in[\epsilon/2,\epsilon]$，$\epsilon>0$ 足够小，就有
$$
           \sum_{j\sim0}r_j G_{0j} U_0
                      \le\tfrac12\sum_{j\sim0} M_j+C_b\epsilon^2h.
$$
在这一固定内区间上应用局部比较，把 $O_b(\epsilon^2 h)$ 由 (1) 中 $h(1-U_0^2)$ 的正下界吸收。故 (2) 成立。

## 弱侧

当 $t<b$，取 $f_i=\sum_j r_j G_{ij}(t,0)$。为说明 (4) 的使用，可先仅在 $i+Q_L$ 中加场，于 $h=0$ 取导数，再送 $L\to\infty$。这些测试关于 $r_i$ 光滑，均有依赖 $L$ 的导数界。零场的唯一性由 $t<b$ 保证，或始终取全正极限。直接对星形微分式求导有
$$
        \partial_{r_i} f_i=1+t\sum_{j\sim i}r_j f_j
                              -t\sum_{j\sim i} r_j G_{ij}(t,0) f_i .
$$
在截断式中右边的 $f_j$ 先读同一盒的源；其上界为完整行和，差在 $\nu$ 均值下趋零。确实 $\nu\preceq\lambda$ 及[弱侧退火上界](decay.md#结论)给未乘根振幅的行和也可积。代回 (4) 得
$$
   1=(b-t)\nu\sum_{j\sim0}\chi_j(t)
         -\nu\!\left[f_0\sum_{j\sim0}r_j
                              (bG^b_{0j}-tG_{0j}(t,0))\right] .
$$
所减项由 Griffiths 非负。取上界即得 (3)。
