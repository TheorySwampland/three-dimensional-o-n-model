# 一条通场路的首达得分，不再扣任何末点项

研究推导，待复核。三维最近邻，整数 $N\ge3$，固定有序紧区间 $J$。$v=0$，$R\lesssim |x|,|y|,A=|x-y|\lesssim R$。记 $p_j$ 为未标记实配对中经过一点的不同通场路数等于 $j$ 的概率，见[单点真实次数](../rigidity/visit.md)。本页使用[计时](clock.md)和[得分鞅](score.md)的正场极限。改变所测的远端事件后可完全去掉该鞅公式 (1) 中的末点修正。甚至在首达时就能停止。

## 在正场跑一条路

先取有限正场图。$q_i$ 为半径平方的一半，$\alpha=N/2$，$H$ 是带体积幂次的配分，$M_i$ 是带实际半径的纵向均值。沿单条指定通场路从 $x$ 起跑。当前位置为 $i$ 时以单位速度扣 $q_i$，跃迁率和结束率取
$$
       J_{ij}\frac{M_j}{M_i},\qquad \frac{h_i}{M_i}
$$
且始终使用剩余表。仍记位置及剩余表为 $X_s,Q_s$，终时为 $\tau$。令
$$
   Z_s=\partial_v\log(H M_{X_s})(Q_s)\quad(s<\tau),
        \qquad Z_\tau=\partial_v\log H(Q_\tau).
