# 同一张图上的大圈相遇处的全部时间分拆

**研究推导，待复核。** 三维最近邻零场铁磁单位球面模型，固定 $N\ge3$，在[周期磁化率端点](../../continuity/endpoint.md#定理) $\beta_*$ 先取偶周期图热力学极限。令 $\theta=N/2$，$K_{ij}=\langle z_i^2\bar z_j^2\rangle$，$b_R^2=K_{0,Re_1}$，$m_R=R^3 b_R$，$Y_R=R^3 b_R^2$。取

$$
             b_l\le C_0 (R/l)^\rho b_R\qquad (1\le l\le R),
                       \qquad 1<\rho<3/2 .
$$

不假设 W。下文保留[无色真空表](site.md)的全部圈，包括零步。各结论也可在有限周期图取上极限。选定 $0\le v_i\le 1/m_R$，支于 $Q_{CR}$，对每枚圈写 $x_\gamma=\sum_i v_i T_i^\gamma$。取 $D\subseteq Q_{CR}$。这里各窗和各点的可测函数都可随格距变动。

## 结论

取 $(t,u,d)$ 服从 $\operatorname{Dirichlet}(1,1,\theta)$，再用独立的 $p\sim\nu_\theta$ 分割 $d$，令 $p^\star=(t,u,d p_1,d p_2,\ldots)^\downarrow$。这是给定从 $\nu_\theta$ 按质量独立抽两次编号互异后的全表及两枚被抽时间，见[一次分拆](site.md#一个抽样分拆)。给每点一个模至多一的实 Borel 函数 $\phi_i(p^\star,t,u)$，以 $\bar\phi_i$ 表它在这份律下的均值。对任意两枚不同圈令

$$
 \begin{aligned}
     J_i^{\gamma\lambda}&=\mathbf1_{\{T_i^\gamma T_i^\lambda>0\}},\\
     h_i^{\gamma\lambda}
          &= J_i^{\gamma\lambda}\phi_i(p_i,T_i^\gamma,T_i^\lambda)
                 -(\theta+2)(\theta+3)\bar\phi_i T_i^\gamma T_i^\lambda .
 \end{aligned}
$$

于是有某个 $\epsilon>0$ 使

$$
 \boxed{\quad
   \mathbb E \sum_{\gamma\ne\lambda}x_\gamma x_\lambda
       \left|\frac{1}{Y_R}\sum_{i\in D}h_i^{\gamma\lambda}\right|^2
                   \le C'R^{-\epsilon}.
      \quad}                                                        \tag{1}
$$

例如可对 $x_\gamma,x_\lambda\ge a>0$ 的所有圈对去掉两权，只需右侧乘 $a^{-2}$。这一步允许先看全表再任取其中一对或一组。取 $\phi_i=1$，便将两枚大圈的共同访问点数除以 $(\theta+2)(\theta+3)$ 换成同点时间乘积和，误差相对于 $Y_R$ 在二阶消失。这个常数与[单圈各自恢复](range.md)所得两份 $(\theta+1)$ 的乘积不同。

## 两个短距费用

记 $b=b_R$，并沿用[单点公式](site.md)的 $H_l$。由轴向上界和纪录，

$$
       \sum_{|i-j|_\infty\le \delta R}K_{ij}
                      \lesssim Y_R \delta^{3-2\rho}
                   \quad(1/R\le\delta\le1),\qquad
       H_i(v):=\sum_y v_y H_2(i,y)\lesssim b\quad(i\in Q_{CR}).
                                                                    \tag{2}
$$

用二进壳求和，固定倍数外圈用轴向不增。又有

$$
       \left\|\sum_\gamma x_\gamma^2\right\|_p\lesssim_p1,\qquad
                 \|D_i\|_p\lesssim_p1,                             \tag{3}
$$

$D_i$ 在本页仅表示该点的边副本总数，与集合 $D$ 区分。第二项由[根点指数矩](edge.md)。第一项可给圈取独立均匀颜色，选中心化、均方为一的颜色值 $a$。给定圈表后 $\sum x_\gamma^2$ 是染色和的条件二阶矩。染色和有[实无迹二次窗](../coloring/limit.md#给定颜色)的物理律，用[二荷盒和矩 (1)](../../large-charge/tensorhardy.md#结论)和 (2) 便有所有固定阶界。

写

$$
         C_{ij}=\mathbb E\sum_{\gamma\ne\lambda}
                     x_\gamma x_\lambda h_i^{\gamma\lambda}
                                             h_j^{\gamma\lambda}.
$$

先证明

$$
                        |C_{ij}|\lesssim b^2 K_{ij}.                 \tag{4}
$$

将每个 $x$ 展开，按[指定圈 (2)](../insert/sample.md#真空圈的大小)在两枚不同的圈上各开一个根，位置记作 $y,y'$。在[两点消去](../paint/contact.md#有限图结论)的单实色单位下，恰给外端为 $(y,y)$ 和 $(y',y')$ 的两条指定桥，测度乘 $N^2$。确实每个开根给 $N/2$ 乘两枚带 $\sqrt2$ 的磁腿。余图仍按实际剩余表抽取无色圈，故可保留每点的 $p_i$。在桥端就是标记点时同样适用，零步圈开根给零步桥。

这里说明两点消去的 (1) 仍适用于 $h$ 的额外输入 $p_i$。按该页[两点各须多一对](../paint/contact.md#两点各须多一对)先配内线，不读回线。若 $i$ 上两条桥各有一次接合且没有其余接合，插回该点回线时，每个新接合按已有使用次数插入一条桥或一枚圈，或以权 $\theta$ 新开一圈。这与[单点的插回](site.md#两个拆点共同给出的分拆)完全相同，只是起初有两枚不同编号。加上零步分割，故最终 $i$ 处的全表及两条桥的时间正是 $(p^\star,t,u)$。在给定内配对和外部资料后，这一步与 $j$ 处的插回和时间独立。于是中心标记因 $\mathbb E tu=1/[(\theta+2)(\theta+3)]$ 消去。反向亦然，余项只用标记的一致有界性，故同一证明给上界 $C_N K_{ij}$ 乘两桥同时访问 $i$ 的质量。对角直接用有界性。按[钉点不等式](../reconnect/pin.md#不读根点的配对)，该质量至多 $C_N H_2(i,y) H_2(i,y')$。乘 $v_yv_{y'}$ 求和得到 (4)。

## 远端只须另付一次相邻点之外的时间

对 $i\ne j$ 再给

$$
    \boxed{\qquad
          |C_{ij}|\lesssim_\eta
                H_6(i,j)^{1-\eta}
                  +[H_4(i,j)b]^{1-\eta},\qquad 0<\eta<1 .
            \qquad}                                                \tag{5}
$$

这次不先在圈上开根。拆开 $i,j$，记交线数为 $2k$，如[单点的两端分拆](site.md#两个拆点共同给出的分拆)。共同经过两点的圈数至多 $k$。故 $k\le1$ 无贡献，$k\ge3$ 时用绝对值上界 $C_N k^2 \max_\gamma x_\gamma^2$。由 (3)、Hölder 和[交线界 (2)](edge.md#拆点以后)，得 (5) 首项。

只剩 $k=2$ 且四条交线合为两枚不同圈的情形。给定两点外的配对和时间及交线内配对，两枚共同圈各在两端有一次接合。对其中任一枚，

$$
                x_\gamma=x_\gamma^0+a_\gamma^i+a_\gamma^j .
$$

$x_\gamma^0$ 来自它包含的交线在两点以外的时间，已知。$a_\gamma^i$ 来自该点插入的自返回线的时间及 $v_iT_i^\gamma$，是单独由 $i$ 端的插法和时间确定的量，$a_\gamma^j$ 同理。两端这些资料条件独立，各端全表均为上面的两编号律。故 $x_\gamma x_\lambda$ 展开后只留下 $a_\gamma^i a_\lambda^j+a_\gamma^j a_\lambda^i$，其它项在至少一端的中心标记平均为零。

以 $W_i$ 表全部只回 $i$ 而未到 $j$ 的回线在两点外的 $v$ 时间之和加 $v_i$，定义 $W_j$ 同理。余项绝对值至多 $C_N W_iW_j$。两者均有任意固定阶矩界，因回线数至多为该点边数，每根的时间不超过最终所属圈的时间，可用 (3)。下证

$$
            \mathbb E[\mathbf1_{\{k=2\}}W_i]
                           \lesssim H_4(i,j)b .                     \tag{6}
$$

先去掉 $v_i$，它本身至多 $1/m_R\lesssim b$，可直接用 (2) 号交线界。只把 $j$ 的配对和时间补齐，$i$ 仍拆开。四根交线在 $j$ 端合为两根到过 $j$ 的 $i$ 回线，且两根互异。按[单点插回](site.md#两个拆点共同给出的分拆)，它们在 $j$ 分得的两份时间和余量恰有参数 $(1,1,\theta)$ 的 Dirichlet 律，时间乘积的条件均值为 $1/[(\theta+2)(\theta+3)]$。$W_i-v_i$ 所用的回线与这两根不同，均不经过 $j$。因而在[异线时间式 (3)](transfer.md#回线逐根抽样)的左侧放三枚标记 $j,j,y$，最后一枚按 $v_y$ 求和，放开其它限制即得

$$
  \mathbb E[\mathbf1_{\{k=2\}}(W_i-v_i)]
              \lesssim\sum_{y\ne i}v_y A_i(j,j,j,j,y,y)
              \le H_4(i,j)H_i(v).
$$

最后一步仍是钉点同号比较。得 (6) 后，将 $\mathbf1_{\{k=2\}}W_iW_j$ 写成 $(\mathbf1_{\{k=2\}}W_i)^{1-\eta}$ 乘有任意固定矩的余因子，用 Hölder 即得 (5)。

## 合并

对距离至多 $\delta R$ 的点对，(4) 和 (2) 给归一平方至多 $C\delta^{3-2\rho}$。其余点用 $H_{2l}\le H_2^l$ 和 $H_2(i,j)\lesssim\delta^{-2\rho}b^2$。把 (5) 求和再除以 $Y_R^2$，得

$$
         C_\eta\left[
           \delta^{-6\rho(1-\eta)} b^{2-6\eta}
               +\delta^{-4\rho(1-\eta)} b^{1-5\eta}\right].
$$

取 $0<\eta<1/5$，因 $b\lesssim R^{-1}$，再取 $\delta=R^{-\xi}$，其中 $\xi>0$ 充分小，即得 (1)。

