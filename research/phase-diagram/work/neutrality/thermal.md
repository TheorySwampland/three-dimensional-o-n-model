# 用一张垂直圆周表读出真实变温的接触项

**研究推导，待复核。** 固定有限 $N\ge3$。与[按路前缀取根](../doubling/depletion.md)不同，这里不要求在开路剩余图上计算比热。把所有场腿间的路一起考虑，正项是一个点上不同开路的数目，减项只用**二维**角图的配分对平方半径的导数。在三维均匀格图上，此式给区分重入和阈值的两个充分条件，尚缺减项的单侧界。

## 一个固定平面的余项

有限无场铁磁球面图加非负场 $h_i X_i$，边强 $J_{ij}$。取垂直于 $X$ 的二维平面 $D$，$r_i=|\Pi_D s_i|^2$，$a_i=1-r_i$。写
$$
 \begin{aligned}
 Z_2(r)&=\int\exp\left(\sum_{\{i,j\}} J_{ij}\sqrt{r_i r_j}
                                   \cos(\theta_i-\theta_j)\right)\,d\theta,\\
 B_i(r)&=\partial_{r_i}\log Z_2(r),\qquad
 C_k(i)=\langle (X_i+\mathrm iY_i)^k\rangle_h,\qquad
 \alpha=N/2 ,
 \end{aligned}
$$
$Y$ 是任一垂直于 $X$ 的轴。$Z_2$ 取积概率先验，展开后在每个平方半径中只见非负整数次幂，$B_i$ 在端点取连续延拓。记 $\Delta F=\langle F\rangle_h-\langle F\rangle_0$。