$$
导数只动第 $v$ 处的半径参数。由[两腿过程](clock.md#经过减时的两种概率解释)的同一推导，去掉未跑的另一枚通场标签即可。即 $\partial_i(HM_i)=H(\sum J_{ij}M_j+h_i)$。对 $q_v$ 微分，沿路径卷积反演，与[非负得分鞅](score.md#鞅与改权)相同，$Z$ 是非负一致可积鞅，$q_v\sup_s Z_s$ 对 $1<p<\alpha$ 有该页的统一 $p$ 次矩界。

令 $T_y(s)=q_y-Q_{s,y}$ 为在 $y$ 的累计耗时，$T_y=T_y(\tau)$。对 $0\le t<1$，置
$$
     E_t=\{T_y>t q_y\},\qquad
     \sigma_t=\inf\{s:T_y(s)>t q_y\}.
$$
未达到时另置 $\sigma_t=\tau$，$t=0$ 且达到时读首达、尚未扣去任何 $y$ 处时间。$v\ne y,x$。则
$$
        \boxed{\qquad
     \partial_v\log\Pr_x(E_t)=
            \mathbb E_x(Z_{\sigma_t}\mid E_t)-Z_0 .
                \qquad}                                           \tag{1}
$$
确实未归一的带事件权在每条步列上为全路径普通步因子乘终点场强，再积分 $H(Q_\tau)$。$E_t$ 不占用 $v$ 处时间的积分边界，所以求 $v$ 导数仍只打到余图上的 $H$，参见[卷积微分](score.md#鞅与改权)。因 $E_t$ 在 $\sigma_t$ 可知，右侧终值可换为停止值。没有让 $t$ 随 $q_v$ 变化。

## 全部门槛的同一响应

回到周期立方体，$J_{ij}=1$ 于近邻，$q_i=q=\beta/2$，$h_i=h/\sqrt\beta$。先体极限再撤场，期望差仍按有限图的 (1) 左端取极限。记
$$
        P_y(t)=\sum_{l\ge0}(l+1)p_{l+1}(1-t)^{\alpha+l},
          \qquad d(x)=x/|x|^3 .
$$
下标只提示在 $y$ 观测，$P_y$ 不依赖其坐标。有某个 $\delta>0$ 使
$$
 \boxed{\begin{aligned}
     \Pr_x(E_t)&=\frac{P_y(t)}{2\pi\rho A}\big[1+O(R^{-\delta})\big],\\
     \mathbb E_x(Z_{\sigma_t}\mid E_t)-Z_0
           &=-\frac{\rho'}{2\pi\rho} A\,d(x)\cdot d(y)
                                     +O(R^{-3-\delta}).
 \end{aligned}}                                                    \tag{2}
$$
误差同时对 **所有** $0\le t<1$ 一致。第二式的停止值也可直接换成 $Z_\tau$。若要读总耗时而不设门槛，把首行的 $P_y(t)$ 换成其 $[0,1]$ 积分就得到 $\mathbb E_x(T_y/q_y)$ 的式子，次行左端对应换成
$$
             \frac{\operatorname{Cov}_x(Z_\tau,T_y)}
                              {\mathbb E_x T_y}.
$$
特别在 $x=-y=R\mathbf e_1$ 时，(2) 次行乘 $\pi R^3$ 趋于 $\partial_\beta\log\rho$。这只读从 $x$ 出发的同一通场路是否达到 $y$，无需让它到达 $0$。可将门槛升至任意接近全部预算。

## 一枚未配对的根

取 $K$ 为本节的固定局部读数，只在本节用作算子名。把 $y$ 的单球面先验换成单位方向 $u=t' T+\sqrt{1-t'^2}\,Y$ 的点质量。记 Gibbs 单次更新所得乘子为 $K_u$，见[根密度](contact.md#从原点整密度取系数)。本节自旋各坐标均用单位半径，$Y$ 为第一横轴。另令 $D=U-\nu U$，$U$ 是原点半颗星，$\nu$ 沿 $T$ 选向。定义
$$
      W(t')=\frac{\nu(Y_x K_u)}{u_Y},\qquad
      W_D(t')=\frac{\nu(DY_x K_u)}{u_Y}.
$$
在有限正场同样定义。先不在 $y$ 配对，$x$ 腿须到达 $y$，否则遇场时被横轴消去。穿入 $y$ 的其它场段数是奇数。返回段各贡献一。于是 $W$ 为奇整函数，$[t'^{\,2l+1}]W$ 对应 $2l+1$ 个场段，另有一枚指定的 $x$ 腿。给 $y$ 恢复普通配对，乘的因子为
$$
            c_{l+1}=(1/2)_{l+1}/(\alpha)_{l+1}.
$$
指定腿通到一枚场腿，其余 $l$ 条通场路经过 $y$。单条指定腿在 $y$ 耗时后剩余比例恰为 $\operatorname{Beta}(\alpha+l,1)$，由[最后配对的时间律](score.md#不用环境比较的耗时)，只保留一条被扣的路。以
$$
        \mathcal T_t W=\sum_l c_{l+1}(1-t)^{\alpha+l}
                                              [t'^{\,2l+1}]W
$$
记相应取系数。记 $m=\nu T_x$，则
$$
     \Pr_x(E_t)=\mathcal T_t W/m,\qquad
     \lim_{h\downarrow0}\lim_{\rm vol}\partial_v\log\Pr_x(E_t)
           =2\frac{\mathcal T_t W_D}{\mathcal T_t W}
                        -2\frac{\nu(DT_x)}{m}.                     \tag{3}
$$
在 (3) 中 $v=0$。这里 $\partial_v$ 改动半径平方的一半，作用于六条普通边时给 $2U$，另有项 $hT_0/\beta$ 逐固定位置及门槛撤场后为零。在有限图可先将原点六条边乘同一系数，对更新乘子取系数后再求导，因此 (3) 未将已固定普通次数的配对律误作 Beta 律。两个整函数在固定复紧集上先送体积、再撤场，与所引根密度证明相同。可直接对 $|t'|=2$ 用 Cauchy，分母 $u_Y$ 在其上离零。

## 转动梯度

记沿 $T$ 的单球面密度为 $P(t')$。则 $\nu_n K_u=P(n\cdot u)$ 由实方向转动后延拓。横轴梯度是 $u_Y P'(t')$。在 $|t'|=2$ 上对 $\nu(Y_x K_u)$ 用[远窗一次分解](../rigidity/probe.md#两窗只留各自的一次项)，代入[横向传播](../rigidity/harmonic.md)。对带 $D$ 的式子直接用[严格零场双窗 (2)](../rigidity/probe.md#结论)。两次都可只取 $K_u$ 关于 $Y$ 的奇部，故无常数贡献。固定复圆上乘子及其各固定阶导数有统一界。得到
$$
 \begin{aligned}
     W(t')&=\frac{m}{4\pi\rho A}P'(t')+O(R^{-1-\delta}),\\
     W_D(t')&=-\frac{m\rho'}{16\pi^2\rho^2}
                           d(x)\cdot d(y) P'(t')+O(R^{-4-\delta}).
 \end{aligned}
$$
第一式含一次相消余项与横轴的配对，按所引一次分解作高阶平均后付宽度的 $-3/2$ 次，再撤去平均。取系数的误差均多出 $(1-t)^\alpha$，由固定圆上的几何级数即可。由 $c_j[t'^{\,2j}]P=p_j$ 有 $\mathcal T_t P'=2P_y(t)$。又 $p_1$ 在有序紧区间一致离零，见[每个次数的下界](../rigidity/visit.md#每个次数的下界与相对误差)。故两次误差都可相对消去门槛因子。最后 $\nu(DT_x)=O(R^{-4})$，代回 (3) 得到 (2)。

若分支有有限右端 $b$，取其内点 $u$，令 $S_R$ 表示反向共线时 (2) 次行左端，可在每个 $R$ 和 $\beta$ 任选可测门槛。由[刚度边缘](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/stiffness.md)，
$$
       \lim_{z\uparrow b}\lim_{R\to\infty}
                        \int_u^z \pi R^3 (S_R)_-\,d\beta=+\infty .
$$
尚未控制首达得分的负部。现在若能将从 $x$ 到 $y$ 的首达事件与 $v$ 处的非负鞅终值作下侧比较，就不再需要另估一份末点通场腿的响应。
