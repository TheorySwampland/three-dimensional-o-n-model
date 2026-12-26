# 大正质量和强磁场的共同压强

**研究推导，待复核。** 在[格距和磁密度的共同公式](../localcost/mesh.md#结论)中保留有质量的回路。实物理质量平方 $T\ge1$ 可任意大。调用原 GG 高层小数据递推时仍取零物理增量，$T$ 由[高层热改权](thermal.md#结论)加入。这样无需假设同一组局部类常数覆盖无界的 $T a_h$。

## 结论

取原齐次 GG 的固定参数，$\epsilon=d5^{-N}$，$C=e^2/(4\pi^2)$，$Q(B)=|B|^2/(2C)$，$J_{N,T}(B)=A_N(T,B)-Q(B)$，$J_T(B)=A(T,B)-Q(B)$。按[指定三周期的体积极限](../diagonal/magnet.md#结论)先送周期。以 $\mathcal A_l$ 为格闭路的[面积向量](../localcost/gaussian.md#结论)，置
$$
 \begin{aligned}
  d_{\epsilon,T}(B)
    &=\epsilon^{-3}\sum_{l\ge1}\frac{(1+T\epsilon^2/6)^{-l}}l
           E_0\left[\mathbf1_{S_l=0}
                       (1-\cos(2\pi\epsilon^2 B\cdot\mathcal A_l))\right],\\
  \mathcal L_T(B)&=\int_0^\infty e^{-Tu/2}W_u(B)\,\frac{du}u ,\\
  b_\epsilon&=\operatorname{dist}(B,\epsilon^{-2}\mathbb Z^3).
 \end{aligned}
$$
$W_u$ 见[常场布朗桥](field.md#结论)。存在固定 $K,k$，在所有充分细的层、全部 $T\ge1$ 及 $B\in\mathbb R^3$ 上有
$$
 \boxed{\begin{aligned}
   |J_{N,T}(B)-d_{\epsilon,T}(B)|
       &\le K\min\{\epsilon^{-2},
           (T+b_\epsilon)^{4/3}\log^k(2+T+b_\epsilon)\},\\
   |J_T(B)-\mathcal L_T(B)|
       &\le K(T+|B|)^{4/3}\log^k(2+T+|B|).
 \end{aligned}}                                                      \tag{1}
$$
特别 $T^{-3/2}J_T(TB)=\mathcal L_1(B)+O(T^{-1/6}\log^k T)$，对 $B$ 的任意固定紧集一致。格上若 $\epsilon\sqrt T\to0$，$T\to\infty$，则 $T^{-3/2}J_{N,T}(TB)$ 也趋于 $\mathcal L_1(B)$，允许 $\epsilon T\to0$。同一 $T$ 下的真空压强与给定密度压强作差，故无热加法中心选择问题。

## 固定周期仍能停止

先设 $N>h$，$a=a_h$，$g=e\sqrt a$，$\ell=-\log g$，$s=a/\epsilon$，终点环面格步边长 $n$，物理体积 $V=(na)^3$。假设
$$
                    a^{3/2}(T+|B|)\le D                             \tag{2}
$$
其中 $D$ 预先固定。按[给定三周期后的窗口](../localcost/atom.md#结论)取 $K_{\rm flux}=k_0$，$k_0/(na)^2$ 趋于 $B$，可把 (2) 的 $D$ 增大固定倍。用那里的中心化面 $W_j=X_j-\mu_j$ 及事件 $E_j(k_0),\Omega_j$，终点保留
$$
              |Z|\le\ell^2,\qquad |X-\mu_h|\le C_*\ell^{11/2}.
$$
下面证明在真实质量增量 $T$ 下
$$
          -V^{-1}\log\mathbb P_{T,k_0}(E_h(k_0))
           \le C\big[a+T a^{1/4}+T^2 a\ell^k\big].                  \tag{3}
$$
这里仅要求体积对数损失比 $a^{-9/4}$ 小一个幂。原事件的终点界和各标签窗口都按零增量的同一规则取。数据生成所用的核、实际活动标签及所有支切均与 $T$ 无关。

**标量的初始截断。** [固定周期的理想标量界 (2)–(4a)](../localcost/atom.md#指定周期下的理想标量)保持统一。该处双副本及零周期相对全周期的多项式界与质量无关。全周期的稀疏理想矩可先按[任意正质量下的模长序](../guard/sparse.md#用理想读数返回正半轴)换回零增量，故常数不增。由 $\Omega_N$ 要求所有尺度的理想标量小，原证明在越界站作整数平移和记录编码。新增的正二次势在最细模长被送入单位方格时只会下降，未改动该站模长时则不变。因此 $\delta_N=-V^{-1}\log\mathbb P_{T,k_0}(\Omega_N)\le C e^{-c\ell^2}$。在最细层只修面时，这份势也没有增量。

**同层密度。** 对 $h\le j<N$，给定 $j$ 层满足 $|Z_j|\le\ell_j^2$，$|X_j|\le C_D\ell_j^6$ 的表，在 $E_j$ 积分全部更细标签。固定的周期只读该表，更粗的理想核也只从这份表继续，见[同层积分的读法](../convex/descent.md#从一层停止到下一层)。将真实零增量密度乘 $e^{-T\epsilon^2\sum\rho_x^2/2}$，按[热改权 (2)](thermal.md#结论)，所得关于 $j$ 层及较粗坐标的密度除了共同常数和原来较粗理想高斯核以外，等于
$$
      \exp\left[-V_j^0(Z_j,U_j)-\frac{T}{2e}S_j(Z_j,U_j)
                                              \ \pm V\eta_j\right],
      \qquad \eta_j=C[a_j+T a_j^{1/4}+T^2 a_j\ell_j^k].
                                                                    \tag{4}
$$
$V_j^0$ 为[零增量无移除折叠作用](../diagonal/cut.md#有效密度)，预留每物理体积 $O(a_j)$ 精度。$S_j$ 是上页局部热插入。其共同常数 $-VTd_j^0/(2e)$ 在同层比较中消失，绝不单独取极限。由[插入的二次消失](../diagonal/insertion.md#定义与场界)，每个 $S_j$ 站项在上述表上至多 $C a_j^2\ell_j^k$。只改动 $m_*$ 枚键和面时至多 $C m_* \ell_j^3$ 行改变，故新增的代价至多
$$
         C T a_j^2\ell_j^{k+3} m_*\le C_D a_j^{1/2}\ell_j^{k+3}m_*
                                                \le m_*
$$
在充分大 $h$ 后成立。因数据在两端都满足小主面界，可逐表使用该绝对估计，不要求键角在两端间有小实插值。

**逐层修复。** 按[同一事件内的面惩罚 (4)–(6)](../localcost/atom.md#同一事件内的面惩罚)原样作试探和回修。原表、试探像和回修像的 $j$ 层数据都在 (4) 的范围内，且同一周期均值不变，(2) 使每层 $|\mu_j|\le C_D$。上段估计计入原来的 $C\ell_j^7 m_*$ 即可。试探的比较密度取 (4) 中去掉 $\pm V\eta_j$ 的版本，只在与真实密度互换时支付该误差。因此原文的
$$
           V^{-1} E_{T,k_0}[B_{\ell_j^5}(W_j)\mid\Omega_j]
                        \le C(\eta_j+e^{-c\ell_j^{5/4}})
$$
继续成立。具体地，条件指数界的右边为 $\exp[V(2\eta_j+C e^{-c\ell_j^2})]$，先 Jensen 再积分分层，所以只在线性项加上 $C\eta_j$，不要求 $V\eta_j$ 小，甚至不要求 $\eta_j$ 小。最细层取 $\eta_N=0$，因直接读原作用。[降到终点](../localcost/atom.md#降到终点)同样给 $\delta_{j-1}\le\delta_j+C(\eta_j+e^{-c\ell_j^{5/4}})$。各项从 $h$ 以上求和即得 (3)。此推导只使用零增量的可容许性和实际步的实数积分。

## 保留有质量的标量消元核

取 $j=h$，$|X|\le C_D\ell^6$。以 $A$ 表给定终点联络按[有周期的 Maxwell 极小提升](../localcost/lift.md#细角及局部代表)得到的最细联络，树上用实相位，$\mathcal L_A$ 为其磁 Laplace。$\mathfrak M_h(X)$ 为该页的 Maxwell 最小能量。置 $u=T a^2$，定义
$$
 \begin{aligned}
      (Z,K_A(v)Z)&=\min_z\left\{(z,\mathcal L_A z)
                     +v s^{-2}\|z\|^2
                     +\alpha_s\|Z-\sqrt s\,p_s z\|^2\right\},\\
      W_A&=\alpha_s s(\mathcal L_A+\alpha_s s^{-2}P_s)^{-1}p_s^*,
                 \qquad P_s=s^3 p_s^*p_s,\qquad
      \alpha_s=2\Big/\sum_{\nu=0}^{\log_5s-1}25^{-\nu}.
 \end{aligned}
$$
$v=0$ 时极小向量为 $s^{-1/2}W_A Z$。$0\le v\le u$ 时，由[统一软钉隙](../convex/magnetic.md#跨层极小化)完成平方、对 $v$ 求导，得
$$
          K_A(u)=K_A(0)+u s^{-3}W_A^*W_A+O(u^2)                     \tag{5}
$$
于算子范数。事实上第一阶取零质量极小值的 $s^{-2}$ 倍模平方，二阶在同一公式中把极小值的一端再插入 $-s^{-2}(\mathcal L_A+v s^{-2}I+\alpha_s s^{-2}P_s)^{-1}$，有统一范数界。

在给定终点表上，
$$
       S_h=e a^2 s^{-3}\|W_A Z\|_2^2+O(n^3 a^2 g\ell^k).            \tag{6}
$$
为说明 (6)，对每个根用局部实小表计算[热插入的二次项](../gauge/increment.md#高度-h-的二次项)。所给小球上实势上界为 $C g\ell^7$，标量上界 $\ell^2$，故该证明给逐站主项
$e a^2 s^{-3}\sum_{x\prec q}|(W_0 Z')(x)|^2$
和误差 $C a^2g\ell^k$，$Z'$ 在该根的实规范中取值。这里把数据支撑延零、忽略所有步密度项以及去掉经典负质量的代价，都已在该页按这样的幂次计算。根处的局部规范改变只乘标量的相应相位。

为将 $W_0$ 换成 $W_A$，按[极小提升的局部代表](../localcost/lift.md#细角及局部代表)在根周围 $R=C_1\ell$ 的固定倍扩大下方取细实势 $a'$，$s\|a'\|_\infty\le C g\ell^k$。先换到此势的站坐标，粗端与 $Z'$ 配平到指数精度，细端的站旋转不改模平方。所需配平可直接取终点小表的实提升再加上指数小的余面原始势，因而与零势相比较时粗端的额外相位也是 $O(g\ell^k)$，公共常相位无关。将实势截到零，在 $s\|a'\|_\infty$ 方向对磁软钉逆求导，树相位移到投影和平均上，得到
$$
       \|s^{-3/2}W_{a'}-s^{-3/2}W_0\|_{2\to2}\le C g\ell^k .
$$
这只用磁差分变化 $O(g\ell^k/s)$、树长 $O(s)$ 及一致型隙。将输入先截到 $R$ 球，站数为对数幂。外部未读的输入和改变联络的影响由[加权逆和截断交换子](../convex/magnetic.md#远离核心时的局部核)支付，作用于 $p_s^*\delta_q$ 的列的二阶范数带 $\sqrt s$，恰被 $W_A$ 的系数 $s$ 及归一 $s^{-3/2}$ 抵消。因此根处的归一模平方误差为 $C g\ell^k$。逐根相加给 (6)，未对整张周期表选实势。

现在用[无移除作用的二阶式 (3)](../localcost/lift.md#标量二次项和作用余量)及 (5)–(6)。在给定的窗口内，扣去共同常数后
$$
   V_h^0+\frac{T}{2e}S_h
      =\mathfrak M_h(X)+\tfrac12(Z,K_A(u)Z)
             +O\big(n^3(g^2+u g+u^2)\ell^k\big).                  \tag{7}
$$
按 (2) 有 $u\le D\sqrt a$，误差至多 $C_D n^3 a\ell^k$。若只在零角作标量二阶展开，或者用每粗站 $O(u)$ 的误差，这个精度都会丢失。

## 有质量行列式和面平均

对 $u>0$，有
$$
        K_A(u)^{-1}
             =\alpha_s^{-1}I+s p_s(\mathcal L_A+u s^{-2}I)^{-1}p_s^*.
$$
在固定 $u,s$ 后周期足够大时，其对角元由逐路径去相位及三维块均值一致控制，常数不依赖 $u,s$。因 $K_A(u)\le\alpha_s I$，可用[高斯标量的圆盘截断](../localcost/lift.md#小正质量及圆盘截断)将 (7) 积到全域，每站对数只损失 $O(e^{-c\ell^2})$。保留复行列式，略去与终点键无关的常数。两种次序的高斯消元给
$$
    \log\frac{\det K_A(u)}{\det K_0(u)}
       =\log\frac{\det(s^2\mathcal L_A+uI)}{\det(s^2\mathcal L_0+uI)}
        -\log\frac{\det(s^2\mathcal L_A+uI+\alpha_sP_s)}
                       {\det(s^2\mathcal L_0+uI+\alpha_sP_s)} .      \tag{8}
$$

第二项在每个粗站至多 $C g^2\ell^k+o_n(1)$。按[原软钉的二次量证明](../localcost/gaussian.md#原软钉只留二次量)，把原来的 $I$ 换成 $(1+u)I$，随后加 $r(\alpha_sP_s-I)$。原证明中 (6) 的面上界 $\rho=Cg\ell^6$ 由[细面提升 (2)](../localcost/lift.md#结论)成立。齐次质量和一阶恒等迹的权改为
$$
      \left(1+\frac{l}{6s^2+1+u}\right)
                 \left(\frac{6}{6+(1+u)s^{-2}}\right)^l
                         \le C e^{-cl/s^2} .
$$
因此仍只付 $O(\rho^2)$。剩余局部迹的统一隙、块列二阶范数及两次导数界在分母加 $uI$ 时不变，因 $0<u\le1$，给 $O(\rho^2(1+|\log\rho|)^k)$。全部绕圈项在逐个 $N,T$ 先送周期时消失。

第一项按[带质量的闭路展开](../convex/pinned.md#有质量回路界)，每粗站为
$$
       s^3\sum_{l\ge1}\frac{(1+T\epsilon^2/6)^{-l}}{l}
                        b_l(A)+o_n(1),
$$
$b_l$ 按细根点取平均，只计在覆盖格闭合的步列。余面 $W_h$ 受中心化曲率窗限制。按[指定周期的实面测度](../localcost/mesh.md#给定周期后的实面测度)，纯 Maxwell 权除去恒面常数后给出同一中心对称凸集上的条件高斯。应用[任意确定回路权的指数矩 (1)](../localcost/average.md#结论)，在分子与分母的有符号对数比较中都可将上式替换为恒场 $a^3d_{\epsilon,T}(k_0/(na)^2)$ 和零场值零，各付 $O(g^2)+o_n(1)$ 每粗站。上界用正指数矩，下界用 Jensen。平坦纤维未留下额外常数。

## 换回真实压强

将限制周期 $k_0$ 和零周期的两份真实积分都限制到 (3) 事件。按 (4) 取 $j=h$，真空常数完全相消，余下按 (7)–(8) 比较。恒面 Maxwell 费用每物理体积正是 $Q(k_0/(na)^2)$。先送体积并使用[给定整数周期的极限](../diagonal/magnet.md#结论)，得到
$$
  |J_{N,T}(B)-d_{\epsilon,T}(B)|
     \le C_D(a^{-2}+T a^{1/4}+T^2 a)\ell^k
     \le C'_D a^{-2}\ell^k .                                      \tag{9}
$$
取各有限体积原中心时，该极限与冻结时一致，此处均在每个 $N,T$ 先取这个极限。

任何 $T\ge1$ 还有独立的 $O(\epsilon^{-2})$ 上界。直接使用[最细格比较](../localcost/mesh.md#最细格直接比较)，在原作用和比较高斯上同时保留 $T\epsilon^2\|Z\|^2/2$。势差仍为 $g_N^2$ 乘有正四次首项及有界二次系数的多项式，逐站 Jensen 用的高斯对角上界不增。由比较高斯的质量平方 $T\epsilon^2+g_N^2$ 去掉 $g_N^2$，行列式按每站 $O(g_N^2)$ 改变，可对质量积分协方差对角，$T\epsilon^2>0$。按相同质量的回路权用上节的面平均，得所称最细格估计。

最后由[周期一的余项](../diagonal/quantum.md#平移面整数)，将 $B$ 换成长度 $b_\epsilon$ 的代表。格回路项也有相同周期，因各个方向的闭路投影面积为整数。取满足 $a_h^{3/2}(T+b_\epsilon)\le1$ 的最小充分高 $h$，则 $a_h^{-1}\asymp(T+b_\epsilon)^{2/3}$。若 $N>h$ 用 (9)，若 $N\le h$ 用 $\epsilon^{-2}\le a_h^{-2}$。这就证明 (1) 第一式。

在固定 $B,T$ 时令 $\epsilon\to0$，用[连续磁密度代价](../convex/constant.md#结论)和[常场的桥极限](../localcost/gaussian.md#常场的系数)。后者令 $u_l=l\epsilon^2/3$，多出的确定权只使常场极限乘 $e^{-Tu/2}$，同一可积上界适用。得到 (1) 第二式。再由 $\mathcal L_T(TB)=T^{3/2}\mathcal L_1(B)$ 得连续的协同极限。格上还有
$$
                  T^{-3/2}d_{\epsilon,T}(TB)=d_{\epsilon\sqrt T,1}(B),
$$
故在 $\epsilon\sqrt T\to0$ 时有同一协同极限。此处的 $T$ 只作真实二次势增量，从未移动反项的校准。
