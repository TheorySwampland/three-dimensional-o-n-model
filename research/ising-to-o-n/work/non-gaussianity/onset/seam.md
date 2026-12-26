# 两道割之间删去一条普通桥的报告密度

**研究推导，待复核。** 三维零场最近邻单位球面，固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)取[该温度的周期热力学极限](../../continuity/sphere.md)。本页不用 W。把[相邻两层的高斯观测](../../../../phase-diagram/work/xy/slice.md#一道割面)接成沿边的布朗桥。对两处相隔宏观距离的真点，删桥后的观测密度不能按端点平均保持平方有界。观测只在两点各自所在的一道割上，读数具有固定的非零噪声。

## 两处观测

取[宽二荷纪录](../twoplane/regular.md) $3/2<\rho<2$ 的一列 $R$，$z=s^1+\mathrm i s^2$，
$$
  g_R=\langle z_0\bar z_{Re_1}\rangle,\qquad
  X_R=\sum_{x\in Q_R}\langle z_0\bar z_x\rangle\asymp R^3 g_R .
$$
所有格距估计也可先在每个 $R$ 的充分大偶周期图上使用。取中心 $o_1=0,o_2=R e_1$。选充分小的固定 $c_0>0$。在每个中心周围半径 $r\in[c_0 R,2c_0 R]$ 的格点立方体上取全部出边，记为 $E_r$，边 $e=xy$ 从内向外。一次割的参数为 $A=(r,u)$，$1/4\le u\le3/4$。用 $\sigma$ 表整数半径及实参数的均匀乘积概率。两中心的参数分别记为 $A,B$，两次选取独立。

每条出边独立给出
$$
   Y_e=a_u s_x+b_u s_y+\xi_e,\qquad
   a_u=\sqrt{\beta_*(1-u)/u},\quad
   b_u=\sqrt{\beta_*u/(1-u)},\quad \xi_e\sim\mathcal N(0,I_N).
$$
记 $c_{ei}$ 为其中 $s_i$ 的系数。第二道割同样给出 $Z_l$。以 $P_{AB}$ 表两道割的真实联合律。对第一割的任一端点 $i$ 和第二割的任一端点 $j$，以 $\mu_{ij}$ 表[实际时间的普通桥](../traceaxis/active.md)，质量
$$
              V_{ij}=2\langle s_i^1s_j^1\rangle .
$$
以 $\mu_{ij}/V_{ij}$ 抽桥，扣去它的实际时间 $T$，在余图上取零场自旋 $\widetilde s$，含半径 $\sqrt{1-T}$。上式的两个自旋都改用 $\widetilde s$，噪声不变。对这份两割联合律记作 $Q_{ij}^{AB}$，定义
$$
      r_{ij}^{AB}=\frac{dQ_{ij}^{AB}}{dP_{AB}},\qquad
      M_{el}^{AB}=\frac12\sum_{i,j} c_{ei}c_{lj} V_{ij}\, r_{ij}^{AB}.
$$
核 $M$ 在 $Y,Z$ 处取值。所有密度都已对桥平均。固定 $R$ 时也可沿有限体积公共子列取光滑化前的弱极限，似然比在每个紧集一致收敛。因信号有界，密度的任意固定正矩在该次极限有共同可积上界。

## 结论

记 $M^0=\mathbb E_{P_{AB}} M$，下式二范数对边指标取 Hilbert–Schmidt 范数，$\|\cdot\|_{\rm op}$ 是算子范数。对所有充分大的 $R$ 和 $0<\epsilon\le 1$，
$$
 \boxed{\quad
   (\sigma\otimes\sigma)\left\{(A,B):
         \mathbb E_{P_{AB}}\|M-M^0\|_{\rm op}^2
                           <\epsilon R^2\right\}
                                   \le C\big[\epsilon+(R g_R)^2\big] .
       \quad}                                                       \tag{1}
$$
可把右端条件中的算子范数换成二范数。特别，按两道割上各约 $R^2$ 条边平均，有
$$
 \boxed{\quad
   \int\frac1{R^4}\sum_{e\in E_r,\, l\in E_{r'}}
        \sum_{i\in e,\,j\in l}
       \chi^2(Q_{ij}^{AB}\Vert P_{AB})\,d\sigma(A)d\sigma(B)
             \ \gtrsim\ \frac1{(R g_R)^2}
                           \longrightarrow\infty .
        \quad}                                                      \tag{2}
$$
全部端点都相隔 $\asymp R$。发散由[磁红外振幅消失](../summable/vanish.md)给出。$N=3,4$ 时[严格磁幂](../summable/strict.md)给右端的正幂增长。(1) 若直接用 $M$，右端只需 $C\epsilon$。

## 沿每条边连续读取

用独立于自旋的标准 $N$ 维布朗桥 $W_e(u)$，$0\le u\le1$，在各出边插入
$$
    D_e(u)=\sqrt{\beta_*}\big[(1-u)s_x+u s_y\big]+W_e(u) .
$$
则 $Y_e=D_e(u)/\sqrt{u(1-u)}$。一条边上两端固定时的布朗桥测度乘热核
$p_1(\sqrt{\beta_*}s_x,\sqrt{\beta_*}s_y)$，正是经过这条边的布朗运动各段转移密度的乘积。这里布朗运动每坐标的时刻一方差为一。单位长度使两端热核正比于原边权，比例与自旋无关。由此，给定整道割的 $D_e(u)$，割内与割外条件独立。不同道割嵌套时，内侧的条件律只读当前割。这个性质用于**初图**。

在每个中心的 $c_0 R/2$ 盒上取同形的非负光滑概率窗，除以 $\sqrt{g_R}$，相应真实自旋加权和为 $U,V$，各有 $N$ 个坐标。二阶矩一致有界，由普通盒和估计得出，全部固定阶矩由[同轴实根界](../continuation/response/ising.md#固定空间分块的双层窗口)控制。并有
$$
                       \langle U^2 V^2\rangle\ge c_1>0 ,           \tag{3}
$$
上标是第二色。确实可按[轴点邻域下界](../twoplane/average.md#从近端换到一座可平均的盒)选择 $c_0$。

记
$$
          F_A(Y)=\mathbb E[U\mid Y],\qquad
          H_B(Z)=\mathbb E[V\mid Z] .
$$
分别只给第一、第二道割。它们是光滑的等变函数。在给定两道割后，内盒彼此独立，各自的条件均值不变。因此对所有 $A,B$，
$$
                  \mathbb E[F_A^2(Y) H_B^2(Z)]
                                 =\mathbb E U^2 V^2 .                \tag{4}
$$
还可让同一中心的各道割在上面的布朗桥空间同时取值。对每个 $p\ge1$ 有
$$
    \left\|\int\|D F_A(Y)\|_2^2\,d\sigma(A)\right\|_p
                    \le C_p/R ,\qquad
    \left\|\int\|D H_B(Z)\|_2^2\,d\sigma(B)\right\|_p
                    \le C_p/R .                                    \tag{5}
$$
这里的 $D F$ 是对全部标准化报告坐标的导数。

以第一中心为例。从外向内扫过所有割，逐次给出已扫过的自旋、边段和当前整割。给定这些资料的 $U$ 的条件均值是向量鞅，在每个非端时刻恰为 $F_A(Y)$。每个 $D_e$ 的二次变差为时长乘单位阵，不同边交叉变差为零。可先在给定全部自旋时用独立布朗桥算出这一路径性质，反向扫描仍成立。在开区间上 $F_A$ 随 $u,Y$ 光滑，故每段的迹二次变差为
$$
                    \int \frac{\|D F_A(Y)\|_2^2}{u(1-u)}\,du .
$$
从 $3/4$ 读到 $1/4$ 时用正向长度积分。未保留的时段或层间的跳跃只会增加全程二次变差。由鞅平方函数不等式及 $U$ 的 $2p$ 阶矩，全部保留段的和在 $p$ 阶均值有界。除以半径数得到 (5)。第二中心同理。两份鞅的滤过各自使用，不要求联合是鞅。

## 在两道割之间转一次角

取 $\Omega_{12}=1,\Omega_{21}=-1$，其它元为零。等变性给
$$
        F_A^2=\sum_e \nabla_e F_A^1\cdot\Omega Y_e .
$$
将此式乘 $H_B^2$。按[正测度分部积分](../transport/identity.md#读数的导数)及[旋转测试](../curvature/rotation.md#任意荷的精确恒等式)的办法，恰有
$$
      \mathbb E U^2 V^2
        =\mathbb E_{P_{AB}}\sum_{e,l} M_{el}^{AB}
                        \nabla_e F_A^1\cdot\Omega\nabla_l H_B^2 .
                                                                    \tag{6}
$$
此处核没有路径的存活折扣。为说明一般分量的版本，任取一枚点 $i$ 和实色 $a$，对自旋函数 $\varphi$ 有
$$
  \langle s_i^a\varphi(s)\rangle
      =\tfrac12\sum_j\int d\mu_{ij}(\gamma)
              \left\langle(\partial_{j,a}\varphi)(\widetilde s)
                                           \right\rangle_{1-T}.
$$
对多项式按普通配对，从插入腿沿路走到同色标签，按标签求和就是微分。桥质量含两倍实轴矩。每处已用接合的时间微元及剩余半径由[绝对时间密度 (4)](../traceaxis/active.md#普通链的绝对时间)给出。光滑函数可在闭球积上一致逼近到一阶。应用时先对报告噪声积分，固定图上的条件均值及所需导数均有界，因为只在有界自旋上作实场倾斜。

把 $Y_e$ 分成信号和噪声。噪声微分产生同边的二阶导数，与反对称阵收缩为零。信号微分落在第一道割时，同割系数矩阵关于两条边对称，因为反读普通桥保留全部实际耗时。故与 $\Omega$ 及 Hessian 收缩仍为零。落在第二道割时既无噪声对角项，又恰得两中心之间的 $M$，由 (4) 得 (6)。

## 两份梯度同时计费

记 $J_{AB}=\mathbb E[\|D F_A(Y)\|_2^2\|D H_B(Z)\|_2^2]$。由 (5) 取 $p=2$ 后作 Cauchy，
$$
         \int J_{AB}\,d\sigma(A)d\sigma(B)\le C/R^2 .
$$
注意 $J_{AB}$ 中两份梯度在同一份真实报告律下。对每对割，(3)、(6) 给
$$
   c_1^2\le J_{AB}\mathbb E_{P_{AB}}\|M\|_{\rm op}^2.
$$
所以 $\mathbb E\|M\|_{\rm op}^2<\epsilon R^2$ 的参数比例至多为 $C\epsilon$。由分离端点的轴向比较，$V_{ij}\le C g_R$，从而 $\|M^0\|_{\rm op}\le C R^2 g_R$。作一次三角不等式得到 (1)。再用
$$
   \mathbb E\|M-M^0\|_{\rm op}^2
     \le \mathbb E\|M-M^0\|_2^2
      \le C g_R^2\sum_{e,l}\sum_{i\in e,j\in l}
                                \chi^2(Q_{ij}^{AB}\Vert P_{AB})
$$
并取固定小 $\epsilon$ 得 (2)。同样有
$$
   \left\|\left(\int\|M-M^0\|_{\rm op}^2\,
                      d\sigma(A)d\sigma(B)\right)^{1/2}
                 \right\|_p\ge c_p R,\qquad 1<p<\infty,             \tag{7}
$$
其中所有参数共用上述布朗桥。确实先在参数上对 (6) 用 Cauchy，再对真实律用 Hölder，(5) 可取任意固定阶，$\|M^0\|_{\rm op}=o(R)$。

因此两道不同割同时看见删桥后的真实自旋，在对应位置上的取值不可用原报告密度替代。这里无法从 (2) 单独推出总变差远离零，二次矩可能来自稀有报告。与[整盒弱报告](../replica/noise.md)的区别还在于每边观测的强度，本页没有把 (2) 推到逆磁化率量级。
