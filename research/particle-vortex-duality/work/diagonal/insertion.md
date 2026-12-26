# 不作二次重排的局部质量插入

**研究推导，待复核。** 沿用[磁通唯一性](unique.md)中的有隙构造。先在配平点工作。记 $a_h=d5^{-h}$、$\epsilon=a_N$、$g_h=e\sqrt{a_h}$、$\ell_h=-\log g_h$。$q$ 属高度 $h$，$x\prec q$ 表示相应较细站在其下方，含同层的 $x=q$。固定 $e,d,\kappa$，取 $h$ 充分大，常数可依赖这三者。$C\ell_h^C$ 表示固定幂次的上界。$U$ 是[当层单位下](profile.md)的实小数据，$F_h(U)$ 是有限格临界解。

## 定义与场界

取实方向 $\mu(u)=\mu_*+u\epsilon/e$，它在作用中增加 $u\,e\epsilon^2\sum \rho^2$。以点表示在零求导。记 $S_j$ 为从高度 $j+1$ 到 $j$ 的 $\mathrm{SS}$，包含该步 $125$ 个站的和，作用取实际的 $W_{j+1}(\mu(u))$。令
$$
   \sigma_j(y,F)=\dot S_j(y,F)-\dot S_j(y,0).
$$
实测试表 $f$ 在各高度的取值记为 $f_j(x)$，均不超过一。定义
$$
 \begin{split}
 C_h(q,U;f)={}&\frac{\epsilon}{e}
            \sum_{x\prec q,\ x\text{ 在 }N} f_N(x)|\psi_F(x)|^2\\
    &+\sum_{j=h}^{N-1}\sum_{y\prec q,\ y\text{ 在 }j}
                                      f_j(y)\sigma_j(y,F),
               \qquad F=F_h(U).                                   \tag{1}
 \end{split}
$$
$\psi_F$ 用最细归一单位，在高度 $N$ 正是 $g_N z_N$。在复数据上以两标量槽的积延拓模平方。由[总作用恒等式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L109-L132)及逐层临界性，
$$
   \sum_q C_h(q,U;1)
       =\sum_q\big(\dot W_h(q,F_h(U))-\dot W_h(q,0)\big).            \tag{2}
$$
这是总和等式，逐站的 $C_h$ 沿用实际的子块归属。若在逐站表达时改用右边的系数，二次重排会将测试权移到别的站点。

在统一的充分小复数据球上有
$$
 \begin{aligned}
     |C_h(q,U;f)|&\le C a_h\|U\|_\infty^2,\\
     |\partial_{U_{z_1}}\cdots\partial_{U_{z_k}} C_h(q,U;f)|
      &\le C_k a_h\,\|U\|_\infty^{(2-k)_+}
                    e^{-c\max_j d_T(q,z_j)}\qquad(k\ge1).           \tag{3}
 \end{aligned}
