# 变半径的标记势和薄带估计

沿用[以边为单位的代表](span.md)与[有序角流](ordered-current.md)。固定有限 $N\ge2$ 和一个有序温度，磁化方向 $e=(e_1+e_2)/\sqrt2$，$e'=(-e_1+e_2)/\sqrt2$。$a_i,b_i$ 分别为头两个坐标的绝对值。以下把 $t$ 读成全部象限角和剩余投影 $z$，$\partial_i$ 只动象限角 $t_i$，所以
$$
        \partial_i a_i=-b_i,\qquad \partial_i b_i=a_i .
$$
$N_i$ 为第二色均值，与分量数 $N$ 区分。$A_{ij}=\beta\mathbf1_{i\sim j} y_i x_j$，$c_{\{i,j\}}=A_{ij}+A_{ji}$。

**结论。** 在此设定下，[磁源消总量](balance.md)的 (1)、(2) 与[远处薄带估计](strip-tail.md)的 (1) 仍成立。采用下文指定的 $D_i$ 与修正系数。任意固定 $\epsilon>0$，薄带宽 $\epsilon R$，外壳半径 $L R$，$L_0\le L\le R^{2.01}$。不要求投影后的半径有正下界。

## 一　带权局部矩与路径

令 $Q=Q_R$，取 $g$ 支在 $Q$ 的有界实数阵列。写
$$
 U_i(g)=R^{-2}x_i^{-1}\sum_j (K^1_{ij}-a_i a_j C^\sigma_{ij})g_j,
 \qquad \eta_i(g)=-\partial_i\sum_j g_jx_j.
$$
采用[标记势 (1)–(5)](scalar-variance/potential.md)。该文全部结论适用。以下分步说明其输入在此处的验证。

