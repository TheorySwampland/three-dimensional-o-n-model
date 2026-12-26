# 绕数方差的单键平方改权及强度响应

研究推导，待复核。在[纵向叠加的方环](tower.md)中取绕数方差本身作读数。只保留一处主层，无需[另一处控制层](column.md)。在同一个低侧参数上，有一列稀疏键在单键平方改权下的合计次数亏量超过任意常数倍的对数。两个重要的量不因柱高所用的幂任意大而恶化。一个是改权密度的二次矩的幂次上界，另一个是单位高度上绕数为一的独立试验所提供的相位费用下界。

## 结论

假设三维最近邻零场 XY 有 $\beta_\chi<\beta<\beta_c$。固定[全格点积严格幂](../xy/endpoint.md#结论) $1<p<3/2$ 和 $0<\alpha<2p-2$。图为
$$
   \{(a,d):2R\le\max(|a|,|d|)\le 6R\}\times\mathbb Z/M\mathbb Z,
                             \qquad M=R^b .
$$
横截面自由，$b\ge 8$ 是任意固定整数。用[主层](tower.md#将子层穿越变成指定整数绕数)的全部例外深度 $I$，以及其中一份第 $k/2$ 级子层的例外深度 $I'$，$R=W_k^4$，$k$ 偶。左臂 $a<0$ 上深度 $d$ 至 $d+1$ 的穿键在 $I'$ 上取强度 $s$，在 $I\setminus I'$ 上取 $s_+$，其余键都取 $\beta$。记 $D$ 为 $I'$ 的所有这类穿键，$|I\cap[x,x+l]|\le C(1+l)^\alpha$，$I\subset[-R,-R/2]$。

用 $W$ 记普通真空有向 Taylor 流中左臂 $d=0$ 至 $1$ 的切口净数。置
$$
    V=\mathbb E W^2,\quad h_e=\partial_{J_e}V,\quad
    K_{ef}=-\partial_{J_e}\partial_{J_f}V,\qquad
                    D_D=\sum_{e\in D}\partial_{J_e}.
$$
独立取两份普通真空流，合计无向表为 $k^\circ$，逐键随机编号。给定表取均匀平衡定向 $\sigma$，$W_\sigma$ 为它的切口净数。定义
$$
    d_j=\mathbb E[\sigma_j W_\sigma\mid k^\circ],\qquad
    B_e=\sum_{j\in e} d_j^2,\qquad
    \frac{d\nu_e}{d\mathbb P_{0,0}}=\frac{B_e}{\mathbb E_{0,0}B_e}.
$$
这里 $j$ 逐枚计带编号的支，$\mathbb P_{0,0}$ 表原两份独立真空律，单份总次数记 $N_e$。

存在 $C,\lambda>0$ **不依赖于 $b$**，可选 $I'$ 和 $s,s_+$，$1/20<s<s_+<\beta$，$s,s_+\to\sigma_*\in(1/20,\beta_\chi]$，使
$$
 \boxed{\begin{aligned}
    &M R^{-C}\le V\le CMR,\qquad
         0<\mathbb E e^{\mathrm i t W}
                        \le e^{-M R^{-C}(1-\cos t)}\quad(t\in\mathbb R),\\
    &R^{-2\lambda}\le D_DV/V\le 2R^{-\lambda},\qquad
              -D_D^2V/(D_DV\log R)\longrightarrow\infty .
 \end{aligned}}                                                       \tag{1}
$$
存在 $e\in D$ 及 $U\subset D\setminus\{e\}$，使 $E=\{e\}\cup U$ 的最小键距趋于无穷。沿纵向平移后 $e$ 位于第零层，$U$ 只在 $|z|\le R^3$ 的层内，且
$$
 \boxed{\begin{aligned}
    &\sup_{i\in E}\sum_{f\in E\setminus\{i\}}
           (1+\operatorname{dist}(i,f))^{-2p}=o(1),\\
    &h_e\ge R^{-C},\quad 0<h_f\le h_e,\quad K_{ef}>0\qquad(f\in U),\\
    &\mathbb E_{0,0} B_e=2J_e h_e,\qquad
                   \left\|\frac{d\nu_e}{d\mathbb P_{0,0}}\right\|_2\le R^C,\\
    &\frac1{\log R}\sum_{f\in U}
                (2\mathbb E N_f-\mathbb E_{\nu_e} k^\circ_f)
                                              \longrightarrow\infty .
 \end{aligned}}                                                       \tag{2}
$$
常数允许随固定的温度、疏度参数变化。对充分大 $R$ 的要求可以依赖于 $b$。

## 绕数的对称差

[两列方向](../neutrality/euler.md#两套方向) $\sigma,\xi$ 分别取保留两表方向、把第二表反向，给定 $k^\circ$ 时它们独立同律。则
$$
       N_e^{(1)}-N_e^{(2)}=\sum_{j\in e}\sigma_j\xi_j,\qquad
                     W_1^2-W_2^2=W_\sigma W_\xi .
$$
乘积在给定表时的期望正是 $B_e$，无条件则为 $2\operatorname{Cov}(N_e,W^2)=2J_e h_e$，故 $h_e\ge0$。$B_e$ 给定表后与温度无关，在 $k^\circ_e=0$ 时为零。因此 $h_e$ 乘普通真空配分的平方后有非负幂系数。对所有 $e,f$ 有
$$
                K_{ef}\le 2\min(h_e,h_f).
                                                                    \tag{3}
$$
确实真空配分的对数强度导数为 $\mathbb E N_f\le J_f$，去掉 $J_e$ 的一次幂后分子仍有非负系数，交换 $e,f$ 即得。对 $f\ne e$ 和 $h_e>0$ 还有精确式
$$
           2\mathbb E N_f-\mathbb E_{\nu_e} k^\circ_f
                                        =J_f K_{ef}/h_e .           \tag{4}
$$

现在只在**第二份物理流**上均匀配对入出箭头。若第 $j$ 支在第二份中，记相应闭迹为 $\gamma_j$，其有向绕数为 $w_{\gamma_j}$。由两列均值为零，
$$
 \begin{aligned}
 d_j&=\tfrac12\mathbb E[(\sigma_j-\xi_j)(W_\sigma-W_\xi)\mid k^\circ]\\
    &=2\mathbb E[\mathbf1_{\{j\text{ 在第二份中}\}}\sigma_j
                                      w_{\gamma_j}\mid k^\circ].
 \end{aligned}
$$
第二步用其它闭迹独立反向。因此
$$
             B_e\le 4\mathbb E\left[
                 \sum_{j\in e\text{ 的第二份中}}w_{\gamma_j}^2
                                              \,\middle|\,k^\circ\right].
                                                                    \tag{5}
$$
该式避免在合计表的单列定向上估计长圈。

由[纵向普通谱隙](column.md#扭转后的纵向谱隙)及[物理闭迹的范围 (3)](process.md#闭迹的纵向范围)，纵向直径超过 $R^3$ 的任一闭迹出现的概率至多 $C(MR^2)^2 e^{-cR}$。总箭数任意固定次矩至多是 $MR^2$ 的固定幂，故此例外对 (5) 右侧的二次矩贡献小于任意固定负幂。否则只用距 $e$ 的纵距至多 $R^3$ 内的真实箭数 $N_*$，和式至多 $N_*^3$。逐键指数矩一致有界，故 $\mathbb E N_*^6\le C R^{30}$。用 Jensen 得
$$
                         \mathbb E_{0,0} B_e^2\le C R^{30}.         \tag{6}
$$
该估计对每个固定 $b$ 的幂次相同。

## 只调一个子层

令 $\mathcal T$ 为整个第 $k$ 级主层在横向无限、两端自由时的首末面点积行和。允许各深度的强度不同，只要求横向平移不变。于是有
$$
                    V/M\le C R^{10}(\mathcal T+e^{-c M/R^2}).      \tag{7}
$$
这是[单位高度上界 (3)](column.md#单位高度的上界)的周期版本。具体地对一次非零绕数闭迹标至多两枚切口步及进出完整主层的两枚步。受限横穿段的点积至多为 $\mathcal T+C e^{CR^2-c M/R^2}$，由主层单独取普通纵向转移，在较长侧代入首投影，再放大横向即可。其它段各付 $C e^{-c l/R^2}+C e^{C R^2-c M/R^2}$，$l$ 取周期短距，用整柱的普通转移。三个相邻纵距可分别求和，首个纵坐标有 $M$ 种，横向位置至多 $(CR)^4$ 种。谱隙的证明仅用所有强度至多 $\beta$。这给出 (7)，无需主层的深度剖面对称。

对 $F=V/M$，有 $F\le CR$，因对实角图的切口配分求二阶导，减掉的是正弦和方差，留下的至多是切口强度和。如果全部例外深度取 $u\ge\sigma_*$，以 $\sigma_*$ 表[主层阈值](onset.md#每个零点右侧都有幂次下界)，则 $F\ge R^{-C_1}$。这是沿纵向删键保留 $c M/R$ 个[恰绕一的方环 (3)](tower.md#将子层穿越变成指定整数绕数)，再用方差的逐键单调性。另一方面，任何单份第 $k/2$ 级子层的例外键都降到固定 $u_-<\sigma_*$ 时，可将 (7) 用于该子层自身。此时行和指数小于任意负幂，故 $F$ 也小于任意负幂。

按[只调一个较小的子层](onset.md#只调一个较小的子层)，取 $\epsilon_k\downarrow0$ 足够慢且 $\epsilon_k\ge1/k$，使降一份至 $\sigma_*-\epsilon_k$ 后 $F\le R^{-2C_1-4}$。在 $[\sigma_*,\sigma_*+\epsilon_k]$ 上积分共同强度的 $\partial_u\log F$，预算至多 $C\log R$。因此可选 $s_+$ 及一份子层使起点处 $D_D F/F\le R^{-3\lambda}$，$\lambda=\delta/40$，$\delta$ 为主层构造指数。用起点的 $F$ 作固定分母，沿降温途中在两门槛 $R^{-2\lambda},R^{-\lambda}$ 之间对 $\log D_D F$ 用中值定理，取得 $s$。仍有 $F\ge(1-C R^{-\lambda}) F(s_+)$，且
$$
            -D_D^2 V\ge
              \frac{\lambda\log R}{2\epsilon_k} D_D V.              \tag{8}
$$
这给出 (1) 的方差和导数部分。

## 低侧图仍有恰绕一的子图

现在 (7) 反给主层 $\mathcal T\ge R^{-C_2}$。令 $L=W_k=R^{1/4}$。因[自由层的质量下界](../xy/slab.md#结论)，横向偏移模超过 $C_* L^2\log R$ 的点积总和至多 $R^{-C_2-1}$，取足够大的固定 $C_*$。所以有某个这样的半径内的偏移，使首末面两点的点积至少为 $R^{-C_3}$。横向截到距首端轴 $R/2$ 以内的损失至多 $C R L e^{-c R/L^2}$，用[第一次触及侧面的标记](onset.md#每个零点右侧都有幂次下界)。这一端点选取不用同轴点积与行和的比较。

在高度 $2R+1$ 的自由方环中，按[沿正方形的增广荷](tower.md#将子层穿越变成指定整数绕数)使用这个偏移后的末端。在该端向深度增大方向走一条强键，然后沿横向两个坐标各走至多一段，补回原轴。每一段长度为 $o(R)$，可在主层外的全强区用[强段 (5)](onset.md#每次把子层数加倍)。具体可先沿深度增大方向走 $R/16$ 的强段后才补偏移，使横段所需的自由盒完全落在全强区。所有这些支撑都在切口以外。主层一段和其余固定多个强段各有逆幂点积下界，段的增广荷合并后物理散度为零，绕数为一。因此自由方环在当前 $s,s_+$ 也有
$$
                              \Pr(W=1)\ge R^{-C_4}.
$$
沿纵向删键叠加这些不交方环，按[任意相位的单调性](signal.md#相位的单键响应)，取每环上一绕数项，得 (1) 的全部实角上界。

## 选取接收键

为使 (2) 的幂次与 $b$ 无关，先截断二阶项的纵距。在切口加实角 $t$，写 $H(t)=\log(Z_0/Z_t)$，$H''(0)=V$。对 $e,f\in D$，写 $C_e=\cos\nabla_e\theta$，则
$$
              K_{ef}=\left.\partial_t^2
                  \operatorname{Cov}_t(C_e,C_f)\right|_{t=0}.
$$
在 $|t|\le c_*R^{-4}$ 内，按[转移的范数扰动](moderate.md#实偏移的无条件费用)，两层之间纵距为 $l$ 时协方差模至多 $C e^{-cl/R^2}+C e^{C R^2-cM/R^2}$。确实单步转移只在 $O(R)$ 条切口键上有改动，足够小的实角时谱隙仍至少 $cR^{-2}$，不需另设弱层。协方差对 $t$ 的四阶导由有界角作用的求导公式至多为 $C(MR)^4$。在 $t=0,\pm R^{-8b-20}$ 用中心差分，得
$$
              |K_{ef}|\le R^{-4b-12}
                                \qquad(l\ge R^3).
$$
这部分即使对 $D^2$ 求和也可忽略。

保留 (8) 中的正项，每对交给 $h$ 较大的一端。按 (3)，距离小于 $m=\lceil\epsilon_k^{-1/6}\rceil$ 的项合计至多 $C m^3 D_D V$。纵距至多 $R^3$ 时，每个接收者对应至多 $C R^5$ 个付款键。丢弃 $h_e<R^{-C_5}$ 的接收者，合计损失至多 $C M R^{7-C_5}$。由 $D_D V\ge M R^{-C_1-2\lambda}/2$，可取与 $b$ 无关的 $C_5$ 消掉此项。对其余接收者按 $h_e$ 加权平均，某个 $e$ 的付款和至少 $c (\log R) h_e/\epsilon_k$。在其付款键中按坐标模 $2m$ 分组，先把纵坐标提升到距 $e$ 至多 $R^3$ 的整数。取和最大的一组为 $U$，则
$$
                  \sum_{f\in U} K_{ef}/h_e
                             \ge c\,\epsilon_k^{-1/2}\log R .
$$
其间距和到 $e$ 的距离都至少为 $m$。半径 $r\ge m$ 球内的入选数至多 $C(r/m)^2(1+r)^\alpha$，按二进求和得 (2) 的首式。由 (4)、(6) 及 $s>1/20$ 得其余结论。