$$
键数据按起点编号，实虚分量分别取偏导。若仅在 $q$ 下方各值都不超过 $\xi$，右端还可乘 $\xi$。对实数据，读数为实，在两份数据都小且由实站函数作规范变换关联时取值相同。确实[小场解的规范提升](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmProof.lean#L314-L325)保持最细逐点模长，并由[各级数据公式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEni.lean#L32-L42)在每个较细高度给相应站规范。相位是提升函数在对应块内的均值，键差由长线求和得到，标量由树相位和协变 Laplace 算子得到。逐站 $S_j$ 具有[规范与共轭不变性](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L28-L43)，取差商后仍成立。

**估计证明。** 用[质量稳定性 (2)–(3)](stability.md#变量和局部界)，在方向 $\epsilon/e$ 上有
$$
       \|\dot W_j\|_j\le C a_j,\qquad
       \|\dot S_j\|_j\le C a_j g_{j+1}\ell_{j+1}^8 .
$$
此处范数按高度编号。导数可由实差商逐点取极限，在固定有限维数据盘上有界全纯族的收敛给相同导数界。一阶数据项由常相位和共轭对称消失。$F_h(U)$ 在高度 $j\ge h$ 的归一数据 $U_j$ 满足
$$
             \|U_j\|_\infty\le C5^{-(j-h)}\|U\|_\infty .
$$
见[小场解的跨级估计](vacuum.md#同一数据的两个解)。对每一数据坐标，改变 $U$ 在 $z$ 的值时，$U_j(y)$ 的导数还带有 $e^{-c d_T(q_y,z)}$，$q_y$ 是 $y$ 的第 $h$ 层祖先。为此用[单开关局部界](fluctuation.md#内部的-hessian-比较)控制第 $h$ 层解的值和差分。读较细数据时，键平均与树相位仅用该块及相邻位置。标量的二阶项可先用第 $h$ 层临界方程写成 $5^{-2(N-h)}$ 乘第 $h$ 层残差的协变块延拓，再乘 $5^{2(N-j)}$，故保留上述尺度及指数。固定阶混合导数用最远坐标作开关，在其它坐标的固定小盘内用 Cauchy。

将 $\sigma_j$ 作为第 $j$ 层小数据的函数，逐站偏导有同层指数尾。复合 $U_j$ 时求和仍保留第 $h$ 层的指数，因为
$d_T(q_y,z)\le d_T(q_y,q_{y'})+d_T(q_{y'},z)$，第一段至多 $1+5^{-(j-h)}d_T(y,y')$。在更小固定球上取导数，使用零点无一次项，故每份在式 (3) 中的贡献至多
$$
 C_k a_j g_{j+1}\ell_{j+1}^8\,5^{-2(j-h)}
$$
乘相应指数和数据幂次。每级乘 $125^{j-h}$ 后求和，由 $\sum_{j\ge h} g_{j+1}\ell_{j+1}^8<\infty$ 得 (3)。最细裸项只在一个高度，$125^{N-h}(\epsilon/e)5^{-2(N-h)}=a_h/e$。

## 单步密度的平方小量

后续用到更强的实数据导数界，记 $\sigma_h(q,U)=\sigma_h(q,F_h(U))$。则
$$
        |\partial_{U_z}\sigma_h(q,U)|
               \le C a_h^{\,2-1/12}\, e^{-c d_T(q,z)} .             \tag{4}
$$
先说明 $\sup_{q,U}|\sigma_h(q,U)|\le C a_h g_{h+1}^2\ell_{h+1}^C$。令 $i=h+1$，$P=K^2\ell_i^8$。在[带辅助耦合的积分](contraction.md#带辅助耦合的实步积分)中同时加入方向 $W_i+z\dot W_i/a_i$，取 $|z|\le1$、$|w|\le cP^{-3}$。$w$ 改变标签位移和经典项的前因子，$z$ 只改变步前相互作用。该复盘上每个**单站**步密度都全纯，模有一致上界。具体按[一步微分中的系数估计](stability.md#一步对相互作用的微分)，两份待相加的系数有相同类型的界，$|z|\le1$ 时基准常数放大固定倍。[辅助耦合所需小量](contraction.md#带辅助耦合的实步积分)取 $C(\|U\|_\infty+P^3|w|)$ 即足够。于是[步积分定理](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStepW.lean#L81-L97)在单点系统给逐站密度有界，分别以 $w,z$ 用其全纯性部分。变换 $y\mapsto-y$ 保持窗口和每站平方和，故逐站密度对 $w$ 为偶函数。$w=0$ 时相互作用减零标签值后恒为零，所以密度不依赖 $z$。先取 $z$ 的一次系数，再用 $w$ 的偶性与 Cauchy，代回 $w=g_i$ 即得上界。这里偶性只涉及辅助位移参数。

将这个实上界除以 $a_h$，用[实轴小量估导数](range.md#单步实差)，在稍小球内得到每个偏导至多 $C a_h(g_i^2\ell_i^C)^{49/50}$。另有上述普通的 $C a_h e^{-c d_T(q,z)}$。取两个上界的几何插值，第一项的权取 $49/50$，固定对数幂可吸收到式 (4) 的幂次余量内。

## 固定高处的极限

固定充分大的 $h$，取 $f_j(y)=f(a_j y)$，$f$ 为固定紧支光滑实函数。对固定有限组 $q$，在[逐站极限](site.md#结论)的共同体积序列上，$C_h(q,U;f)$ 在统一小数据球内有唯一极限，比较两端用同一张数据表，且误差对表一致。

确实，对裸项，$R=5^{N-h}$ 时它等于 $a_h/e$ 乘 $q$ 下方 $R^3$ 站上 $f(\epsilon x)|R\psi_F(x)|^2$ 的平均。对固定周期小数据由[小场连续极限](profile.md#结论)及 Riemann 和得极限。对每个固定 $j\ge h$，$\sigma_j$ 用 $S_j$ 的小实差商。固定差商有极限，因为变动 $\mu$ 恰好属于[同一质量差的唯一性](contraction.md#结论)及[单站恢复](site.md#单站步密度)处理的 $\mu_*+s5^{-N}$。真实方向对应 $s=ud/e$。由[二阶差界](stability.md#变量和局部界)及[一步导数界](stability.md#一步对相互作用的微分)，在固定 $j$ 上差商误差对 $N$ 一致趋零。输入的较细数据由[小场嵌套](profile.md#能量和向下一级的传递)同时收敛。其余各级按 (3) 的可和尾处理。最后按 (3) 的导数尾将所读站附近的数据复制成任意大固定周期，任意其余数据的影响一致趋零。这一步只周期化背景，测试值在所读块内始终用原表。