1. 固定正场 $he$，取[唯一的平移不变态](face.md)，它是纯态，$h\downarrow0$ 时趋于所选纯态，且其磁化有下界 $m$，由压强凸性即可。给定另一轴及 $z$ 的正边界符号替换不改变另一轴的正磁化，故仍为同一态，两色独立。正场和零场都能用[冻结符号的截断二点](scalar-variance/projection.md)与[局部钉扎代价 (1)–(7)](scalar-variance/field.md)。后者在正场所用的三个步骤也不变。向量高斯支配容许任意分量的齐次单点场，单轴投影的 $a^{-1/2}$ 一致可积，额外场边接到正鬼点。常数在 $0\le h\le1$ 中一致。
2. [角度输运 (1)–(7)](scalar-variance/transport.md)本身允许任意 $N$。必须在原球面律上平均，才有 $\mu K^1_{ij}=\nu(Y_iY_j)$。给定 $z$ 后无需此等式。正场的第一色符号参数仍为 $\beta a_i a_j,s a_i$，$s=h/\sqrt2$，故[标记路径的热力学极限](road.md#一全格参数与能量)逐字适用。可在偶周期盒传递，单条路径只需有限组振幅重加权的配分比，正场下停止概率有同一几何下界。向零场传递时，单点预测的路径不等式[对任意分量成立](predict-ward.md#一任意共同的观测集)，故碰到距离 $l$ 的整面仍有 $C/l$ 的平均质量上界。具体地，逐个有限的观察集先取正场周期极限，然后用整面反射及[最大相关](maximal.md)。最大相关的常数与场无关。因此[零场的有限完成路径和](scalar-variance/potential.md#五零场的实际标记路)无漏失。
3. 对每个 $i$ 有 $0<M_i\le C a_i,\ 0<N_i\le C b_i$，正性几乎处处，由单点条件均值与沿路传播可见。计算 $BU=v\eta/R^2$ 时 $-b_i\partial_{a_i}$ 只作用于第一色，故没有额外半径因子。互伴随、非负源时的 $0\le U\le C_gR$ 及[能量式](scalar-variance/potential.md#二幂次能量)只用这一等式和逐点变分。源 $\eta$ 在所有有限阶范数中的距离尾也不变。
4. [保留集与代表 $\pi$](road.md#二小磁化集)仅要求两色各自的小磁化事件估计。对 $x$ 用第一坐标的单分量估计及 $\log(1/a_i)$ 的单点指数矩，$y$ 用第二坐标，同一盒中无需两者独立。两个时刻的覆盖仍成立，因为所有 $z$ 固定，活动点的 $a$ 不增、$b$ 不减。因而仍有代表路径、伸长及重数的拉伸指数尾和[绕行权 $W$](scalar-variance/shell.md#一两种空间梯度及局部高矩)的全部有限阶矩。沿增角路径的单段生存概率及跳率不变，点上累计时间仍至多 $\pi/2$。保留集上的 Sobolev 估计、首次到达后的 Hölder 和全格矩的自洽不等式随之成立。

特别得到对每个固定 $q<\infty$ 及 $\|g\|_\infty\le1$
$$
   \sup_i\mu|U_i(g)|^q\le C_q,\qquad
                  \mu\sum_a c_a |\nabla_a U(g)|^2\le CR.           \tag{1}
$$
第一式用[带权矩的去权](macro-potential.md#随机势在空间上的紧性)，只需 $v_i$ 的很小负次幂。这里由两色均值的[负矩](span.md#一两色自由距离)和 $a_i,b_i$ 的小值上界也可直接得到。由平移整个源至半径 $2R$ 的盒，把局部矩改成单点矩，如[固定半径的 (3)](scalar-variance/shell.md#一两种空间梯度及局部高矩)。第二色均有对应结论。

## 二　使用边代表的外壳能量

对任一实数阵列 $U=U(g)$ 写
$$
       U^\sharp_a=U_{p(a)},\qquad U_i^\circ=U_{q(i)},\qquad
                           \widetilde U_i=U_{\pi(i)}.
$$
前两个采用[固定距离的边代表](span.md#结论)，后一个采用保留集。以下证明
$$
    \mu\sum_{\substack{a=\{i,j\}\\ LR\le|i|\le 2LR}}
                      c_a|\nabla_a U|^2\le CR L^{-1/100},
                  \qquad 1\le L\le R^{2.1}.                       \tag{2}
$$
采用[外壳能量证明](scalar-variance/shell.md)中 $D=L$ 的尺度，为免混淆，记实际空间半径为 $l=LR$，$\xi=R/l^3$。$\langle\cdot\rangle_l$ 对固定倍 $l$ 盒的点或边求和除以 $l^3$。先取 $0\le g_i\le1$。

[两种代表估计 (2)](span.md#结论)给出
$$
 \mu\sum_i D_i^{-1}
       \left(\sum_{j\sim i}|U_i^\circ-U_j^\circ|^2+
              \sum_{a\subset Q_3(i)}|U_i^\circ-U^\sharp_a|^2\right)
                              \le CR .                              \tag{3}
$$
若 $i$ 在保留集内，$|U_i^\circ-U_i|$ 也满足这一估计，因为对应的边两端 $x,y$ 皆至少为保留阈值。确实低点集在填孔前已经扩大两步。由 $D_i$ 的 $7/4$ 以下各阶矩，[原梯度估计 (6)–(7)](scalar-variance/shell.md#一两种空间梯度及局部高矩)现在给
$$
 \mu\left\langle T_i
       \left(|U_i^\circ-\widetilde U_i|^2+
                \sum_{a\subset Q_3(i)}|U^\sharp_a-\widetilde U_i|^2\right)
                 \right\rangle_l
                              \le C \xi^{63/100} .                 \tag{4}
$$
$T_i\ge0$ 是任意有一致全部矩的权。具体地，沿从 $i$ 到 $\pi(i)$ 的确定坐标路使用 (3) 控制 $U^\circ$ 的差，最后一步用保留点处的补充估计。取 $63/50<p<14/11$，由 $p/(2-p)<7/4$ 及 Hölder，每个固定步的 $p$ 次方均值至多 $C\xi^{p/2}$。按代表位移分组，取略小幂吸收其拉伸指数尾，再取 $63/50$ 次幂支付梯度，余下幂及权用高矩。对任意固定近邻边 $a,a'$ 的 $U^\sharp_a-U^\sharp_{a'}$ 同样有带权二阶代价 $C\xi^{63/100}$。

对 $\widetilde U$，原[对称性与空间插值 (8)–(10)](scalar-variance/shell.md#二对称性与空间插值)没有用坏孔里的原梯度。总量仍由扣除核的对称性控制，故
$$
 \mu\langle\widetilde U^2\rangle_l\le C_\epsilon L^{-7/5+\epsilon},
 \qquad
 \mu\langle T_i D_i\widetilde U_{i+k}^2\rangle_l
                                      \le C_k L^{-11/10}            \tag{5}
$$
对固定 $k$ 成立。后式使用[大电阻边的稀疏计数 (11)–(14)](scalar-variance/shell.md#三在大电阻边上读取代表点势)，只须把边计数换成点计数。相距 $\log t$ 的 $j$ 个点同时 $D_i>t$ 的概率至多 $C_j t^{-9j/5}$，比所需 $8j/5$ 更强。格点最大值估计只作用于保留集延拓，$\widetilde U$ 的梯度有同一全部矩权 $W$。因此 (5) 不需要单条原边的逆矩。由 (4) 及 $\xi\le L^{-3}$，(5) 第一式亦适用于 $U^\sharp$ 的近边值。

现在在原[壳的能量式 (16)](scalar-variance/shell.md#五壳的能量式)中**先**合并每条无向边。$j_a=A_{ji}-A_{ij}$ 是真角流的条件均值，$a=(i,j)$ 沿正方向。括号为
$$
 \frac12 c_a(U_i^2-U_j^2)+\frac12 j_a(U_i^2+U_j^2).
$$
换为 $j_a(U^\sharp_a)^2$ 的代价至多 $C c_a|\nabla_a U|(|U^\sharp_a|+|\nabla_a U|)$。乘 $O(1/l)$ 的截断差，再求和取期望，由 (1)、(4)、(5) 得
$$
           C l^{-1}R+C_\epsilon l^{-1}\sqrt R\,l^{3/2}
                                         L^{-7/10+\epsilon}
                \le C R(L^{-1}+L^{-1/5+\epsilon}).
$$
第一项还可保留 $R/l$。余项才用[有全部矩的流势 (15)](scalar-variance/shell.md#四把反对称流写成空间散度)分部求和，它需要的次高斯界是[一般角流 (3)](ordered-current.md#空间谱)。格差落在截断上给 $C_\epsilon l L^{-7/5+\epsilon}$。落在 $U^\sharp$ 上，只比较位置相邻的两条同向边，代价
$$
     C l^2\,\mu\langle
          T_i |U^\sharp_a-U^\sharp_{a'}|
                         (|U^\sharp_a|+|U^\sharp_{a'}|)\rangle_l
         \le C l^2\big(\xi^{1/2} L^{-11/20}+\xi^{63/100}\big).
$$
确实将括号内两项换为 $\widetilde U_i$，误差由 (4) 和 Cauchy 支付，代表项由 (3) 和 (5) 后式支付。末界至多 $CR L^{-1/100}$，因为 $L\le R^{21/10}$。能量式中原源项仍有拉伸指数尾。对有符号 $g$ 分正负部合并，证明 (2)。

## 三　双侧估计

在[源区消去](balance.md#选择系数)中把电阻平均替换为
$$
                   \bar d=R^{-3}\sum_{i\in Q}\bar D_i,
$$
其余不变。这里用 [新权的定义 (6)](span.md#三两层好壳与十条射线)，正符号钉扎仍在 $Q_{2R}$。由[钉扎误差和微分 (7)–(8)](span.md#四能量与局部变化)，$d$ 和 $\bar d$ 的替换仍有同样界，修正系数的带权角导数有 (4) 所述 $O(R^{-3})$ 的 $p>1$ 阶范数。原推导中的 $M_i/a_i,N_i/b_i$ 一致有上界，$c_i(g)/a_i$ 的估计只用单轴小值与符号协方差。因此该页 (1) 保持成立。固定投影 $z$ 后若需在象限端面截断，$a_i b_i\le\sin t_i\cos t_i$，故仍可消去截断。

在互换两端后，记 $u_i$ 为支在平移盒 $B$ 的全一源势，用该页的未钉扎系数。需要估计
$$
       R^{-3}\sum_{i\in Q} x_i(\alpha g_i-\gamma)u_i .
$$
先换成 $u^\circ_i$。由[端点替换 (3)](span.md#结论)，所付代价至多
$$
     C R^{-3}\Big(\sum_Q D_i\Big)^{1/2}
                           \Big(\sum_Q\mathfrak e_i(u)\Big)^{1/2}.
$$
当系数不为零时第一因子至多 $C R^{3/2}$。再由消总量减去 $u^\circ$ 的普通平均，一阶 Poincaré 及[相邻代表 (2)](span.md#结论)给同一个界乘 $R$。因此平方仍至多为 $C/R$ 乘固定步扩大盒内的原 $u$ 空间能量。取期望并平移求和，用 (2) 即得[盒均值 (2)](balance.md#结论)。

## 四　薄带中的原位置

对 $V=\alpha_R U(g)-\gamma_R U(\mathbf1_Q)$，取 $V^\circ,\widetilde V$ 如上。为得到[远带平方和](strip-tail.md)，只须重做该页 (3) 中的加权平均。所需结论为
$$
          \sum_{B\in\mathscr B_L}
                   \mu|\langle x(V-\widetilde V)\rangle_B|^2
                                    \le C L^{-\delta}              \tag{6}
$$
对某个固定 $\delta>0$。先沿格边在 $V^\circ$ 上走到保留点，另加初始和最终的端点替换。初始步**保留** $x_i$，对应 (3) 的带权端点代价。最后一步在保留集一跳可达原位置，电导有固定正下界。中间每步用附近的 $D_i$ 乘 $\mathfrak e_i$。从而在代表位移不超过 $b=\lceil C_1\log^4(2R)\rceil$，且距起点 $4b$ 以内没有 $D_i>R^{2-1/50}$ 的位置，(6) 的代价至多为
$$
      C b^C R^{-3}R^{2-1/50}\cdot R L^{-1/100}.
$$
这里用了 (2) 及每条原边的多项式于 $b$ 的重数。坏点的平均先平方，再用[远带 (4)](strip-tail.md#二从真实均值换成代表均值)的两点计数。[稀疏界 (1)](span.md#结论)允许同一指数 $17/10$。所有原值与替换值均有一致单点高矩。原证明于是给出 (6)，无需无权原值的逐点二阶替换。

这就给出了该页 (5)。其后保留集上的离散迹证明只用 (5) 及 $\widetilde V$ 梯度的 $W$ 权。全体起点的恢复使用第一色逐点增加角度的路径。在零场及投影给定时，每个点可用的时间仍至多是 $\pi/2$。在远处活动时修正系数只读 $Q_{3R}$，保持不变。故首次到达保留集的估计也不变，最后得到
$$
      \boxed{\quad
        R^{-3}\!\!\sum_{\substack{LR\le|i|\le2LR\\ |i_j-s|\le\epsilon R}}
                  \mu[K_i^2 v_i^2 V_i^2]\le C\epsilon L^{-\eta}
             \quad}                                                  \tag{7}
$$
对 $L_0\le L\le R^{2.01}$、固定 $0<\epsilon<1$ 和充分大 $R$，常数不依赖 $\epsilon,L,R,s$，$\eta>0$。权 $K_i$ 可取任意有一致全部有限阶矩的非负随机量。
