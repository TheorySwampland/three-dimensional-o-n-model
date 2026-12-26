# 一条键与整星的删去代价同阶

**研究推导，待复核。** 三维最近邻 XY，$0<\beta\le\beta_c$。$\pi$ 为唯一平移不变的零场态，$\eta$ 为任意零场 Gibbs 态。用 $C_{ij}=\cos(\theta_i-\theta_j)$，$E_h=\exp(\mathrm i\sum_x h_x\theta_x)$，$h$ 为有限支撑整数电荷。写
$$
  \Phi(h)=\pi(E_h),\qquad \Psi(h)=\eta(E_h),\qquad
  D_b(h)=\Phi(h)-\Re(e^{-\mathrm i b}\Psi(h)).
$$
对有限边集 $B$，置
$$
    V(B)=\log\frac{\eta\exp(-\beta\sum_{f\in B}C_f)}
                         {\pi\exp(-\beta\sum_{f\in B}C_f)} .
$$
沿用[任意外角逐荷比较](../../../ising-to-o-n/work/continuity/order.md#正边界的极端性与四单位电荷)和[零磁化处的参考态](../../../ising-to-o-n/work/continuity/state.md)。在这个温区，自由和全零角边界给出同一极限 $\pi$。对任意 $\eta$ 有 $D_b(h)\ge0$，$V$ 非负且按集合包含关系不减。只对参考态使用平移不变。

## 结论

以 $S_i$ 表示接触 $i$ 的六条边。任取 $e=ij$ 为其中一条，$h=\delta_i-\delta_y$，$y\ne i$ 可以任意远。有常数 $C$ 只依赖 $\beta$，使
$$
  \boxed{\quad
      V(\{e\})\le V(S_i)\le C V(\{e\}),\qquad
      V(S_i)\le C\left(1-\frac{|\Psi(h)|}{\Phi(h)}\right).
  \quad}                                                             \tag{1}
$$
特别地，**相邻的整星删去代价可相互控制**，没有对数损失。同一个 $V(S_i)$ 也就是[删盒比](../radial/growth.md)的 $\log L_\eta(\{i\})$。在第二式中 $h$ 还可取
$$
                 h=k\delta_i-\sum_{a=1}^k\delta_{y_a},
        \qquad 1\le k\le k_0,\qquad y_a\ne i ,
$$
允许汇点重复，常数再依赖 $k_0$。

[原邻边比较](../../../ising-to-o-n/work/ising-ii/transport.md)和[远端的相对亏量](../../../ising-to-o-n/work/ising-ii/remote.md)在原耦合处控制单键亏量，代价含对数的幂。本页只在左侧比较降耦后的积分，保留右侧上界在原格点和原温度。没有把这一估计倒推成原耦合下的线性邻边比较。

## 整星一起减弱

允许先在有限多处把原格边强改成 $J_f\in[l,L]$，$0<l\le\beta\le L$，两态同时作相应的局部指数重权并各自归一。以下仍写 $\pi,\eta$，删键定义中 $\beta$ 换成该键的 $J_f$。所需常数只依赖 $l,L,k_0$，与初始改动位置和数目无关。参考态仍为新图自由盒和全零角边界的共同极限，这是在两个极限上作同一固定局部重权的结果。

取 $S=S_i$，在 $S$ 上将每条边强换为 $tJ_f$，$0\le t\le1$。下标 $t$ 表示所得读数，$t=1$ 时省略。设 $H=\Phi(h)>0$，并以 $f$ 同时表示从 $i$ 指向邻点 $z$ 的电荷 $\delta_i-\delta_z$。在 $1/2\le t\le1$ 上有
$$
 \begin{gathered}
    c\le\Phi_t(f)\le1,\qquad
    c H\le\Phi_t(h)\le H,\qquad
    0\le\Phi_t(h\pm f)\le C H,\\
                 \Phi_t(h-f)-\Phi_t(h+f)\ge c H .
 \end{gathered}                                                       \tag{2}
$$
首式用单边下界。中间两项用[移点比值 (3)](../../../ising-to-o-n/work/ising-ii/remote.md#有界电荷的移点比值)及 Ginibre，沿 $t$ 积分 $\partial_t\log\Phi_t(h)$ 即可。末式用[一个源与多个汇](../../../ising-to-o-n/work/ising-ii/remote.md#一个源与任意位置的多个汇)的末次离开改道。其六条边的净流之和为 $k$，每条邻边可用避开 $i$ 的固定长度格路从任一其它邻边改到。改到指定边的路径修改只需要这些边强有正下界和上界，涉及的入出数期望由刚才的移点比值控制，因此仍有统一正常数。

## 在同一张重数表上积分

记 $P(t)$ 为两份配分比的积，相对 $t=1$ 计，故 $P(t)$ 有统一正上下界。对任意有限电荷 $p$，在[正弦插入的双角表示](../../../ising-to-o-n/work/ising-ii/chirality.md#双角展开)里取
$$
          u_{p,b}=\sin(p\cdot a-b/2).
$$
这里 $a$ 是一份半角。将两份乘子 $u,v$ 给出的 Gram 内积按 $S$ 上总重数 $n$ 分层，记为 $[u,v]_n$，使得
$$
 \begin{aligned}
     P(t)D_{t,b}(p)&=\sum_{n\ge0} t^n [u_{p,b},u_{p,b}]_n ,\\
     P(t)\big(\Phi_t(f)D_{t,b}(h\pm f)-\Phi_t(h\pm f)D_{t,0}(f)\big)
                       &=\sum_{n\ge0} t^n [u_{h,b},u_{h\pm2f,b}]_n .
 \end{aligned}                                                       \tag{3}
$$
第二式正是[同奇偶的两枚正弦](../../../ising-to-o-n/work/ising-ii/remote.md#端点移动)。每层都半正定。可先在有限盒以全零角外界和任一确定外角作两份，按 $\eta$ 的外部样本平均两份配分比乘内积的表达式。左侧化为两份独立的原态局部读数，第一份送盒极限，第二份用 DLR。右侧有限个读数的层矩阵可沿共同子列取极限，因为把 $S$ 上强度乘二即给统一指数尾界。下文也只使用有限多个正弦与余弦乘积。

令 $c_f=\cos(f\cdot a)$，$m_n(u)=[u,u]_n$。在两边同乘 $c_f$ 后重编号，在 $f$ 上多出一枚副本，故
$$
       m_n(c_f u)\le \frac{n+1}{2J_f}\,m_{n+1}(u).
$$
用 $u_{h\pm2f,b}=2c_f u_{h\pm f,b}-u_{h,b}$，得
$$
   \sum_n \frac{m_n(u_{h\pm2f,b})}{(1+n)^2}
       \le C\int_{1/2}^1 \big(D_{t,b}(h\pm f)+D_{t,b}(h)\big)\,dt .
                                                                    \tag{4}
$$
确实 $\int_{1/2}^1 t^n dt\asymp(1+n)^{-1}$。于是 (3) 第二式的括号记作 $B_{f,\pm}(t)$ 时，
$$
 \begin{aligned}
  \int_{1/2}^1 |B_{f,\pm}(t)|\,dt
    &\le C\sum_n\frac{\sqrt{m_n(u_{h,b})m_n(u_{h\pm2f,b})}}{1+n}\\
    &\le C\sqrt{D_b(h)}
       \left[\int_{1/2}^1\big(D_{t,b}(h\pm f)+D_{t,b}(h)\big)\,dt\right]^{1/2}.
 \end{aligned}                                                       \tag{5}
$$
关键在于把 $1/(1+n)$ 全部放在高荷一侧再用 Cauchy。若先对固定 $t$ 的两项分别求范数，再在 $t$ 上积分，会丢掉重数相同这个条件。

## 闭合

任取相位 $b$，令
$$
   Z=H^{-1}\sum_{f\in S,\pm}\int_{1/2}^1 D_{t,b}(h\pm f)\,dt,\qquad
   Y=\sum_{f\in S}\int_{1/2}^1 D_{t,0}(f)\,dt,\qquad
   r=D_b(h)/H .
$$
由 (3) 第一式有 $D_{t,b}(h)\le C D_b(h)$。由 (2)、(3) 第二式和 (5)，
$$
                       Z\le C Y+C\sqrt{r(r+Z)} .                    \tag{6}
$$
再在点 $i$ 对相位 $h\cdot\theta-b$ 的正弦分部，参考态用相位零，实际态用 $b$。相减得
$$
       2 k D_{t,b}(h)
          =\sum_{f\in S} tJ_f
                       \big(D_{t,b}(h-f)-D_{t,b}(h+f)\big).
$$
将右侧两个读数各写成 $\Phi_t(h\pm f)D_{t,0}(f)/\Phi_t(f)$ 加上 $B_{f,\pm}(t)/\Phi_t(f)$。主项差对每个 $f$ 都有 (2) 末行的正下界。积分后除以 $H$，得
$$
                      Y\le C r+C\sqrt{r(r+Z)} .
$$
和 (6) 合用，得到 $Y+Z\le C r$，也允许 $r=0$。在 (3) 第一式用 $p=f,b=0$ 的非负系数，$[0,1/2]$ 上的积分也至多为 $[1/2,1]$ 上的固定倍数。故
$$
        V(S_i)=\sum_{f\in S} J_f\int_0^1 D_{t,0}(f)\,dt\le C r .
$$
取 $b$ 为最优相位即得 (1) 第二式。

## 从整星回到一条键

只把 $e$ 的边强乘 $s$，记 $d(s)$ 为改动后该边的 $D_0(e)$。则
$$
     V(\{e\})=J_e\int_0^1 d(s)\,ds .
$$
取 $1/2\le s\le1$ 使 $d(s)\le 2V(\{e\})/J_e$。在这份改图上用刚才结论，取 $h=e,b=0$，其 $\Phi(e)$ 一致离零。改图上再删整星的代价不超过 $C V(\{e\})$。加上已沿 $e$ 降耦的代价，得到原图的 (1) 第一式。相邻两点共用一条边，故 $V(S_i)\asymp V(S_j)$。

特别地，固定 $o$，若 $\eta\ne\pi$，则对每个 $i$ 有
$$
       V(S_i)\ge c_{\eta,o}\exp(-C_\beta |i-o|_1).
$$
确实 $V(S_o)>0$，否则有一条键上 $D_0(e)=0$，由[单键严格性](../../../ising-to-o-n/work/ising-ii/prism/strict.md)即得 $\eta=\pi$。此下界仍然允许 $V(S_i)$ 在远处快速衰减，未导出固定中心的唯一性。
