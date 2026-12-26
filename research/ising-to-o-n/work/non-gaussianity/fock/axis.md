# 单点总时间的对数凹权与固定场中的所有同端桥

**研究推导，待复核。** 固定一处终端 $y$，可以让已走过的所有桥共享一份依赖 $T_y$ 的对数凹权，仍有[同端桥的一侧比较](arm.md#结论)。以下将[固定场的一点证明](../schur/soft.md)中的真实投影和[三份相邻权](arm.md#相邻三份权的恒等式)合用。只需留两根空轴，实场方向无半空间限制。

## 结论

有限图，$N\ge2$，单位球面，任意铁磁边 $J_{ij}\ge0$，各点另有实场 $h_i$，都属于固定空间 $E$，$d=N-\dim E\ge2$。在 $E^\perp$ 取正交单位向量 $V,U$，$\zeta=V+\mathrm iU$。记
$$
       z_i=\zeta\cdot s_i,\qquad \nu=d/2 .
$$
沿[空轴路径](../../continuity/predict-ward.md#一任意共同的观测集)取指定配对的普通桥，质量用 $\langle z_i\bar z_j\rangle$，多条共享实际时间表。真空配分及余图配分均保留真实外场，按实际半径计算。

取 $\varphi:[0,1]\to[0,\infty)$ 有界对数凹，先假设在 $(0,1)$ 内严格正，且在零处右连续，$\varphi(0)=1$。记 $K_\varphi$ 为单桥按 $y$ 的总时间乘 $\varphi(T_y)$ 后的核。对 $k$ 条分别从 $w_j$ 至 $y$ 的指定桥，都读完后才乘**一次** $\varphi(T_y)$，$T_y$ 合计所有桥，记其质量为 $C_k(\mathbf w)$，$C_0=1$。则任意 $k\ge0$、$w_j\ge0$ 和实列 $f$ 有
$$
 \boxed{\quad
     C_k(\mathbf w)\, C_{k+2}(\mathbf w,f,f)
                                  \le C_{k+1}(\mathbf w,f)^2 .
       \quad}                                                       \tag{1}
$$
也允许极限权 $\mathbf1_{\{s\le l\}}$，$0<l<1$，或另乘任意 $\prod_j (1-p_j s)$，$0\le p_j\le1$。
因此[从零点传至非负源](arm.md#从零点传至非负源)的证明逐字可用。对 $K(t)=K_{\varphi(s)e^{-ts}}$，(1) 取 $k=0$ 还给
$$
       -K'(t)\preceq K(t)e_y e_y^\top K(t)\qquad(t\ge0).           \tag{2}
$$
确实 $T_y$ 给出的一个切口把整条桥分成两条同端桥，不改全部时间及其权。特别 $\varphi\equiv1$ 时，从正定的 $K(0)$ 开始按[逆阵积分](arm.md#结论)，任意 $0\le a\le b$ 有
$$
             K(b)\succeq (K(a)^{-1}+(b-a)e_y e_y^\top)^{-1}.
$$
这里的场可以是已固定若干格点方向后留下的任意实场。每次对固定的场比较，不将逆阵与条件平均交换。

## 固定投影时的全部非负导数

先固定 $s_y$，记 $t$ 为其在 $E$ 的投影，$a=1-|t|^2>0$。在未归一配分中插入一张向量源表 $\xi_i$，形式上满足
$$
 \xi_i\cdot h_j=\xi_i\cdot\xi_j=0,\qquad \xi_i\cdot s_y=b_i .
$$
这些内积与 $h_i\cdot h_j,h_i\cdot s_y=h_i\cdot t,|s_y|^2=1$ 唯一确定积分，记作 $P(t,b)$。$y$ 本身的场给因子 $e^{h_y\cdot t+b_y}$。可按[带源的球面偶矩](../continuation/ising/pair.md#同时保留角度和一个带号源)先在配对展开中计算，内积在有界集中时绝对一致收敛。点 $y$ 没有被积分。

取任一基点 $t_0$，$|t_0|<1$。在双线性复化下用
$$
    s_y'=t_0+\bar\zeta+\tfrac14(1-|t_0|^2)\zeta,\qquad
    h_i'=h_i+\tfrac12(h_i\cdot(t-t_0))\zeta,\qquad
    \xi_i'=\tfrac12 b_i\zeta.
$$
确实 $\zeta\cdot\bar\zeta=2$、$\zeta\cdot\zeta=0$，所以 $s_y'\cdot s_y'=1$，其余所有内积也正确。在 $y$ 外的图上，除固定实场 $h_i+J_{iy}t_0$ 外，只多出沿 $\zeta,\bar\zeta$ 的两份荷源
$$
    p_i=\tfrac12 h_i\cdot(t-t_0)+\tfrac12 b_i
                    +\tfrac14(1-|t_0|^2)J_{iy},\qquad q_i=J_{iy}.
$$
这在 $t=t_0,b=0$ 使两份荷源都非负。用掉第三根空轴的地方正是补足 $s_y'$ 的平方，改由一份非负的 $\zeta$ 分量即可。

令 $P_k=\partial_{w_1}\cdots\partial_{w_k}P$，导数只动 $b$。暂取各 $w_j$ 严格正。由[单侧荷源对数凹性](../../phase-diagram/charge.md)及其[稳定多项式逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)，$P_k(t,0)>0$，且在 $b=0$ 对 $(t,b)$ 的联合对数 Hessian 半负定。这里 $e^{b_y}$ 可同时用 $(1+b_y/n)^n$ 逼近，在同一组荷源中保留其全部非负方向导数，$e^{h_y\cdot t}$ 不影响对数 Hessian。严格正性可单取全部起端在 $y$ 的项。基点处可能有 $p_i=0$，可从严格正点传递 Hessian。$N=2$ 时 $E$ 零维，用同一稳定逼近即可。于是取
$$
   H=-\nabla_t^2\log P_k,\qquad
   m=\partial_f\log P_k,\qquad D=-\partial_f^2\log P_k
$$
均在 $b=0$ 计算，有
$$
        |v\cdot\nabla_t m|^2\le D\,v^\top H v
                 \qquad(v\in E),\qquad H\succeq0,\quad D\ge0 .       \tag{3}
$$

## 一处的总时间

置
$$
      A_0(a)=a^{\nu-1}\varphi(0),\qquad
      A_j(a)=\frac1{(j-1)!}\int_0^a s^{j-1}(a-s)^{\nu-1}\varphi(s)\,ds
                                                 \qquad(j\ge1).
$$
记无标记的真实配分为 $Z$，$c$ 满足 $c\int_{|t|<1} a^{\nu-1}dt=1$。零维积分取唯一一点。则
$$
        C_j(\mathbf w)=\frac cZ\int_{|t|<1}A_j(a)P_j(t,0)\,dt .
                                                                    \tag{4}
$$

以下核对 $j\ge1$。先取 $\varphi(s)=e^{-\lambda s}$。如[固定场的径向变换](../schur/soft.md#保留-y-的时间)，各点用任意正平方半径 $q_i$，在 $R=\{\text{顶点}\}\setminus\{y\}$ 上变换，置
$$
 D_R=\operatorname{diag}(\sigma_i)_{i\in R}-J_{RR}/2,\qquad
 l=(J_{iy}/2)_{i\in R},\qquad
 b_* = h_y+l^\top D_R^{-1} h_R,\qquad \rho=l^\top D_R^{-1}l .
$$
各率充分大。写 $G(w)=w_y+w_R^\top D_R^{-1}l$。对任意 $q_y>0$，未标记配分乘 $\prod_{i\in R}q_i^{N/2-1}$ 后的变换是
$$
     C_* e^{\rho q_y}
                \int e^{\sqrt{q_y}\,b_*\cdot s}\,d\sigma(s),
$$
$C_*$ 与 $q_y$ 无关。对全部半径作变换时再乘 $q_y^{N/2-1}$。按裸步列的 Schur 补，每条到 $y$ 的开路额外给因子 $G(w)/(\sigma_y-\rho+\lambda)$，故 $j$ 条的总乘子在 $y$ 处反演即卷积
$$
             \frac{s^{j-1}}{(j-1)!}e^{(\rho-\lambda)s}\,ds
                             \ \cdot\prod_m G(w_m) .
$$
在 $q_y=1$ 时，用 $t$ 表卷积后剩余的 $\sqrt{1-s}\,s_y$ 在 $E$ 的投影。幂 $(1-s)^{N/2-1}$ 和其投影密度合为 $c(a-s)^{\nu-1}\mathbf1_{\{s<a\}}dt$。另一方面在 $q_y=1$，$P_j(t,0)$ 在 $R$ 的相同变换是 $C_*e^{\rho+b_*\cdot t}\prod_m G(w_m)$，因向量源互相内积为零。故两边变换一致，按唯一性与正半径上的连续性即得 (4)。这对全部 $\lambda\ge0$ 识别了有限时间测度，所以任意有界可测 $\varphi$ 也可代入 (4)。

## 三份权的方差比较

先设 $\varphi$ 在闭区间光滑严格正。以下撇号只动 $a$，令
$$
 h_j(a)=\mathbb E_j[-(\log\varphi)'(s)],\qquad
 \lambda=A_{k+1}/A_{k+2},\quad L=\log A_{k+2},
$$
第一式的期望按 $A_j$ 的积分权归一。对 $j\ge1$ 有 $A_j'=A_{j-1}-h_j A_j$，只需把卷积导数放到 $s^{j-1}\varphi(s)$ 一侧，$j=1$ 时保留端点项。由于 $-(\log\varphi)'$ 不减，$h_j$ 随 $j$ 不减，也随 $a$ 不减。后者用增大 $a$ 后的密度比随 $s$ 不减及右端增加区间，使用 $\nu\ge1$。同理 $\lambda=(k+1)/\mathbb E_{k+1}s$ 不增。于是
$$
   L'=\lambda-h_{k+2}>0,\qquad
   -L''\ge -\lambda'\ge0,\qquad
   \lambda^2+\lambda'
        =A_k/A_{k+2}+\lambda(h_{k+2}-h_{k+1})\ge A_k/A_{k+2}.
$$
第一项的严格正性也可直接对 $A_{k+2}$ 的积分用 $a$ 求导。
因此取 $B=-\nabla_t^2 L=2 L'I-4 L''tt^\top$，有
$$
      \lambda^2-\nabla_t\lambda^\top B^{-1}\nabla_t\lambda
                    \ge \lambda^2+\lambda'\ge A_k/A_{k+2}.          \tag{5}
$$

在半径 $1-\epsilon$ 的闭球上写 $e^{-W}dt=d\omega=A_{k+2}P_k(t,0)\,dt$。用[两份权证明](../schur/soft.md#带两份权的方差比较)中的分部积分，取 $b_0=\int m d\omega/\int\lambda d\omega$，解零法向导数的 Neumann 问题
$$
               \Delta g-\nabla W\cdot\nabla g=m-b_0\lambda .
$$
密度光滑严格正，右端均值为零。写 $v=\nabla g$，对算子输出平方展开后分部积分，二阶导数平方及凸边界项非负，得到
$$
 \begin{aligned}
   \int m^2d\omega
     &\ge\int \left[v^\top(H+B)v-2b_0\nabla\lambda\cdot v+b_0^2\lambda^2\right]d\omega\\
     &\ge\int(v^\top H v+b_0^2 A_k/A_{k+2})\,d\omega .
 \end{aligned}
$$
最后用 (5) 配方。另一方面 $\int m^2d\omega=\int(-\nabla m\cdot v+b_0\lambda m)d\omega$，配合 (3) 与 Cauchy 给出
$$
    \int (m^2-D)\,d\omega\le
               \frac{(\int\lambda m\,d\omega)^2}
                    {\int(A_k/A_{k+2})\,d\omega}.
$$
零维时直接用 $D\ge0$ 及 (5)。将 $m^2-D$ 写回 $P_k$ 的二阶导数除以 $P_k$，在有限图上放开截断，按 (4) 即得 (1)。
一般正的对数凹权先将 $\log\varphi$ 的自变量仿射压入开区间，平滑后减掉零点值再取指数。这些权有一致上界，逐点收敛于 $0\le s<1$。截断权还可乘 $\exp[-n(s-l)_+]$ 后送 $n\to\infty$。由有限测度的支配收敛及起窗的多线性，即得所列结论。

这里没有把其它点的额外时间并入 $\varphi$。同时改变多个点后沿不匹配的一点再作 (2)，在[有限图上](leaf.md#逐点迭代不能推广)有失败的例子。
