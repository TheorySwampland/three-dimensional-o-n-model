# 在趋薄的板内选取稀疏平面，横宽允许增长

**条件原格定理，研究推导待复核。** 三维最近邻 $\beta_\chi$ 全格零场自由 XY。假设 W、H。从[向内平移镜面](../marked/slab.md#向内平移镜面)的两侧磁窗检验出发，改用一批实际平面上的弱磁报告。以下先做单条普通桥的计算，随后给出[投影估计](project.md)。记
$$
     b_R=\sqrt{E[z_0^2\bar z_{R e_1}^2]},\qquad
     \Gamma_R=R^3 b_R,\qquad b_R=R^{-D_2+o(1)},\quad D_2<3/2 ,
$$
用[严格二荷指数](../endpoint/coincidence.md)。$\mu_{xy}$ 为普通复桥，质量是全格点积二点 $G(x,y)$，$T_A$ 为桥在 $A$ 的实际时间，采用[普通桥的时间约定](../fractal/transit.md)。

## 位置与结论

任取足够小的固定 $\rho>0$，例如 $0<\rho<1/40$。可取固定 $0<\tau\ll\sigma\ll\rho$。置
$$
              H_R=R^\tau,\qquad d_R=\lfloor R^{1-\tau}\rfloor,
              \qquad K_R=\lceil R^\rho\rceil .
$$
在 $d_R/2\le x_1\le3d_R/2$ 内选 $K_R$ 张随机坐标面并同时取关于 $x_1=d_R$ 的镜像面。每张只测横向 $[-2H_R R,2H_R R]^2$ 内的整片。记并集为 $\mathcal S$。选法可使各面两两距离至少 $R^{1-3\rho-\tau}$，且对任意固定 $c_0,C_0>0$，端点 $x,y$ 在 $Q_{C_0 R}$ 中、$x_1\le-c_0R$、$y_1\ge c_0R$ 时，
$$
          \boxed{\qquad
          E_{\rm plan}\int e^{-c R^{-1/2} T_\mathcal S}\,d\mu_{xy}
                               \le C R^{-\delta}G(x,y) .
                \qquad}                                            \tag{1}
$$
$c>0$ 任意固定，$\delta>0$。这里 $\tau$ 一方面给出趋零的物理板厚，另一方面使物理横宽趋向无穷，取同一小幂只是为了简化记号。不要求固定剂量的局部硬端替换。

## 一张方片的上占据

对任意坐标面中的边长 $s$ 方片 $B$，有
$$
              \int T_B^k\,d\mu_{xy}
                      \le C_k G(x,y)(s^2 b_s)^k
                             \qquad(k=1,2,\ldots).                  \tag{2}
$$
沿用[允许重访的原格计步](../amplitude/occupation.md#允许重访)。记录起点在该方片的实际步骤总数，必要时加一次末点，即上盖所用实际时间。只需把该文从三维格方改为二维方片。指定 $k$ 步的起点互离且距端点至少 $\epsilon s$ 时，同一[割步估计 (2)](../amplitude/occupation.md#分离的步骤)在每个有序位置表上给 $C_{k,\epsilon}G(x,y)b_s^k$，现在位置数至多 $s^{2k}$。若在所有步中独立有放回选取 $k$ 步，以至少一半概率不满足该分离，则把方片细分为 $A^2$ 个等小片，$\epsilon=1/A$，至少一片占总数的固定正比例，常数只依赖 $k$。这是因为每个小片和端点的 $s/A$ 邻域都至多涉及固定数目的小片。于是第 $k$ 阶步数矩除以 $G(x,y)$ 的方片上确界满足
$$
             F(s)\le C_k A^2 F(s/A)+C_{k,A}(s^2 b_s)^k .
$$
先取 $s$ 为 $A$ 的整数幂。由[真二荷的倍率界](../pole/exponent.md#结论)，取 $D_2<\alpha<2$、$k(2-\alpha)>2$，$A$ 足够大即能吸收首项。单位片的任意重访沿原来的下降阶乘证明，有限小阶由高阶及总质量插值，再用固定倍率比较即得 (2)。复桥与实色横路在零场的常数归一差不影响估计。

## 保留横向逃逸的总费用

取整个未抽样的候选板为 $U$。则
$$
      \mu_{xy}\{T_U\le R^{-\sigma}\Gamma_R\}
          \le C R^{-\delta}G(x,y).                                  \tag{3}
$$
给出[平板筛选 (6)–(7)](../marked/slab.md#平板上的真盒筛选)允许横宽和厚度同时变化的计数。先以 $E$ 记走出 $Q_{\lfloor H_R R\rfloor}$ 的事件。由[六个远面的反射短桥](../../continuity/real-wick.md#反射图和二阶球谐)及 W 的[两尺度幂界](bath.md)，
$$
                       \mu_{xy}(E)\le C H_R^{-p_-} G(x,y),
                          \qquad 1<p_-<2\Delta .
$$
取 $\sigma=\rho/100$，$\tau=\sigma/10^4$，$\kappa=\sigma/4$，$a=\sigma/512$，把 $U$ 沿第一坐标切为 $k\asymp R^a$ 道互离小带 $U_j$，各带宽度 $\asymp R^{1-\tau-a}$。令 $s=\lfloor R^{1-\kappa}\rfloor$，$t=R^{-\kappa/2}/\Gamma_s$。对 $I\subseteq\{1,\ldots,k\}$ 记
$$
                    F(I)=\int\exp(-t\sum_{j\in I}T_{U_j})\,d\mu_{xy}.
$$
对 $j\in I$ 有
$$
           F(I)\le\mu_{xy}(E)+\tfrac12 F(I\setminus\{j\})
                                      +C_N R^{-N}G(x,y) .           \tag{4}
$$
确实在 $E^c$ 上路必经该带中三分之一至少 $c R^{\kappa-\tau-a}$ 座半径 $s$ 的格网盒。只覆盖位于横向 $[-H_R R,H_R R]^2$ 内的路径，盒数至多 $C R^{2\tau+3\kappa}$，各盒固定大比例扩张仍在该小带内，重叠次数一致有界。按命中数除后可放开 $E^c$。在每盒用[保护后的局部命中 (3)](../fractal/transit.md#在一道过渡区先取得任意负幂)及[撤去单带 (4)](../fractal/series.md#每撤去一条带付固定折扣)。所得主系数至多
$C\mathscr L(s) R^{-\kappa/2+\tau+a}$，由该文的对数损失 $\mathscr L(s)\le C\log^C(2+s)$ 最终小于 $1/2$。恢复保护盒内指数时用[三维上占据 (1)](../amplitude/occupation.md#允许重访)，第 $m$ 阶的余量至多
$C_m R^{2\tau+4\kappa-(m-1)\kappa/2} G(x,y)$，先取 $m$ 充分大即给 (4)。这个计数没有从任一首达点重新起步。

由 $\Gamma_R/\Gamma_s\le C(R/s)^3$，$t\Gamma_R\le C R^{5\kappa/2}\le R^\sigma$。迭代 (4) 并用指数 Markov 得 (3)，其中横向逃逸只付一次几何级数，未乘带数或方片面积。

## 采样

由 (2)，除去 $C_N R^{-N}G(x,y)$ 的质量，$U$ 中每一候选面片上的时间不超过
$$
                           C H_R^2 R^\sigma\Gamma_R/R .
$$
确实用 $O(H_R^2)$ 张边长 $R$ 的方片覆盖每层，对所有候选层一并用足够大的固定矩。对这两种好事件上的固定路径，独立均匀有放回抽取 $K_R$ 个层号。写 $T_j$ 为一个层号的时间，$\lambda=c R^{-1/2}$。忽略镜像层时，按重数计算的指数平均至多
$$
    \exp\!\left(-\frac{c' K_R}{R}
                  \frac{\lambda \sum_j T_j}{1+\lambda\max_j T_j}\right)
          \le \exp(-c''R^{\rho-2\sigma-2\tau}).
$$
这里和与最大值对所有候选层取，用 $1-e^{-x}\ge x/(1+x)$、候选层数至多 $C R$，以及 $\lambda\Gamma_R/R\to\infty$。最后一项使用 $D_2<3/2$。

把独立抽样条件到所有候选及其镜像的两两距离均至少 $R^{1-3\rho-\tau}$。失败概率至多 $C K_R^2 R^{-3\rho}=o(1)$，条件化只放大上界固定倍数。在这个事件上原抽样没有重复，加入镜像层只再降低指数。结合 (3) 即证 (1)。
