# 联合真前缀和两个半空间入口的解析密度

**研究推导，待复核。** 在[两条桥的换窗](joint.md)和[双末标记](twin.md)中，把两条停止面取成同一格点真面。两份报告可以任意联合编码，包括一份不能分解为有界条数乘积的格点筛选。两枚终窗在磁反射空间中给出一整份 Hilbert 张量积。

## 联合入口

取三维零场最近邻球面、固定有限 $N\ge3$、偶周期磁化率端点 $\beta_*$ 及该温度的周期热力学极限，W 和[宽二荷纪录的磁链](../tensor/apply.md#结论)。沿用[半空间入口](../overlap/sweep.md#真前缀和首次观测)的单位。$H=\{x_1>0\}$，$\theta$ 为边界反射。起窗 $f_0,f_1$ 为开负侧的非负非零光滑紧支体窗，$g_i=\theta f_i$。两条指定普通桥同时用同一实际时间表，分别从各自起窗读到真格面入步，未付本次停留。用 $\omega_R\in\Omega$ 记两条首达前缀的任意联合可测报告，允许随格距改变，$\Omega$ 为固定紧度量空间。终端 $h,l$ 为 $H$ 内的光滑紧支体窗。以 $\Pi_{h,l}$ 为格点联合测度，未归一，先热力学后格距。取共同子列使
$$
            M_A(h,l)=\lim_R\int A(\omega_R)\,d\Pi_{h,l}
$$
对连续实 $A$ 及所述终窗同时存在。以 $P(A)=M_A(g_0,g_1)$ 计报告。两起窗对应的参考过程首次进入 $H$ 的位置测度为 $\eta_0,\eta_1$。

存在唯一有限正测度 $\Pi$ 于 $\Omega\times\overline H^2$ 使
$$
 \boxed{\begin{aligned}
        M_A(h,l)&=\int A(\omega)p_h(x)p_l(y)\,d\Pi(\omega,x,y),\\
       \Pi(\Omega,dx,dy)&=d\eta_0(x)d\eta_1(y),\\
       \int p_{g_0}(x)p_{g_1}(y)\,d\Pi(\omega,x,y)&=dP(\omega).
 \end{aligned}}                                                       \tag{1}
$$
其中 $p_h=G*h$。若在两条桥再加各自的占用因子 $e^{-L_0(v)-L_1(w)}$，$v,w$ 非负光滑紧支于 $H$，则右边把 $p_h,p_l$ 分别改为 $G_vh,G_w l$。这给出了全部占用的一种表示，没有声称给定报告后两个入口彼此独立。

取[首次观测](../overlap/sweep.md#真前缀和首次观测)的速率 $n v_n$，两条桥各用独立钟，记两枚首次位置为 $Z_0,Z_1$，共同成功为 $E_n$。则对任一固定非负非零光滑紧支窗 $g$ 于 $H$，
$$
    \boxed{\qquad
      \lim_{n\to\infty}\lim_R
            (\omega_R,Z_0,Z_1)_*
              \left(\frac{\mathbf1_{E_n}\,d\Pi_{g,g}}
                                     {p_g(Z_0)p_g(Z_1)}\right)=\Pi .
                       \qquad}                                      \tag{2}
$$
这里用弱收敛，实际钟的两终窗同取 $g$，(1) 则允许分别给不同的窗。

### 恢复正测度

记 $B_v h=h-\alpha v G_vh$。对固定 $n$，在 (2) 的左边按 $A(\omega)F(x)D(y)$ 积分，格距极限是
$$
          (\alpha n)^2 M_A\big(B_{n v_n}(v_n F),
                                         B_{n v_n}(v_n D)\big).
                                                                    \tag{3}
$$
确实在[双末标记 (1)](twin.md#结论)用 $\psi=v_n F/p_g$ 和 $\chi=v_n D/p_g$ 及两份无铃因子，再用[两个预解式 (3)](joint.md#结论)。固定 $n$ 的支撑紧，分母有正底，连续函数可以一致逼近。故 (3) 也确定了整个内层弱极限 $Q_n$。

在 $A=1$ 时，$M_1(h,l)=G(f_0,h)G(f_1,l)$，由[未读桥的撤除](../schur/particle.md#任意旧桥上的固定配对)。故 $Q_n$ 的位置边缘是从两起窗各自出发的参考首次观测位置测度的直积，弱收敛至 $\eta_0\otimes\eta_1$。报告空间紧，故有联合聚点。取 $F=p_h,D=p_l$，当 $n$ 足够大，(3) 是
$$
       M_A\big(h-B_{nv_n}h,l-B_{nv_n}l\big).
$$
每一个含 $B_{nv_n}$ 的余项都趋零。由两个预解式，将它们看成相应的至少一条桥无铃，用非负包络去掉报告筛选后就由无筛选时的参考律和[无铃质量界](../overlap/sweep.md#从预解式读出联合律)得到。因此任何聚点都给 (1)。再据两个预解式及 $G B_v h=G_v h$ 得加势的版本。

唯一性可以逐坐标证明。两份候选的差按 $A$ 及 $p_l(y)$ 积掉后，是关于 $x$ 且绝对值受常数倍 $\eta_0$ 支配的有号测度。它对每个 $p_h$ 积分为零，故由[单坐标能量唯一性](../overlap/sweep.md#从预解式读出联合律)为零。因而可把 $p_h(x)$ 换成任一有界连续函数，沿另一坐标再证一次即可。这也证明 (2)。

## 整份终窗张量的收缩

以 $\mathcal H$ 表正侧磁窗对反射型 $B(h,k)=G(h,\theta k)$ 的 Hilbert 空间。则
$$
 \boxed{\qquad
    \left|\sum_j M_A(h_j,l_j)\right|
         \le \|A\|_{L^2(P)}
                     \left\|\sum_j h_j\otimes l_j\right\|_{\mathcal H^{\otimes2}}
            \qquad}                                                 \tag{4}
$$
对任意有限实窗表成立。左侧用[真面上的首达腿](face.md#结论)，两条腿取不同的实色 $X,Z$，同一份扣量的首段乘联合测试 $A(\omega_R)$。反射平方中两种颜色各只能与自身镜像接合，两条完整桥均指定配对。左右两个 $A$ 相乘用算术平均上控，镜面对称故平方范数上极限至多 $P(A^2)$。正侧用 $\sum_j X(h_j) Z(l_j)$，其反射平方按 W 趋于 (4) 中张量范数的平方。交叉项在有限图恰由两条不同色的指定桥给出。由反射 Cauchy 得 (4)。这里未在真面插入普通磁窗，无须 $\rho<2$。

## 双解析密度

写 $\alpha\widehat G(\xi)=1/\psi(|\xi|^2)$，$\Phi(t)=1/\psi(t^{-2})$。在 $H^2$ 内有
$$
                 d\Pi(\omega,x,y)=r(\omega,x,y)dP(\omega)\,dx\,dy .
$$
有 $L^2(P)$ 值的联合实解析版本。对 $t=x_1>0,\ u=y_1>0,\ a=|\gamma|,\ b=|\beta|$，
$$
 \boxed{\qquad
   \|\partial_x^\gamma\partial_y^\beta r(\cdot,x,y)\|_{L^2(P)}
        \le
       \frac{C^{a+b+2}a!b!\alpha}
          {t^{a+3/2}u^{b+3/2}\sqrt{\Phi(t)\Phi(u)}} .
                   \qquad}                                         \tag{5}
$$
为证此式，记 $\zeta_A(dx,dy)=\int A(\omega)d\Pi(\omega,x,y)$，对连续 $A$ 它受 $\|A\|_\infty\eta_0\otimes\eta_1$ 支配。由 (4)，$M_A$ 是 $\mathcal H^{\otimes2}$ 中范数至多 $\|A\|_{L^2(P)}$ 的向量。

对固定 $i$ 考察所有受某一常数倍 $\eta_i$ 绝对支配的有号测度 $\nu$，要求 $h\mapsto\int p_h\,d\nu$ 属于 $\mathcal H$ 的对偶，以 $\xi_\nu$ 表对应的 Riesz 向量。单坐标能量唯一性给 $\nu\mapsto\xi_\nu$ 单射。按[半空间入口密度的逆核估计](../overlap/inside.md#取回入口)，在 $x_1=t>0$ 处取其密度的 $\gamma$ 次导数，是关于 $\xi_\nu$ 的有界线性型，范数至多
$$
       \frac{C^{a+1}a!\sqrt\alpha}{t^{a+3/2}\sqrt{\Phi(t)}} .
$$
确实该证明在开侧用谱表示上界 $\|\xi_\nu\|$，并由 $B(h,h)\le G(h,h)$ 得全空间的能量上界同为 $\|\xi_\nu\|$。支配常数只用于定性保证有界势和能量闭包，不进入导数估计。将这些线性型连续延拓到所取向量的闭线性包，垂直补上置零。在第 $i$ 坐标用 $d_i(x)$ 记零次密度对应的 Riesz 向量。各阶上界与线段 Taylor 公式在闭包上仍成立，因此 $d_i$ 实解析。

先以 $p_l(y)$ 积 $\zeta_A$。所得第一坐标测度的向量是 $M_A$ 用 $l$ 作第二坐标缩并，故在内点的密度为 $\langle M_A,d_0(x)\otimes l\rangle$。再以任一光滑内紧支测试 $F(x)$ 对第一坐标积分，所得第二坐标测度受常数倍 $\eta_1$ 支配。它的向量是 $M_A$ 用 $\int F(x)d_0(x)\,dx$ 作第一坐标缩并。因此 $\zeta_A$ 在 $H^2$ 的密度为
$$
                  \langle M_A,d_0(x)\otimes d_1(y)\rangle .
$$
式 (4) 及 Riesz 表示即给 $r$ 和 (5)。在可数内球上按[解析版本的选择](../overlap/inside.md#同时选择版本)取 Taylor 级数，得到对 $P$ 几乎每个报告联合实解析且非负的版本。

若 Yukawa 谱总质量无穷，两份 $\eta_i$ 均[不留面质量](../overlap/sweep.md#去掉面上的部分)。由 (1) 有
$$
     \int_{H^2}p_{g_0}(x)p_{g_1}(y)r(\omega,x,y)\,dx\,dy=1
                              \qquad(P\text{ 几乎处处}).
$$
于是联合实解析函数不恒为零。对其零集用 Lebesgue 零测性，得
$$
               \boxed{\qquad \Pi\sim P\otimes dx\otimes dy
                                             \quad\text{在 }\Omega\times H^2 .
                      \qquad}                                       \tag{6}
$$
只要固定一份有正质量的联合前缀事件，极限中就无法在此事件上排除正体积的联合入口集。此处不包括体积随格距缩小到零的集合。