对所有键和场腿作[球面实配对](probe.md#有限图上的精确读数)，每根场腿的方向均为 $X$。令 $T_i$ 计经过 $i$ 的不同场腿间开路数，含端点，回访同一处不再计。每点有
$$
 \boxed{\begin{aligned}
       \frac12\sum_{j}J_{ij}\Delta(s_i\cdot s_j)
                         +\frac{h_i}2\langle X_i\rangle_h
              &=\mathbb E_h T_i+\Delta B_i(r),\\
       \mathbb E_h T_i
              &=\sum_{l\ge1}(\alpha-1+2l) C_{2l}(i),\\
       C_{2l}(i)
              &=\mathbb E_h\frac{(T_i)_{\underline l}}{(\alpha+T_i)_l},
                    \qquad -\Delta r_i=\frac{C_2(i)}{\alpha}.
       \end{aligned}}                                               \tag{1}
$$
这里下降阶乘在 $l>T_i$ 时为零，$(x)_l$ 无下划线表示上升阶乘。各处 $\mathbb E_h$ 只指实配对。$\Delta B_i$ 中按该场和零场下**各自的真实全图**取 $r$，没有用退火的平均半径代入角配分。

## 边界密度

单独留下 $i$，其余点全部配对。避开 $i$ 的圈和场路直接计价，以 $i$ 为两端的无场段给 $s_i\cdot s_i=1$，场腿到 $i$ 的段各给 $X_i$，包括本点场腿。后一数目在积分后为偶数 $2t$。在 $i$ 补全配对时每条经过 $i$ 的场路恰好消耗两条这样的段，故 $t=T_i$，与补全配对无关。所有偶函数的单点积分因此可按 $T_i=t$ 的概率，混合单点球面先验乘 $X_i^{2t}$ 再归一的积分。奇数段对偶函数积分为零，无须声称整个有场单点密度是偶函数。

在此混合的第 $t$ 项，$a_i$ 服从 $\operatorname{Beta}(\alpha-1+t,1)$。所以有场边缘密度 $p_i$ 在 $a_i=1$ 处取值
$$
           p_i(1)=\alpha-1+\mathbb E_h T_i,\qquad
         \langle r_i\rangle_h=\mathbb E_h\frac1{\alpha+T_i}.
                                                                    \tag{2}
$$
在同一项插入 $(X_i+\mathrm iY_i)^{2l}$，新腿都只能接到旧腿。球面配对矩除以 $X_i^{2t}$ 的球面均值正好是 (1) 的阶乘比。写该比为 $u_l$，则
$$
    (\alpha-1+2l)u_l=(t-l+1)u_{l-1}-(t-l)u_l .
$$
逐项相加得到 $t$。所有项非负，故可先求和再对 $t$ 平均，证明 (1) 后两行。

## 从边界到热响应

记 $Z_{N-2}(a;h)$ 为活动补空间的方向配分，用实际长度 $\sqrt{a_i}$，场 $h_iX_i$ 在这一块。$a$ 的边缘密度正比于
$$
           Z_{N-2}(a;h) Z_2(1-a)\prod_i a_i^{\alpha-2} .
$$
对 $a_i$ 作一次分部，用概率密度乘 $a_i$，下端为零，上端为 (2)。从而
$$
    \mathbb E_h T_i
       =\left\langle a_i\partial_{a_i}\log Z_{N-2}(a;h)
                                     -a_i B_i(r)\right\rangle_h .
$$
第一项读活动块在本点的全部入射键及本点场，每一项乘一半。另有 $r_iB_i(r)$ 读垂直块全部入射键的一半。所以
$$
   \mathbb E_h T_i+\langle B_i(r)\rangle_h
       =\frac12\left\langle \sum_j J_{ij}\,s_i\cdot s_j+h_iX_i
                                                    \right\rangle_h .
$$
减去零场式即为 (1) 首行。此处活动块可以只有一根轴，端点分部仍可积。

## 两个温度条件

三维最近邻偶周期立方图，$J_{ij}=\beta$，场为常数 $h\in(0,1]$。写 $P$ 为每点压强的场增量，$M=\partial_h P$，$\chi=M/h$，省略空间指标。设
$$
      D=\langle B_0(r)\rangle_0-\langle B_0(r)\rangle_h,\qquad
          K_N=\frac{N(N+2)}4 .
$$
由 (1)，
$$
 \boxed{\quad
      \beta\partial_\beta P+\tfrac12 hM
         =\mathbb E_h T_0-D
         \ \ge\ K_N(\langle r_0\rangle_0-\langle r_0\rangle_h)-D .
        \quad}                                                      \tag{3}
$$
$N=3$ 有 $K_3=15/4$，与[单点方差比较](../resample/debit.md#单点的改进)一致。这里的 $K_N$ 对一般 $N$ 读的是二维垂直块，也没有在条件图上另放自环。由[真实变温的标量分解](../doubling/balance.md#真实温度和环境变化)，亦可对照两种做法对环境的收费。

* 若在任意有序分支内点至其假设的有限右端的整个温区，一致有 $D\le\mathbb E_h T_0+C hM$，即可排除该右端。因 $hM\le2P$，可先对 $\partial_\beta\log P$ 积分，送体积极限再令 $h\downarrow0$，用 $P/h\to m_*$ 即可。该条件不要求 $\mathcal D_N$ 连通。
* 若 $\beta_*<\beta_c$，取任意 $b\in(\beta_*,\beta_c)$。只要在 $[\beta_*,b]$ 的全部充分小场和充分大周期上，一致有
$$
       D\le\mathbb E_h T_0-\delta C_2+C hM,\qquad \delta>0,           \tag{4}
$$
  就有矛盾。事实上令 $u=P/h^2$，有 $u\le\chi\le2u$。由[全温区开迹下界 (1)](../disorder/duration.md#从磁化率下降到平均步数)，$C_2/(hM)\gtrsim \chi^{9/14}$，故 $u$ 超过固定门槛后，$\beta\partial_\beta u\ge c u^{1+9/14}$。在 $\beta_*$，按[发散点正场下界 (1)](../disorder/average.md)先取小场再取大周期即可使初值任意大。这样的微分不等式不能延伸到 $b$。其中的场须可先固定、再令周期充分大即可。未对中间的温度假设磁化率发散。

对 $N=3,4$，$a$ 的两块方向都至多二维，故由[半径的格条件](../resample/spray.md#半径的最大外界和最小外界)，可取真实单调耦合 $r^h\le r^0$。确实增场的条件配分比随活动长度不减，用符号或角图的 Ginibre 比较即可。写 $\mathcal B=\sum_i B_i$，则
$$
     D=\frac1V\mathbb E\int_0^1\sum_j(r_j^0-r_j^h)
        \,\partial_{r_j}\mathcal B\big((1-t)r^h+t r^0\big)\,dt .     \tag{5}
$$
以相同权的平均值为分母，需要比较的是这一加权斜率与 $K_N$。斜率至多 $K_N$ 足够第一项，至多 $K_N-\epsilon$ 足够第二项。这里的 $\partial_{r_j}\mathcal B$ 读每张表上的真实 XY 方向图。没有取得所需上界。$N\ge5$ 的 (1) 至 (4) 不要求存在同样的单调耦合。

## 零场的固定多荷

取[真开路](probe.md)的 $G_k(x,y)>0$、$L_e$，记 $t_i$ 为 $k$ 路中经过 $i$ 的不同路数。置
$$
       H_e=J_e\partial_{J_e}\log G_k(x,y),\qquad
            d_i=\mathbf1_{i=x}+\mathbf1_{i=y} .
$$
$N\ge4$ 时，取一张垂直于荷平面的二维平面为 $D$。在平方半径表的律中插入 $z_x^k\bar z_y^k/G_k(x,y)$，记结果为 $\mu_k$，未插入时为 $\mu_0$。给定 $D$ 的全部平方半径后，活动块的两端同号和异号收缩分别为零和二，故 $\mu_k$ 仍是概率。$N=3,k=1$ 亦可用实端 $X_xX_y/\langle X_xX_y\rangle$，取垂直于 $X$ 的 $D$。在这些范围内有
$$
 \boxed{\begin{aligned}
      \tfrac12\left(\sum_{e\ni i}H_e+k d_i\right)
                 &=\mathbb E_k t_i+(\mu_k-\mu_0) B_i(r),\\
           (\mu_0-\mu_k)r_i&=\mathbb E_k
                             \frac{t_i}{\alpha(\alpha+t_i)} .
        \end{aligned}}                                             \tag{6}
$$
在 $i$ 外先配对，直接连接 $x,y$ 的不同路径数为 $k-t_i$。剩余两种外腿各 $t_i$ 枚通到 $i$，同侧连接因零平方消失。所以在 $i$ 乘的是 $|z_i|^{2t_i}$，在实端情形是 $X_i^{2t_i}$。对活动方向积分后 $a_i$ 仍服从 (2) 所用的 Beta 分布。对 $a_i$ 乘密度分部，标量格点端点的显式长度另给 $k d_i/2$，其余与 (1) 相同。

另有一个只用原图的逐键热导界。对 $N=3,4$、任意 $k\ge1$，
$$
      \boxed{\qquad
       -\frac{N-2}2\mathbb E_k L_e+\frac N2\,A_e
                  \le H_e\le\mathbb E_k L_e,\qquad A_e\ge0 .
             \qquad}                                               \tag{7}
$$
这次活动块取荷平面。给定其长度表 $u$，以 $F(u)$ 记带实际长度 $u_x^k u_y^k$ 的条件角点积，定义 $A_e=\mathbb E_u[J_e\partial_{J_e} F(u)]/G_k$，微分时固定表。由 Ginibre，$F$ 递增，$A_e\ge0$。记 $b_e^+,b_e^-$ 为给定 $u$ 的两块键能条件均值，均含 $J_e$。前者递增，后者递减。由两块格条件，
$$
   H_e^+=A_e+\operatorname{Cov}_u(F,b_e^+)/G_k\ge A_e,\qquad
   H_e^-=\operatorname{Cov}_u(F,b_e^-)/G_k\le0 .
$$
两式是分别只变活动和被动键强时的导数。两者之和为 $H_e$，而
$H_e^+-2H_e^-/(N-2)=\mathbb E_k L_e$ 由[无迹式 (3)](probe.md#有限图上的精确读数)的一次情形直接得到。解出两者即证 (7)。特别在该文 (1) 的中部，真实 $|H_e|$ 与条件角图的 $A_e$ 都至多 $C b(r)\log^4(2R)$。这仍没有给 $H_e$ 定号。
