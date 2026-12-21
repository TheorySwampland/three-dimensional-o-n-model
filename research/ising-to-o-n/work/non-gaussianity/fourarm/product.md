# 把改图中的两根磁腿分别求和

**研究推导，待复核。** 沿用[两份小集估计](level.md)中的三维临界自由 XY、W、无纯接触及有限图。对同一对弱端，取
$$
 \bar h_i=\frac1n\sum_{z\in D}G^J_{w_i z},\qquad
                     P=\frac{\bar h_1\bar h_2}{g_r}.
$$
此处 $P$ 是在同一张改图上**分别**求两条链的和。原来 $A$ 用两条链共享实际时间。由普通 Wick 与 Ginibre，
$$
             A\le 2P,\qquad
             P\lesssim A+ G^J_{w_1w_2}.                              \tag{1}
$$
第二式逐项用
$G^J_{w_1 a}G^J_{w_2 c}
 \le C_J(a+c-w_1-w_2)+G^J_{w_1w_2}G^J_{ac}$。
确实 Ginibre 比较给两种方向之和的下界，另一个方向用 Wick 后约去同一乘积。这里不能直接把 $P$ 压到 $C A$。

## 不用磁窗亏损的近一次比较

若顶层有 $b_l/b_r\lesssim(r/l)^\rho$ 于 $1\le l\le r$，则对任意 $0<\theta<(3-\rho)/\rho$ 有
$$
                  \boxed{\quad H\lesssim_\theta
                             P+P^\theta B^{1-\theta} .\quad}         \tag{2}
$$
特别在普通上纪录可用任意 $\theta<1$。与[缩近负窗](local.md)相比，此处的幂次较好，$P$ 与 $A$ 的区别保留下来。

以 $f$ 表 $D$ 中的均匀概率窗，$H_x(i,j)=C_J(2x-i-j)$。从[差向开迹](../../large-charge/dipole.md#输入和交换)用两份表 $2x-w_1-w_2,\ 2x-i-j$，对 $i,j$ 的位置分别按 $f$ 平均得到
$$
      H_x(w_1,w_2) H_x(f,f)
              \le 2 H_x(w_1,f)H_x(w_2,f).
$$
用 $H_x(f,f)\gtrsim g_r b_r$，记 $R_i(x)=H_x(w_i,f)/(b_r\bar h_i)$，零分母时直接处理不通图。有
$$
                 H_x(w_1,w_2)/b_r\lesssim P R_1(x)R_2(x).
$$
选 $0<\eta<(3-\rho)/3$ 使 $\theta=\eta/(1-\eta)$。由[单弱端分层 (2)](level.md#两份照同一集合计时的读数)，$|E|/n=\delta$ 时 $\sum_{x\in E} R_i(x)/n\lesssim \delta^\eta$，故在 $R_1\le K$ 上按 $R_1$ 的二进层求和，得到 $H$ 的这一部分至多 $C K^{1-\theta}P$。另一部分用[双弱端小集 (2)](sparse.md#小集在双弱端时间矩中的费用)，至多
$C K^{-\theta} B^{1-1/p}(A+H)^{1/p}$。
若 $H>2P$，用 (1) 和 Young 不等式吸收，得
$$
                 H\lesssim K^{1-\theta}P + K^{-\theta}B
                             \qquad(K\ge1).
$$
其余情形也有该界。取 $K=\max(1,B/P)$ 得 (2)。

## 对初段筛选的含义

在[公共首段测度](stop.md#首段的公共测度)上同样可用任意权 $F$。定义
$$
      \mathcal P_D(F)=\frac1{b_R}
        \int F\ \frac{F^J_{w_1 f} F^J_{w_2 f}}{g_R}\,d\nu ,
$$
其中 $F^J_{w_i f}=G^J_{w_i f}$ 不含半径，半径已在 $\nu$ 内；$D$ 的尺度为 $R$ 的固定正比例。则
$$
      \frac1{n b_R^2}\sum_{y\in D}\mathcal M_{xy}(F)
         \lesssim_\theta \mathcal P_D(F)
                           +\mathcal P_D(F)^\theta
                                \mathcal B(F)^{1-\theta}.           \tag{3}
$$
$\mathcal B$ 用到达该盒的普通根闭迹。由 (1)，$0\le F\le1$ 时 $\mathcal P_D(F)\lesssim1$，因为 $G^J_{w_1w_2}$ 按共同首段积分后只需根闭迹到过半径 $R$，用[根闭迹触面](../interior/root.md#完整的两条路)。对[停到负根附近的版本](arrival.md#停在负根小盒以前)，若 $D$ 边长为 $\delta R$ 的量级，在 (3) 右端第一项不额外付费，第二项多付 $(b_r\sqrt\delta/b_R)^{1-\theta}$，条件是 (2) 的顶层比较常数在 $r\asymp\delta R$ 处一致。这里 $\mathcal B$ 在换算时已用[小盒命中](volume.md#根闭迹碰到远处小盒)放大成常数，故第二项具体为
$\mathcal P_D(F)^\theta (b_r\sqrt\delta/b_R)^{1-\theta}$。这是由
$(b_r/b_R)P=(q_r/q_R) F^J_{w_1f}F^J_{w_2f}/g_R$
给出的换算，若 $q_r/q_R$ 未知一致有界，还须在每处 $\mathcal P_D$ 上乘该比值。此法没有把两条独立后续链误认为一条完整普通桥的切口。尤其不能直接以[普通桥内点 (1)](middle.md#结论)的上界代入 $\mathcal P_D(F)$。
