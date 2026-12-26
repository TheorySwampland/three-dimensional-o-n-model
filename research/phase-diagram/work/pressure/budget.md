# 真实最近邻响应的负部与两类重入

**研究推导，待复核。** 沿用[长短键判据](../response/criterion.md)的三维最近邻单位球面、$P_\beta(h)=p(\beta,h)-p(\beta,0)$、$M_\beta(h)=\partial_h P_\beta(h)$ 及 $Y,U_\tau,V$。$N\ge2$ 固定，温区紧含于 $(0,\infty)$。记
$$
      e_\beta(h)=\partial_\beta p(\beta,h),\qquad e(\beta)=e_\beta(0),
      \qquad 3d(\beta,h)=e_\beta(h)-e(\beta),\qquad
      \overline V(\beta,h)=\frac{[-d(\beta,h)]_+}{P_\beta(h)}.
$$
这里 $\overline V$ 保留 $Y\le0$ 时的贡献，$V\le\overline V$。在 $m=m_*=0$ 的整段上，充分小的场有 $Y>0$，故两者相同。温度积分一律用逆温度。

## 先用对数尺度排除重入

下面给出三个可分开检验的条件。每个 $I$ 为非退化正紧区间，全部上极限、下极限取 $h\downarrow0$。

* 若对每个 $I$ 都有
  $$
       \liminf \frac{\int_{I\cap\{m>0\}}\overline V(\beta,h)\,d\beta}
                        {\log(1/h)} < \frac7{405},                 \tag{1}
  $$
  则有序集没有有限右端。这里不限制未磁化点上的负响应。
* 对 $b\in(\beta_*,\beta_c)$，若
  $$
      \liminf\frac{\int_{\beta_*}^b V(\beta,h)\,d\beta}
                         {\log(1/h)} <\frac2{11},                   \tag{2}
  $$
  则 $[\beta_*,b]\subset\mathcal D_N$。这一步与 (1) 无关。
