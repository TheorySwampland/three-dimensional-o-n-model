# 在一访和二访的平方和中隔离少量大似然桥

**研究推导，待复核。** 接[平移后的判别式](../duplicate/shift.md)。在可积二荷纪录、W 及无纯接触磁子列下，另要求
$$
             \sqrt\tau\,(1+\log(1/\tau))\,g_R/b_R=O(1) .             \tag{1}
$$
则[强场余图的端点对密度紧性](../overlap/density.md)适用于所有固定有限分量。这里 $\tau$ 为原主磁窗四阶亏损的平方根。证明对端点或标记取平方和时，只对少量异常桥使用普通磁单位的一般树和。在可丢去任意少量位置的意义下，得到强场横向二荷二阶矩的常数上界。条件 (1) 未从 W 推出。它在这里用于二荷本身的二阶矩，[二荷除以磁场强度的一阶预测](../blocktilt/pole.md)已无需 (1)。

## 设定

取[余图一访行](row.md#结论)的三维最近邻铁磁单位球面、偶周期磁化率端点 $\beta_*$ 与该温度偶周期热力学极限、W、可积纪录 $b_r\lesssim b_R(R/r)^\rho$，$1<\rho<3/2$。沿共同子列在每个 $R$ 取充分大的偶周期图。三、四分量已有更强的[振幅比较](../overlap/density.md#未筛选桥的短时间)，以下取 $N\ge4$ 以留三根空轴。沿用格盒 $D$ 的主窗 $U$，实坐标含 $\sqrt2$，单色二点为 $G_0$，记
$$
     g=g_R,\quad b=b_R,\quad a_i=G_0(i,U)\asymp\sqrt g,\quad
     \pi_i=U_i a_i\asymp R^{-3},\quad G_0(U,U)=1 .
$$
在第四根轴沿 $U$ 施加实场强度 $t\ge0$，$t^2\tau\le L$，$L$ 固定。场下的横向二点为 $G_t$，空平面复读数为 $z_i=s_i^1+\mathrm i s_i^2$。置
$$
 \begin{aligned}
    K_t(i,j)&=\langle z_i^2\bar z_j^2\rangle_t,\\
    B_t(j\mid i)&=\tfrac12\langle z_j z_U\bar z_i^2\rangle_t
                        =\int T_i\,d\mu^t_{jU},\\
    l_t(i,j)&=\int T_i T_j\,d\mu^t_{UU}.
 \end{aligned}
$$
桥按实际时间读，配分比保留纵向场，两端不接场源。以下所有位置二范数用 $\pi$ 或 $\pi\otimes\pi$，有限桥测度无需归一。

## 普通磁单位下允许任意点对测试

对任意 $C_0>0$，取一份确定集合 $A\subset D$，满足
$$
       \sup_{i\in A}\sum_{j\in A}\pi_j(G_t(i,j)/g)^2\le C_0^2 .      \tag{2}
$$
对 $h=U$ 或 $h=\delta_j/\sqrt g$ 且 $j\in A$，有任意整数 $m\ge1$ 的估计
$$
 \boxed{\quad
    \left\|\mathbf1_{A^m}\int\prod_{a=1}^m T_{i_a}\,d\mu^t_{Uh}
                           \right\|_{L^2(\pi^{\otimes m})}
                    \le (C g)^m m! .
       \quad}                                                       \tag{3}
$$
常数允许依赖 $C_0$。此式包括近点对、重复点及 $h$ 本身落在表中的情形。

说明[有限图电阻选角](../nullcone/forest.md#用同一根零向量切一对位置)怎样用于这条有一个任意真端的桥。由[单弱腿交错](../traceaxis/tilt.md#与普通源相同的交错)有 $G_t(i,U)\le a_i$，故 $G_t(U,h)\lesssim1$。对 $m$ 个给定位置编号连入根 $0$，用电导
$$
      W_{ac}=G_t(i_a,i_c)/g\quad (1\le a<c\le m),
        \qquad W_{0a}=1+G_t(h,i_a)/\sqrt g .
$$
取根势 $Z_0=0$，其余电势为中心实高斯，协方差是删根 Laplace 矩阵 $D_W$ 的逆。用前三根轴中的零向量
$$
       q(z)=(1+z^2,\ \mathrm i(1-z^2),\ 2\mathrm i z),\qquad
       q_\infty=(1,-\mathrm i,0) ,
$$
于是 $q(z)\cdot q(z')=2(z-z')^2$，$q_\infty\cdot q(z)=2$。对实际三轴向量 $X$ 记
$$
  H=q_\infty\cdot X_U+q(0)\cdot X_h+
                    g^{-1/2}\sum_a q(Z_a)\cdot X_{i_a}.
$$
对每份电势，$\langle e^H\rangle_t\le\exp(\langle H^2\rangle_t/2)$。确实沿 $H$ 的磁源可用[留三空轴的实根](../armmass/cycle.md#四圈比较)，三个空轴同时翻转使配分为偶函数，根参数非负，实源乘积逐项上界即得。第四轴的实场始终保留。由
$\sum_{a<c}W_{ac}\mathbb E(Z_a-Z_c)^2=m$，和式含根，得
$\mathbb E\langle H^2\rangle_t\le Cm$。这里 $X_h$ 的自收缩为零，故未假设真端本身有有界方差。

展开指数，保留两端各一枚腿及各编号两枚腿的单链配对。因全是空轴，链外实场配分正，所有项非负。按[同点切口](../nullcone/forest.md#用同一根零向量切一对位置)，若先从 $h$ 出发，标记次序为 $\beta$，其实际时间积分的质量 $M_\beta$ 在此项中乘
$$
             g^{-m} Z_{\beta(1)}^2
                    \prod_{\ell=2}^m
                (Z_{\beta(\ell)}-Z_{\beta(\ell-1)})^2
$$
及一个至少 $C^{-m}$ 的数值因子。只须选定每处的入腿和出腿。相同格点仍用独立编号，指定次序的积分按停留时间单纯形计。因此可同时保留所有次序，且 $\sum_\beta M_\beta$ 正是 (3) 内的时间矩。对加权和取对数再用 Jensen，[一条树的电阻积](../nullcone/tree.md#用零向量实现电阻)至少 $(\det D_W)^{-1}$，因为此处从根到最后一枚标记正是一棵树，末端 $q_\infty$ 不再多给一条电阻边。故逐表有
$$
            \sum_\beta M_\beta\le (C g)^m\det D_W .
$$
对 $\det D_W$ 展开生成树，按 $\pi$ 积每棵树的平方。由 (2)，从叶子向根每步只付常数，包括真端根边。树数至多 $(m+1)^m\le C^m m!$，三角不等式给 (3)。

因此对 $A$ 上任一非负表 $\varphi$ 和 $A^2$ 上任一非负表 $F$，只要各自的二范数至多一，
$$
 \begin{aligned}
 \left\|\sum_i\pi_i\varphi_i T_i\right\|_{L^p(\mu^t_{Uh})}
             &\le C p\,g ,\\
 \left\|\sum_{i,j}\pi_i\pi_j F_{ij} T_iT_j\right\|_{L^p(\mu^t_{UU})}
             &\le C p^2 g^2 \qquad (p=1,2,\ldots).
 \end{aligned}                                                      \tag{4}
$$
直接展开 $p$ 次，分别把 (3) 和 $\varphi^{\otimes p},F^{\otimes p}$ 作 Cauchy 即可。这里允许 $F$ 集中在很薄的点对集上。

## 零场与异常桥

在零场用[无纯接触磁子列下的比较](../continuation/scales/interval.md#全部半径上的二荷比较)，对任意 $\beta>0$，
$$
  G_0(i,j)\asymp g_r,\quad b_r/g_r\lesssim_\beta (R/r)^\beta b/g,
       \qquad r=R\wedge(1\vee|i-j|_\infty).
$$
由[近远端三点界的主窗求和](../duplicate/shift.md#主窗的例外点对)，
$B_0(j\mid i)\lesssim\sqrt g\, b_r$，$K_0(i,j)\lesssim b_r^2$。还有
$$
        l_0(i,j)\lesssim b_r^2 g/g_r .
$$
用[两组相反荷中先固定两枚腿](../continuation/scales/groups.md#先固定两枚腿)的证明即可。具体固定 $z_i/\sqrt{g_r}$ 和 $\bar z_j/\sqrt{g_r}$，常数项有固定正底。取四枚可选腿
$$
   \sqrt{g_r}\,z_i/b_r,\quad
   \sqrt{g_r}\,\bar z_j/b_r,\quad
   \sqrt{g_r/g}\,A_U,\quad \sqrt{g_r/g}\,A_U,
        \qquad A_U=X_U^1+\mathrm i X_U^3.
$$
二次系数中加入两枚真点用 $K_0$，加入真点和一枚窗用 $B_0$，加入两枚窗用 $G_0(i,U)G_0(j,U)\lesssim g$。最后一项因 $A_U$ 不自配，先换成同号两窗，再用同号导数比较。于是二次系数有界，四次系数由实根同样有界。它为 $g_r l_0(i,j)/(g b_r^2)$ 的固定倍数，见[三空轴展开 (4)](../duplicate/field.md#两处位置)。这也允许 $i=j$。取 $\rho+\beta<3/2$，按距离求和得到
$$
       \|B_0\|_2\lesssim\sqrt g\,b,\qquad \|l_0\|_2\lesssim b^2 .      \tag{5}
$$

令 $R_t$ 为在初图读完一条单桥后，余图的磁源配分比除以初图同一配分比。于是 $d\mu^t=R_t\,d\mu^0$，不论选什么端点窗。[两场亲和度 (2)](../plateau/affinity.md#两个实场)给
$$
       \mu^t_{UU}\{R_t>4\}
            \le4\int(\sqrt{R_t}-1)^2\,d\mu^0_{UU}\lesssim_L\tau .    \tag{6}
$$
给定任意小的 $\epsilon>0$，可选 $C_0$ 及集合 $A$ 使
$$
  \pi(D\setminus A)<\epsilon,\qquad
  \text{(2) 成立},\qquad
  \sup_{j\in A}\mu^t_{U,\delta_j/\sqrt g}\{R_t>4\}\le C_0\tau .
$$
确实由[强场普通核平方界](../harmonic/strong.md#大矩阵元的行集合)有 $\|G_t/g\|_2\lesssim1$，而后一份异常质量按 $\pi_j$ 的平均由 (6) 控制。两者各作一次 Markov。$A$ 依赖 $t$，不读取旧桥。

在 $R_t\le4$ 的部分，$B_t,l_t$ 由零场量的四倍控制。在其余部分取 $p=\lceil2+\log(1/\tau)\rceil$，先对 (4) 用 Hölder，再对测试取上确界。单标记时固定 $j\in A$，真端用 $\delta_j/\sqrt g$，逐行估计以后再按 $\pi_j$ 对行求平方和。由 (5)、(6) 得
$$
 \boxed{\begin{aligned}
   \|\mathbf1_{A^2}B_t\|_2&\lesssim_{\epsilon,L}
                 \sqrt g\,(b+\tau p\,g),\\
   \|\mathbf1_{A^2}l_t\|_2&\lesssim_{\epsilon,L}
                 b^2+\tau p^2 g^2 .
 \end{aligned}}                                                     \tag{7}
$$
异常质量的幂为 $1-1/p$，故可以保留 $\tau$ 而只多付对数。这里及下文的有限图均可选得使所用的初图零场有限位置读数同时有上述上界。

## 恢复端点密度

假设 (1)。由 (7) 及[留一根单腿的平移式 (8)、(9)](../duplicate/shift.md#主窗的例外点对)，
$$
               \sum_{i,j\in A}\pi_i\pi_j K_t(i,j)\lesssim_{\epsilon,L} b^2 .
                                                                    \tag{8}
$$
确实在该文 $S_{ij}\le1/2$ 上，(7) 正好控制所需的前两份平方和，普通二点的平方和已有界。例外点对由该文 (9) 支付。只在这里和 (5) 用无纯接触的假设。

恢复[旧桥律](../overlap/density.md#结论及压力推论) $\mathcal B_s$，$t^2=s/\tau$，$\gamma^a,r^a$ 为余图上新端点联合概率及边缘。则每个正紧区间 $J$ 有
$$
    \boxed{\quad
        \lim_{M\to\infty}\limsup_R\sup_{s\in J}
           \mathbb E_{\mathcal B_s}
                   \gamma^a\{\gamma^a>M r^a\otimes r^a\}=0 .
    \quad}                                                         \tag{9}
$$
取实际时间速率 $v_i=\mathbf1_A(i)/(R^3 b)$，(8) 给对应的余图二荷二阶矩的期望有界，因为两根空轴的平均读数正是 $K_t$。还须控制减去这些位置以后的短时间概率。初图和强场单桥在集合 $D\setminus A$ 中的时间平均除以 $R^3 b$ 后均至多 $C\epsilon$，由逐点 $b_i(0)\lesssim b$ 及同号交错 $b_i(t)\le b_i(0)$。所以按[内支钟的短时间估计](append.md#端点落在小集合上的概率)，先用盒内一枚光滑钟 $0\le w\le1$ 及 $\lambda$ 使 $S_w\le 2/\lambda$ 的平均概率任意小，再取 $\epsilon$ 使 $C\lambda\epsilon$ 足够小，即可将 $w$ 换成 $\mathbf1_A$。余图归一与未归一之间的误差至多 $\mathbb E|V_a-1|=o(1)$。最后使用[任意图的一访矩阵 (2)](../overlap/density.md#任意有限图的一访问法)，固定 $\epsilon,\lambda$ 时尾项至多 $C_{\epsilon,L}\lambda/\sqrt M$，令 $M$ 充分大得到 (9)。

因此 (1) 与无纯接触条件下，[打乱伙伴](../continuation/link/shuffle.md#只有两种伙伴分布就足够)所用的密度条件已有证明。在[独立追加](append.md)后只需另查端点转移的分割。这里没有证明余图二荷二阶矩在整个盒上有界，(8) 的常数可随 $\epsilon\downarrow0$ 发散。
