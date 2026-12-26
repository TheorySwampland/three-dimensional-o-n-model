# 等时应力二次矩与中面对称型

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$ 取 W、H、U、(P)，用[带迹应力的接触约定](../separated/sensor-ward.md)、[反射空间的对称型](../membrane/reflection.md)与[单磁差](../membrane/crossing.md)。取 $e=e_3$，坐标为 $(x,z)\in\mathbb R^2\times\mathbb R$。把法向二次速度的等时通量与中面条件变分放入同一公式。

## 配对与结论

$F,G$ 为正侧的实磁词，支撑紧且离开中面，取光滑体窗，各高度区间互离，允许空词和线性组合。也可固定互异的正高度，取每层一枚光滑切向磁迹，再对高度作平滑平均。取反射 $\vartheta$，记 $X=\mathcal J_{\{z=0\}}$、$f=E[F\mid X]$、$g=E[G\mid X]$、$P_s=e^{-sH}$。$\mathsf D$ 为[归一伸缩的生成元](../membrane/reflection.md#词及约定)。$A=\Phi^a_{z=0}(u)$ 是一枚光滑紧支切向磁迹，$A f$ 表零面乘法。记
$$
 \theta=\operatorname{tr} T,\qquad
 c_0=3\lambda+\Delta,\qquad
 \lambda=\tfrac{4\pi}3(\alpha+\beta)
$$
如[单磁腿融合 (1)–(3)](../separated/sensor-ward.md#伸缩与单磁腿)。在磁词 $Y$ 上，$\theta_Y^{\rm W}$ 表带接触的迹。对于互离磁点 $y_j$，
$$
       \theta_Y^{\rm W}(y)
         =\langle\theta(y)Y\rangle+
                  c_0\sum_j\delta_{y_j}(y)\,E Y.                   \tag{1}
$$
第一项局部可积，乘窗积分后沿用这一式。定义
$$
 \begin{aligned}
     C(f,g)&=-\int_{\mathbb R^2}|x|^2
                   \langle T_{33}(x,0)F\vartheta G\rangle\,d^2x,\\
     J_0(f,g)&=\int_{\mathbb R^2}\sum_{i=1}^2 x_i
                   \langle T_{i3}(x,0)F\vartheta G\rangle\,d^2x,\\
     W_+(Y)&=2\int_{z>0} z\,\theta_Y^{\rm W}(x,z)\,d^2x\,dz,\qquad
     V=C-Q .
 \end{aligned}
$$
$Q$ 是中面的对称型。$C$ 对称，$J_0$ 反对称。它们只依赖两个反射向量。

将 $C(Af,g)$ 和 $J_0(Af,g)$ 理解为磁迹 $A$ 刚在应力平面上方时的单侧极限，例如 $C(P_s(Af),g)$ 在 $s\downarrow0$ 的极限。另一个次序用反射。则
$$
 \boxed{\quad
 \begin{aligned}
       V(f,g)&=R(F;g)-W_+(F\vartheta G),\\
       V(Af,g)&=V(f,Ag),\\
       2\langle\mathsf D f,g\rangle+C(H f,g)-C(f,H g)
          &=2\langle\mathsf D f,g\rangle-2J_0(f,g)
            =2\int_{z>0}\theta_{F\vartheta G}^{\rm W}.
 \end{aligned}
 \quad}                                                             \tag{2}
$$
末行用光滑体窗。$R$ 是[正侧各段的得分和](../membrane/reflection.md#词及约定)。以 $\sum_{f,g}$ 表对 $(f,g),(g,f)$ 两个次序求和，则
$$
 \boxed{\quad
    \ell(fg,A)=2c_0\,E[Afg]+
            \lim_{s\downarrow0}\frac1s\sum_{f,g}
                     \{V(P_s(Af),g)-V(Af,P_sg)\}.
       \quad}                                                       \tag{3}
$$
$\ell$ 是[单差跨越 (2)](../membrane/crossing.md#结论)的一次系数。式 (3) 只用两项相加后的极限。即使 $V$ 和全部等时磁迹交换，也未由此断言完整中面芽由磁迹生成。

## 三个半空间通量

在中面附近把 $F,\vartheta G$ 固定，允许再在中面放一枚磁腿 $A$。记全词为 $Y$，$C(t),J_0(t)$ 表将定义中的应力沿法向移到高度 $t$，$N(t)=\int\langle T_{33}(x,t)Y\rangle\,d^2x$。取 $t$ 不经过磁腿。记 $\partial_+(t),\mathsf D_+(t),K_+(t)$ 分别为只在 $z>t$ 的腿上应用法向平移、归一伸缩和法向特殊共形的几何变分。最后一种速度为 $(2zx,z^2-|x|^2)$，磁权为 $2\Delta z$。

用[一般速度 Ward (3)](../separated/sensor-ward.md#一般速度与接触)，将上述三个速度各乘逼近 $\mathbf1_{\{z>t\}}$ 的截断，得
$$
 \begin{aligned}
           N(t)&=E[\partial_+(t)Y],\\
    J_0(t)+tN(t)&=E[\mathsf D_+(t)Y]-\int_{z>t}\theta_Y^{\rm W},\\
    C(t)+2tJ_0(t)+t^2N(t)&=E[K_+(t)Y]-2\int_{z>t}z\,\theta_Y^{\rm W}.
 \end{aligned}                                                       \tag{4}
$$
此处先把运动截到大球，再撤外截断。按[应力在无穷远的估计 (4)](../separated/moment.md#无穷远的估计)，$q=2\Delta>1$ 使二次速度在外环只付 $O(R^{1-q}(1+\log R)^J)$，且三份面积积分绝对收敛。该界在紧支磁词的一致高矩及支撑控制下统一。互离的面磁迹可由各自法向磨平得到。确实在磁腿附近对该腿使用[融合 (1)](../separated/sensor-ward.md#伸缩与单磁腿)，领先张量的迹为零，余量是 $O(s^{-3+\zeta})$，$\zeta>0$，故可先删极小球再放开。其它腿留有正距且高矩统一。截断的导数只在无磁点处使用应力面值。共形速度在各腿附近仅与迹收缩，无须逐一处理应力其它分量的接触。

有正距时，$C,J_0$ 下降到反射商。对固定应力点，若上侧代表为零向量，将反射面移向它一小段，原向量是新向量经一段正时间传播的像。由 $P_s$ 单射，新向量亦为零。此时应力点与下端词全在另一侧，可用[应力的磁近似](../stress/trace.md#取常数项的近似)及反射正性取极限。故配对为零。另一槽同理。平面上积分后仍然成立。触面极限中 $P_s(A f)$ 在正侧有余量，逐个 $s$ 只依赖所给向量。

由 (4)，在 $t\to0\pm$ 时 $N,J_0,C$ 均有单侧有限极限。也允许同时将非触面各词在其所在一侧作任意趋零的法向小移动，极限不变。这里使用分离核的光滑性和同一可积上盖。特别当 $A$ 刚在上侧时，由整体平移可用 $t\to0-$。$Y=F\vartheta G$ 时，(4) 末行在 $t=0$ 给 $C(f,g)=\langle JF,g\rangle-W_+(Y)$，其中 $JF$ 表正侧几何导数。由 $Q$ 定义即有 (2) 第一行。

当 $Y=A F\vartheta G$ 时，带 $z$ 权的迹在零面没有跳跃。故 $C(Af,g)-C(f,Ag)$ 恰为 $A$ 一腿的几何变分。在 $z=0$ 只留法向速度 $-|x|^2$，这与[中面乘子公式 (2)](../membrane/reflection.md#等时磁乘子)中 $Q$ 的交换差相同。即得 (2) 第二行。另一方面
$$
   J_0(Af,g)-J_0(f,Ag)
      = E[(\mathsf D A)fg]-c_0 E[Afg],
       \qquad \mathsf D A=\Phi^a_{z=0}((\Delta-2)u-x\cdot\nabla u).
                                                                    \tag{5}
$$
确实 (4) 第二行中的迹在该磁腿只有 (1) 的接触跳跃。

## 挪动两端

在无磁腿的一段高度区间中，守恒及切向分部积分给
$$
                   C'(t)=-2J_0(t).
$$
可先在 $t$ 上作光滑测试，空间截断由同一远端估计放开。对应地，$C(P_s f,P_{-s}g)$ 在 $s=0$ 的导数为 $2J_0(f,g)$。这里只须在体窗上用 $P_{-s}$，相当于把代表向零面平移 $s$。取 (4) 第二行即得 (2) 末行。

另对 $s>0$，取 $A$ 在零，$F$ 在原位，$\vartheta G$ 向下移 $s$。把应力从 $-s$ 沿空段移到 $0-$，得
$$
        C(Af,P_sg)-C(P_s(Af),g)=-2s J_0(Af,g)+o(s).                \tag{6}
$$
起点用共同平移，终点用单侧极限。(4) 已给这整段的有界性及缩段后的共同极限。

由[传播交换式 (3)](../membrane/reflection.md#正时间传播)和 $B_s$ 反对称，
$$
 \begin{aligned}
 B_s(f,Ag)-B_s(Af,g)=\sum_{f,g}\big\{
       Q(Af,P_sg)-Q(P_s(Af),g)
       -2s\langle P_s\mathsf Dg,Af\rangle+s^2\langle H P_s g,Af\rangle
                                                     \big\}.
 \end{aligned}
$$
将 $Q=C-V$ 代入，除以 $s$。两份 $C$ 按 (6) 合为 $-2(J_0(Af,g)-J_0(f,Ag))$。两份伸缩合为 $2E[(\mathsf D A)fg]$，用三组腿的同时伸缩不变即可。由 (5) 合计为 $2c_0 E[Afg]$。左边的极限是 $\ell(fg,A)$，余下正是 (3) 的时间差。

## 乘法表示所会给出的式子

若能对 (3) 中每个固定 $s>0$ 的各项，用同一批中面变量 $v_j$ 实现
$$
                   V(a,b)=\lim_j E[v_j a b],
$$
记 $v_{j,s},A_s,g_s$ 为在高度 $s$ 的平移，则 (3) 等价于
$$
          \ell(fg,A)=2c_0 E[Afg]-
          \lim_{s\downarrow0}\lim_j s^{-1}
                 E[(v_{j,s}-v_j)(A_s-A) f g_s].                    \tag{7}
$$
按中面条件半群逐项展开，利用两个时间面的反射对称性即可。式 (2) 第一行在真空给出 $V(1,g)=-W_+(\vartheta G)$，提示采用正半空间中带一次高度权的迹先投到中面。以上推导没有证明这种乘法表示，也没有把 (7) 中的两个极限交换。
