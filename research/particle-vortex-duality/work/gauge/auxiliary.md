# 给低频角变量增加高斯观测

**研究推导，待复核。** 目标是比较[局部角响应](../convex/twist.md#线性相位和结论)与[真实磁通的有质量窗口](screening.md)。本页只证明一个有限维条件积分估计。[一次角导数](score.md)用它控制剩余作用的涨落。[回到原律](defect.md)会说明怎样撤去这里的辅助量。低频观测按概率核增加，无须更改中心或规范动能。

## 符号

用[大正质量的局部作用](../convex/action.md#尺度与结论)及其选参次序，固定充分大的 $B$ 后取充分大的 $h$，
$$
      a=d5^{-h},\quad g=e\sqrt a,\quad \ell=-\log g,\quad
            t=2Be^2/a,\quad m=\sqrt{2B}\,g=a\sqrt t .
$$
除 $o_B$ 外常数不依赖 $B$。当 $B$ 在任一固定的充分大紧段上时，所有门槛和 $o_B$ 在该段共用。取三个固定物理立方，格步边长为 $O(a^{-1})$，依次为 $I\Subset D\Subset\Omega$，相邻两层有固定物理宽度的余地。将格站分为边长在 $[\ell^4,5\ell^4+5]$ 的整块 $Q$，各盒取整块并。键按起点分块，每站三分量。实角为 $A=gX$，$X$ 也按键读，复标量为 $Z$。实标量分量和键变量的范数均按计数测度。使用 $\Omega$ 中的一张实小表，外侧延零。全环面计算
$$
  V(Z,X)=g^{-2}\sum_q\mathcal E_q(gZ,gX)+\sum_q W_q(gZ,gX)
          =\tfrac12(X,H_sX)+V_1(Z,X).
$$
$H_s$ 为[纯 Maxwell 核](../gauge/probe.md#读数与结论)，$s=5^{N-h}$。$D_0,D_1$ 分别为站到键、键到面的格外差分，不除格距，$\nabla$ 为各分量普通最近邻差分。

在 $D$ 内积分 $|Z_x|\le\ell^3$ 的圆盘积，$D$ 外标量首先取零。$X$ 固定时要求 $|X_b|\le\ell^3$，暂不作块平均限制。写
$$
 z_Q=|Q|^{-1}\sum_Q |Z_x|^2,\quad x_Q=|Q|^{-1}\sum_Q |X_x|^2,\qquad
 P=g^2\sum_Q |Q|\,[F(z_Q)+G(x_Q)z_Q+F_1(x_Q)] .
$$
$F$ 取[标量块惩罚](../convex/action.md#块平均与软惩罚)。$G$ 光滑、凸、不减，在固定大数 $S$ 以下为零，$0\le G'\le C$，$G''$ 有界，$G(y)\ge L(y-S-1)_+$，$F_1'=G$，$F_1(0)=0$。先取阈值，再选足够大的斜率 $L$，最后取 $B$ 大。对 $F$ 用同样的顺序。三个函数均非负。取 $\pi_X$ 为密度正比于 $\exp(-V-P)$ 的标量律。以下记
$$
       \mathscr S=V+P,\qquad
       M=\partial_Z^2\mathscr S,\qquad H=M|_{Z=0},\qquad
       \Psi(X)=-\log\int e^{-\mathscr S}\,dZ_D .
$$
在 $\partial_Z$ 中只变内站，$\partial_X$ 在本页允许改动所有指定的盒内键。实际角导数写作 $\partial_A=g^{-1}\partial_X$。对站或键表 $v$ 使用同一类空间范数
$$
          \|v\|_X^2=\|\nabla v\|^2+m^2\|v\|^2
                             +g^2\sum_Q x_Q\|v\|_Q^2,               \tag{1}
$$
表在允许支撑外延零。其对偶记为 $\|\cdot\|_{X,*}$。

## 标量条件律

有
$$
    c\|z\|_X^2\le (z,Hz)\le C\|z\|_X^2,\qquad
                         (z,Mz)\ge c\|z\|_X^2 .                     \tag{2}
$$
事实上[粗 Hessian 的小角界 (10)–(11)](../convex/action.md#小角与非零标量)在角平方块平均没有上界时直接留下损失
$C g^2\sum_Q(x_Q+z_Q)\|z\|_Q^2$。用 $F'$ 和 $G$ 吸收，固定阈值以下部分交给 $B g^2$。零标量处的上界用同一展开的绝对值和[自由梯度比较](green.md#粗协方差和插值)，角线性项先用差分再用平方和。具体对任意偏移 $i$ 有
$$
           g^2\sum_y|X_{y+i}|^2 |v_y|^2
                    \le C(1+|i|)^2\|v\|_X^2 .                     \tag{3}
$$
将 $v_y$ 移到 $v_{y+i}$ 的差由 $g^2\ell^6 |i|^2\|\nabla v\|^2$ 控制，再用块 Poincaré，余项为 $O(g^2\ell^{14})\|\nabla v\|^2$。(2) 的下界也适用于外部 $|Z|\le\ell^3$ 固定的情形，因变分为零延拓。

$M$ 的非对角二阶距离矩乘 $e^{c m d}$ 后行和一致有界。经典与相互作用用[局部导数界 (8)](../convex/action.md#局部导数与纯角项)，块内非对角项来自 $F''$，其行和最多 $C g^2\ell^6$。若 $W$ 表乘 $e^\omega$，$\|\nabla\omega\|_\infty\le c_0 m$，$c_0$ 足够小，则
$$
   |\operatorname{Cov}_{\pi_X}(F_0,F_2)|
     \le C(\mathbb E_{\pi_X}\|W\partial_Z F_0\|_{X,*}^2)^{1/2}
           (\mathbb E_{\pi_X}\|W^{-1}\partial_Z F_2\|_{X,*}^2)^{1/2}. \tag{4}
$$
按[带权协方差 (8)](../current/shield.md#带指数权的协方差)用对称共轭损失 $O(c_0^2 m^2)$ 即得。

在外部标量为零时，整体反号对称，$\mathbb E_{\pi_X}Z=0$。给任一实线性源作指数倾斜，(2) 不变。积分两次得到 $\pi_X$ 的次高斯参数矩阵可取 $C(-\Delta_D+m^2)^{-1}$，$\Delta_D$ 为 Dirichlet 格 Laplace。故所有单站固定阶矩一致有界。再由[高斯线性化](../current/heavy.md#实势的平方平均)对每个块，限制到边长 $l$ 处的协方差上界的迹至多 $C l^3$、范数至多 $C l^2$。可由 Dirichlet 逆逐行受无限格 $C/(1+d)$ 控制求得。于是
$$
 \pi_X\big(\max_{x\in D}|Z_x|>\ell^3/2
                         \ \text{或}\ \max_{Q\subset D}z_Q>S_0\big)
                           \le C e^{-c\ell^4}                       \tag{5}
$$
对某个固定 $S_0$ 成立，均匀于整个 $X$ 立方。总物理盒仅有 $O(g^{-6})$ 站。这里 $S_0$ 可大于 $F$ 的起始阈值，下文只需要一个固定界。

## 角方向的大小

写 $J(v)=\partial_A V_1[v]$，$\mathcal G_v=\partial_Z J(v)$，$\mathcal P_v=\partial_Z\partial_X P[v]$。外部标量为零。对 (4) 的 $W$ 及其逆有
$$
 \begin{aligned}
    (\mathbb E_{\pi_X}\|W^{-1}\mathcal G_{Wv}\|_{X,*}^2)^{1/2}
                        &\le C(\|v\|+m^{-1}\|\nabla v\|),\\
    (\mathbb E_{\pi_X}\|W^{-1}\mathcal P_{Wv}\|_{X,*}^2)^{1/2}
                        &\le Cg\|v\|,\\
    (\mathbb E_{\pi_X}\|W^{-1}\mathcal P_{Wv}\|^2)^{1/2}
                        &\le Cg\|v\|_X .                            \tag{6}
 \end{aligned}
$$
第一式给出直接证明。在固定 $A$ 下取 $Z$ 的一次部分，再把经典项的 $A$ 置零。按[小角展开](../convex/action.md#小角与非零标量)，平坦系数 $c_{bxy}$ 为反对称实数乘复结构矩阵，对 $d(b,x)+d(b,y)$ 指数衰减。对每个 $i,y$ 有 $\sum_x\sum_{b\parallel e_i}c_{bxy}=0$，因为按取向求和后是平移不变反对称核。把配对向量 $u_x$ 延零。在每个 $y,i$ 组内将
$$
        v_b e^{\omega(b^-)-\omega_x} u_x
                   \quad\text{减去}\quad v_{y,i} u_y .
$$
分别支付 $u_x-u_y$、指数差、$v_b-v_{y,i}$。对固定偏移，前两项由 $\|u\|_X$ 乘一个以
$\sum_y |v_{y+i'}|^2|Z_y|^2$
为平方的因子控制，系数只多固定次偏移幂和 $e^{c_0m d(b,x)}$。末项将差写成逐键和，同样的平方因子改用 $m^{-1}\nabla v$，由 $m\|u\|\le\|u\|_X$。条件二阶矩有界。局部指数求和给第一式的对应部分。

非平坦余项有一枚 $g|X|$ 或 $C_Bg^2\ell^6$，仍有一枚 $|Z|$，由[逐站导数 (7)](../convex/action.md#局部导数与纯角项)及标量反号。前者按 (3) 支付，后者用 $C_Bg^2\ell^6\le m$，足够大 $h$ 时常数不依赖 $B$。这与[带路径的证明 (11)](../convex/response.md#协变范数与指数权)使用同一个消去式，这里全表在一份实规范中。对于另两式，逐块直接有
$$
          (\mathcal P_v)_x=4g^2 G'(x_Q)Z_x
                                |Q|^{-1}\sum_{y\in Q} X_y\cdot v_y .
$$
同一块中 $W$ 的比值至多二。故未取对偶时逐块二阶矩至多 $C g^4 x_Q\|v\|_Q^2$，取对偶可再除以 $m^2+g^2x_Q$。即得 (6)。

## 有低频观测的角积分

令 $L=-\Delta_I+m^2$ 为对 $I$ 上三分量键表的 Dirichlet 核，置
$$
              R=m^4 L^{-1}.
$$
在 $I$ 内积分逐键实区间 $|X_b|\le\ell^3$，外部 $X$ 固定。给定实源 $b$，设角律 $\nu_b$ 的作用为
$$
   \Theta_b(X)=\Psi(X)+\tfrac12\|D_0^*X\|^2+
                       \tfrac12(X_I,R X_I)-(b,X_I).
$$
外部项中与 $I$ 无关的常数无影响。则
$$
 \begin{aligned}
      (Wv,\Theta_b'' W^{-1}v)&\ge c\|v\|_X^2,\\
 |\operatorname{Cov}_{\nu_b}(F_0,F_2)|
   &\le C(\mathbb E_{\nu_b}\|W\partial_X F_0\|_{X,*}^2)^{1/2}
                 (\mathbb E_{\nu_b}\|W^{-1}\partial_X F_2\|_{X,*}^2)^{1/2}.
 \end{aligned}                                                       \tag{7}
$$
$v$ 支在 $I$，$W$ 与 (4) 相同，必要时再取小 $c_0$。第二式的对偶范数可逐个 $X$ 计算。

**证明。** 首先[纯角核上下界](../current/heavy.md#纯角能量的长波归一)及格 Hodge 恒等式给
$$
       H_s+D_0D_0^*+R \succeq -\Delta_I+R\succeq c L .
$$
末步只需看 $u+m^4/(u+m^2)\ge c(u+m^2)$。前两矩阵的行核指数衰减，带权对称部分损失至多 $C c_0^2 m^2 I$。$L^{-1}$ 也有
$\sum_y d(x,y)^2 e^{c_1m d(x,y)} |(L^{-1})_{xy}|\le C m^{-4}$。
确实 Dirichlet 游走按正项受全格游走支配，对邻接步乘坐标方向的 $e^{\pm c_2 m}$ 后，几何和仍为 $O(m^{-2})$，因分母从 $6+m^2$ 减去 $4+2\cosh(c_2m)$。取稍小指数支付距离平方。故 $R$ 的共轭损失相同。

再看 $\partial_X^2\Psi$ 扣除 $H_s$。直接二次项的条件平均中，$\partial_X^2 V_1$ 按[局部角二阶导数 (8)](../convex/action.md#局部导数与纯角项)及标量二阶矩，带权绝对值至多 $C g^2\|v\|^2$。$\partial_X^2 P$ 非负，且包含 $2g^2 G(x_Q)I$，后者加 $Cg^2 I$ 后控制 $c g^2 x_Q I$。块内非对角元的行和至多 $C g^2\ell^C$，共轭只损失 $C g^2\ell^C c_0^2m^2$。负的协方差项用 (4)、(6)，绝对值至多
$$
             Cg^2(\|v\|^2+m^{-2}\|\nabla v\|^2).
$$
因为 $g^2/m^2=1/(2B)$，取 $B$ 大即可吸收。这证明 (7) 第一式。第二式在逐键区间积上按与 (4) 相同的带权二次分部积分，取梯度方程解与权平方配对，(1) 即使依赖当前 $X$ 也只作逐点 Cauchy–Schwarz，无需再对该范数求导。

还记录一条粗界。在 $\Omega$ 中任意两份角方向 $u,v$ 上，$u$ 支在 $I$，$v$ 可支在外部，
$$
  \big|\partial_X^2(\Psi+\tfrac12\|D_0^*X\|^2)[W u,W^{-1}v]\big|
                             \le C_B g^{-C}\|u\|\,\|v\| .           \tag{8}
$$
逐项仍按上一段，用 (6)及 $\|\nabla u\|\le C\|u\|$，无需吸收。所有估计均对 $b$ 一致，角边界只余逐键区间。这里不对带整块二阶约束的凸集调用带权 Neumann 公式。
