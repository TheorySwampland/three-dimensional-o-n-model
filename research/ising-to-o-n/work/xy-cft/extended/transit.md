# 三次窄带的驻定响应及所有有限阶的整盒密度

**研究推导，待复核。** 沿用[驻定弱矩谱](weak.md)。$p=p_t$ 的三次窄带 $\mathcal E_c(t)$ 仅指基点实不变三次磁层的延续，未规定其中所有实际能量都等于三。写
$$
             B_t=b^{3-D}|_{\mathcal E_c(t)},\qquad
                      U_c=U|_{\mathcal E_c(t)}.
$$
在基点可空。以下对每个预定有限组矩取共同小实球，仍用同一套报告。对称群沿用原来的大有限群。

## 柱上的响应

对 $z\in\mathcal E_c(t)$ 和任意半宽 $n$ 的实字母柱 $f$，定义
$$
            \mathscr D_{t,z} f=
                 \sum_{x\in\mathbb Z^3} p[(f-pf)\,\tau_x U_c z].
$$
这是绝对可和的配对。对每个预定 $1<w<\infty$，其在 $B_n$ 上的有号测度相对 $p$ 的密度 $Z_{t,z,n}$ 满足
$$
     \boxed{\qquad
             \|Z_{t,z,n}\|_{w,p}
                        \le C_w(1+n)^3 |z| .
             \qquad}                                               \tag{1}
$$
若 $f$ 为粗表上的柱，以 $Kf$ 表用细表生成粗表后的均值，则
$$
                 \mathscr D_{t,z}(K f)=\mathscr D_{t,B_t z} f .
                                                                    \tag{2}
$$

证明 (1)。取 $\|f\|_{w',p}\le1$，先减去均值。令 $P_<$ 为三次窄带以前的全部低层，含真空。将 $U_c z$ 依照[零投影的局部层](weak.md#一次给出整个终端)分为不变柱 $Z_l$，半宽 $l+C$，逐层满足 $P_< J Z_l=0$。具体在每层用同一有限柱右逆扣下较低坐标，全部改动之和为零。由[任意预定矩的提升](../analytic/packetmoment.md#合成与空间尾)，任取充分大的 $v>\max(w,2)$ 有
$$
                       \|Z_l\|_{v,p}\le C_v e^{-c_v l}|z| .
$$
取 $l=0$ 包含第零份。每个 $|x|\le C(1+n+l)$ 的配对只付 $\|Z_l\|_w$ 乘常数。

更远时，先平均两处各自的私有数，再在半径 $|x|/4$ 的两球面各自条件平均。两份实际代表的乘积给出原来的配对，因[球面芽分隔](../tag/wall.md#任意固定分隔面)。对 $f$ 用[弱矩热转移](tube.md#任意有限矩之间的固定低带)的去真空版本，取幂 $\omega>0$。对 $Z_l$ 同样用去 $P_<$ 的版本，取幂 $3-\xi$，$0<\xi<\omega/2$。两者在 $w',w$ 的普通 Hölder 费用为
$$
              C\left(\frac{1+n}{|x|}\right)^\omega
                 \left(\frac{1+l}{|x|}\right)^{3-\xi}\|Z_l\|_w .
$$
在远处按壳加和，因 $3+\omega-\xi>3$，所得至多 $C(1+n+l)^3\|Z_l\|_w$。对 $l$ 合计即得 (1)。这里 $w>2$ 时测试可只给低于二的矩。

对 (2)，将细表上的 $x$ 按 $x=by+e,\ e\in J_b$ 分组，每组先给定全粗表，得到 $\tau_y\mathcal P U_c z=\tau_y U_c B_t z$，所有换序由刚证的绝对收敛许可。

## 反向的一步和固定检测柱

记 $\mathcal B_p$ 为[一份整胞的条件协方差 (3)](../equator/columnpair.md#取一份连续的局部泛函)。对 $s>1$ 固定，$p_0>s/(s-1)$ 足够大，$m$ 足够大时有
$$
 \begin{aligned}
     |\mathcal B_p(f,V)|&\le C\|f\|_{p_0,m;p}\|V\|_{s,m;p},\\
     \mathcal B_p(f,U_c z)
                     &=\mathscr D_{t,z} f-
                                  \mathscr D_{t,B_t z}(\mathcal L f).
 \end{aligned}                                                       \tag{3}
$$
第一式只用[完整环](../tag/local.md#结论)及两次截幅。第二式将给粗表的部分按 (2) 同样分组。确需 $\mathcal L f$ 或一般有层尾的输入时，先在有限半宽上计算，(1) 按层控制绝对和，[终端预测](weak.md#一次给出整个终端)及其单位置版本允许固定次数的操作。

对 $\|f\|_\infty\le1$，$pf=0$，支在 $B_n$，任意固定 $p_0<\infty$ 及 $m$ 有
$$
   \|\mathcal L^l f\|_{p_0,m;p}\le C_m(1+n)^{C_m} e^{-c l},\qquad
   \|(1-\Pi_r)\mathcal L^l f\|_{p_0}
                   \le C e^{-c r}\quad(r>C_b(1+n)).                \tag{4}
$$
第二式来自给整张终端的一次预测。第一式在一阶先把末端模一测试的生成输入在初始半宽 $D=\lfloor e^{\eta l}\rfloor$ 内换成指定常数。由[单个细位置的影响](../relative/reverse.md#擦去初始中心)，代价至多 $C(1+D)^3\kappa^l$，$\kappa<1$，$\eta$ 充分小。$D\ge C(1+n)$ 时余下两份输入不再共用私有数，去真空的磁球面预测给 $C((1+n)/D)^\omega$。$D$ 较小时用一。与模界及第二式插值后加层权即得。可以先将 $\|B_t^{\pm1}\|$ 控制在 $e^{c/4}$ 内，故由 (3)
$$
            \mathscr D_{t,z} f
                  =\sum_{l\ge0}
                    \mathcal B_p(\mathcal L^l f,U_c B_t^l z) .     \tag{5}
$$
这里用 (1) 的连续性使末项趋零。$c$ 可随给定有限矩改变。

取[有限柱基下的投影坐标](../analytic/frameinverse.md#低层有共同左逆)识别 $\mathcal E_c(t)$，也可用 Gram 的正平方根归一到正交坐标。对每一固定柱 $f$，$\mathscr D_{t,\cdot} f$ 在基点连续，且
$$
             \mathscr D_{0,z} f=D_z f
$$
为[基点的真实三次磁响应](../equator/reverse.md#将反向测试的和式还给真实磁方向)。确实 $U$ 取自同一[右逆级数](../analytic/stationarypacket.md#结论)，二阶多项式层尾可一致截短。每个固定传递次数，给有限字母表作后验，由共同正底和[有限步重启收缩](../analytic/magnetickernel.md#真实核的收缩)在基点连续，放开半径时用完整带。以上证明 (1) 的远距尾对固定 $n$ 一致趋零，故只用二阶便可先截到有限位置、再取极限。基点右逆与原来的提升相同，因为两者之差在 $\ker J$ 而在整胞更新下不衰减。

选择 $\mathbf F=(F_i)_{1\le i\le\dim\mathcal E_c(0)}$ 使 $J_0^x z=D_z\mathbf F$ 可逆，后文约定
$$
                        J_t^x z=\mathscr D_{t,z}\mathbf F .
$$
于是一整只共同实球的 $J_t^x$ 均有共同有界的逆。三次层为空时这些矩阵及相应项都按空处理。