* 设 $[\beta_*,b]\subset\mathcal D_N$ 且 $b<\beta_c$。令 $1\le\tau<9/8$，$q=1+\tau/3$，$\epsilon=2-16q/11>0$。则有
  $$
       \boxed{\qquad
          \int_{\beta_*}^b U_\tau(\beta,h)\,d\beta
               \le C h^\epsilon\left(1+\int_{\beta_*}^b
                                        V(\beta,h)\,d\beta\right).
                 \qquad}                                          \tag{3}
  $$
  相比[原判据 (2)](../response/criterion.md#若两阈值分离)，负部只需一次幂。因而在 (2) 的同一列场上，若 $h^{-\epsilon}\int_{\beta_*}^b U_\tau/\log(1/h)$ 无界，就排除了这段阈值差。若单独知道 $\mathcal D_N$ 包含这段，则 (3) 允许更大的负部。

以上三项合用时，(2) 和相应的正部条件只需对假设 $\beta_*<\beta_c$ 时某一个 $\beta_*<b<\beta_c$ 验证。没有预设发散集连通。

证明用任一 $a<c$ 上的不等式
$$
              3\int_a^c \overline V(\beta,h)\,d\beta
                   \ge \log\frac{P_a(h)}{P_c(h)} .                  \tag{4}
$$
若 $a$ 是某有序分支内点，$c$ 是其有限右端，取 $P_a(h)\ge h m(a)$，$P_c(h)\le C_\alpha h^{1+\alpha}$。对全部 $N\ge3$，[两种稀疏记录给出的终点估计 (2)](../anisotropy/combine.md)允许任意 $0<\alpha<7/135$。这里使用各向同性场曲线，所引结果在这一条件下已包含三分量。因此 (4) 除以 $\log(1/h)$ 后取下极限，至少给 $\alpha/3$，再取上确界即得 $7/405$。$N=2$ 由 Ginibre 直接有 $\overline V=0$，并已有磁化不减。分类与连续性只用于确定分支端点磁化为零，见[平移不变态与磁化](https://hexagonmath.org/pdf/2612.07648v1#page=1)。

在 $N\ge3$，(1) 中还可只检查一个场带。固定 $0<\theta_1<\theta_2<7/135$，将积分限制在
$$
                   h^{1+\theta_2}\le P_\beta(h)\le h^{1+\theta_1}
$$
并把右侧常数换成 $(\theta_2-\theta_1)/3$ 即可。确实将 (4) 中 $\log P$ 截断到该带，起点高于上端，终点低于下端。此带内还有一致的
$$
      \tfrac14 (P_\beta(h)/h)^2\le m(\beta)\le P_\beta(h)/h .
$$
事实上若二次谐波 $A_\beta^{(2)}(h)>16m(\beta)^2$，取 $\theta_2<\alpha<7/135$，由[终点估计 (1)](../anisotropy/combine.md)和 $A_\beta^{(2)}(h)\ge M_\beta(h)^4$ 得 $M_\beta(h)\le C_\alpha h^\alpha$，与 $M_\beta(h)\ge h^{\theta_2}$ 矛盾。故 $M_\beta(h)^4\le16m(\beta)^2$，即有下界。若进一步取 $\theta_2<1/23$，由[一致磁化误差](../anisotropy/oblique.md)可加强为 $m(\beta)\sim P_\beta(h)/h$。这里仍须保留 $\overline V$，未假设有序分支靠近端点时的 $Y$ 一致为正。

若 $a\in\mathcal D_N$，$c>a$ 且 $S(c)<\infty$，则[弱场下界](../disorder/average.md)及零场商给 $P_a(h)\ge c_0 h^{16/11}$，$P_c(h)\le S(c) h^2/2$。于是 (4) 至少给 $(6/11)\log(1/h)-O(1)$，在未磁化区间即得 (2)。更一般地，若 $(\beta_*,b)$ 内有 $k$ 个不同的可和分支，从各分支左端到其中一点分别应用此式再相加，(2) 左边至少为 $2k/11$，允许 $k$ 任意大。同样，(1) 的代价也能对不同有序分支分别累加。

最后在 (3) 所说的区间上，$Y\ge M^2/2\ge P^2/(2h^2)$ 且 $P\ge c_0 h^{16/11}$ 处处成立。故
$$
 \begin{aligned}
     \int_{\beta_*}^b U_\tau
      &\le 2h^2\int_{\beta_*}^b \frac{[d]_+}{P^{q+1}}\\
      &=2h^2\left(\frac{P_{\beta_*}^{-q}-P_b^{-q}}{3q}
                         +\int_{\beta_*}^b P^{-q}V\right),
 \end{aligned}
$$
得到 (3)。若以后将发散点弱场增压下界改为 $c h^\lambda$，则 (2) 的常数改为 $(2-\lambda)/3$，(3) 的 $\epsilon$ 改为 $2-\lambda q$。

## 温度窗内实际负部的上界

以下是无条件估计。仍写 $\mu=p''$ 为零场压强的二阶导数测度。对任意 $a<b$，
$$
  \boxed{\qquad
        \int_a^b\frac{9d(\beta,h)^2}{P_\beta(h)}\,d\beta
          \le\frac2h\int_0^h [e_b(u)-e_a(u)]\,du .
         \qquad}                                                   \tag{5}
$$
特别 $\sqrt{P_\beta(h)}$ 的温度导数在整个紧区间上有与场无关的平方积分上界。对任意可测 $B\subset [a,b]$，
$$
      \int_B\overline V\le \frac13
          \left(\int_B\frac{d\beta}{P_\beta(h)}\right)^{1/2}
          \left(\frac2h\int_0^h [e_b(u)-e_a(u)]\,du\right)^{1/2}.    \tag{6}
$$
证明在偶周期盒内作协方差 Cauchy，再沿场作积分 Cauchy，
$$
    9d^2\le M_\beta(h)\int_0^h \partial_\beta^2 p(\beta,u)\,du .
$$
因 $M_\beta(h)/h$ 不增，$h M_\beta(h)\le2P_\beta(h)$。对 $\beta$ 积分后由正场唯一及零场平移不变态键能唯一取极限，右侧支配收敛、左侧可用 Fatou，得 (5)。

另有只付逆温度向左一侧的估计。置 $A_\beta(h)=hM_\beta(h)-P_\beta(h)\in[0,P_\beta(h)]$。对任意 $u>0$，$\beta-u>0$，
$$
       3[-d(\beta,h)]_+
          \le \frac{A_\beta(h)+p(\beta-u)-p(\beta)+u e(\beta)}u.     \tag{7}
$$
这是把 $(\beta,h)$ 处压强支撑面用于 $(\beta-u,0)$。向右同理可控制正部。更直接地，对长度 $r>0$ 的区间 $[a,a+r]$，记
$$
        B=3r[-d(a,h)]_++p(a+r)-p(a)-r e(a).
$$
只要 $B<P_a(h)$，就有
$$
       3\int_a^{a+r}\overline V
                        \le -\log(1-B/P_a(h)).                     \tag{8}
$$
事实上 $e_x(h)$ 随 $x$ 不减，故 $3[-d(x,h)]_+\le 3[-d(a,h)]_++e(x)-e(a)$。把这个上界从 $a$ 积到 $x$ 所得的 $B(x)$ 在右端等于 $B$，且 $P_x(h)\ge P_a(h)-B(x)$。对 $B'(x)/(P_a(h)-B(x))$ 积分即可。若起点响应非负，(8) 只需向右的零场压强余项。

## 固定发散点附近

令 $a\in\mathcal D_N$，$K_R=\mu([a-2R,a+2R])$，$0<r\le R$，$R$ 小到该区间仍在正温区。则
$$
     rK_R\le c P_a(h)
       \quad\Longrightarrow\quad
       \inf_{|x-a|\le r}P_x(h)\ge c'P_a(h),\qquad
       \int_{a-r}^{a+r}\overline V
                         \le C\left(\frac rR+\frac{rK_R}{P_a(h)}\right).
                                                                    \tag{9}
$$
第一项是[联合凸性 (3)](fold.md#一次跨越)，取两侧权重各半，而 $P_x(2h)\le4P_x(h)$。第二项在每个 $x$ 用 (7) 取 $u=R$，除以 $P_x(h)$ 后积分即得。这里特意把用来估斜率的外半径 $R$ 与实际温度窗半径 $r$ 分开。

若
$$
       D_a=1+\sup_{0<u\le u_0}
                 \frac{\mu([a-u,a+u])}{2u}<\infty ,
$$
取 $R=c\sqrt{P_a(h)/D_a}$，对 $r\le R$ 有 $\int_{a-r}^{a+r}\overline V\le C r/R$。由 $P_a(h)\ge c_0 h^{16/11}$，特别在半径 $c_a h^{8/11}$ 的温度窗中负部积分一致有界。这一条件与局部二阶差商有界等价，因为 $u\mu([a-u,a+u])\le Q(a,2u)\le 2u\mu([a-2u,a+2u])$。

还有如下对异常点的限制。固定 $0<\eta<1$，令 $\gamma=16/[11(1+\eta)]$。除去 Hausdorff 维数至多 $\eta$ 的点集，对所有 $a\in\mathcal D_N$ 和任何常数 $A>0$，
$$
                   \lim_{h\downarrow0}
                       \int_{a-Ah^\gamma}^{a+Ah^\gamma}
                                      \overline V(\beta,h)\,d\beta=0 . \tag{10}
$$
事实上 $\limsup_{R\downarrow0}K_R/R^\eta>0$ 的点按正阈值分为可数集族。对每个阈值，用任意小半径的相应区间覆盖并取不交子族，五倍放大后仍覆盖，原半径的 $\eta$ 次幂和由总质量除以阈值控制。因此异常集维数至多 $\eta$。在其余点，取 $r=A h^\gamma$，$R=B h^\gamma$，$B>A$ 固定。(9) 的第二项为 $o(1)$，最后送 $B\to\infty$。特别在 $\eta=5/11$，结论适用于半径为任意固定倍 $h$ 的窗。未证明 $\beta_*$ 不在异常集内。

## 平均场新增键的可变场

取[沿一条坐标轴增键](../range/line.md)所用的
$$
      \Gamma_\beta(t)=\sup_{u\ge0}\big(P_\beta(u)-u^2/(2t)\big),
           \qquad h_{\beta,t}=t M_\beta(h_{\beta,t}),
$$
其中 $h_{\beta,t}$ 取正解，无正解取零，$t>0$。则
$$
  \boxed{\qquad
    \int_a^b \frac{9d(\beta,h_{\beta,t})^2}{P_\beta(h_{\beta,t})}\,d\beta
       \le \frac1t\int_0^t
          [e_b(h_{b,u})-e_a(h_{a,u})]\,du .
          \qquad}                                                  \tag{11}
$$
分母为零时取被积函数为零。这里场随温度变化，(11) 由同一个新增键强度给出。

说明一般的凸性估计。设 $F(x,t)$ 在温度和非负增量两变量联合凸，对第二个变量不减，两个偏导连续，则
$$
  \int_a^b\frac{|F_x(x,t)-F_x(x,0)|^2}{t F_t(x,t)}\,dx
       \le\frac1t\int_0^t[F_x(b,u)-F_x(a,u)]\,du.                   \tag{12}
$$
这只须先在 $0<v<t$ 间积分 Hessian 的二阶子式，得到差的平方至多 $(F_t(x,t)-F_t(x,v))\int_v^t F_{xx}(x,u)\,du$。不具二阶光滑性时先卷积光滑化，取 $t$ 为内部点，退去卷积再令 $v\downarrow0$，左侧用 Fatou，零分母取零。

令 $F=p+\Gamma$。可写为
$$
       F(\beta,t)=\sup_{0\le m\le1}
            \left\{\inf_{u\ge0}(p(\beta,u)-mu)+t m^2/2\right\}.
$$
这是先把 $p$ 按场的支撑线展开再极大化。内层下确界对 $\beta$ 凸，因为 $p(\beta,u)-mu$ 联合凸。所以 $F$ 联合凸。由[平均场极大点](../anisotropy/range.md)，$F_t=M_\beta(h_{\beta,t})^2/2$，在无正解处取零，$F_\beta=e_\beta(h_{\beta,t})$。极大点唯一、局部有界，故连续，两个偏导在 $t>0$ 连续，$F_\beta$ 在 $t\downarrow0$ 连续。由 $tF_t=h_{\beta,t}M_\beta(h_{\beta,t})/2\le P_\beta(h_{\beta,t})$，(12) 给 (11)。

对[格段周期图](../range/line.md#两种图)在有限偶周期盒上，$F$ 换成真实每点压强，$F_\beta$ 换成原近邻点积和除以体积，$F_t$ 换成新增作用除以 $t$ 和体积，(12) 原样成立。$F_t\ge0$ 由正配对展开。这里无须把无限体积、增键极限和温度导数交换。

(5) 和 (11) 控制的是带权平方积分。在发散集上只代入现有的弱场幂次，(6) 在固定温度区间内仍可能支付 $h^{-8/11}$，没有达到 (2) 所要求的对数尺度。(9)–(10) 使用了缩小的温度窗，尚不能把全部窗的负部积分相加后仍保持有界。
