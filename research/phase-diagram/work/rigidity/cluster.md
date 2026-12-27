# 一根横轴的真实符号簇与跨原点的桥

研究推导，待复核。沿用[一般远窗](probe.md)的有序紧区间 $J$ 和严格零场，固定沿 $T$ 的纯态 $\nu$，$Y$ 是单位横轴，$N\ge2$。令
$$
          r_i=|Y_i|,\qquad \sigma_i=\operatorname{sign}Y_i,
    \qquad s_i^\perp=s_i-Y_i Y,\qquad U=\tfrac12\sum_{j\sim0}s_0\cdot s_j.
$$
当 $r_i=0$ 符号任取。给定整张 $r$ 后，符号服从边强 $\beta r_i r_j$ 的零场 Ising 图，几乎处处唯一，由[每根横轴的符号唯一](../../../ising-to-o-n/work/continuity/resample.md#每根横轴的符号唯一)。记其自由 FK 律为 $\phi_r$。这是与其余坐标无关的真实条件律，因为给定所有 $s_i^\perp$ 后的规格相同。记 $C_{ij}=\{i\leftrightarrow j\}$，$p_{ij}(r)=\phi_r(C_{ij})$。$\mathbb P,\mathbb E$ 同时包括原自旋及普通符号开边 $\omega$。注意半径表取自有序点的真实态。

## 桥条件下的局部得分

把小写 $l$ 用作距离，$x=-l\mathbf e_1,y=l\mathbf e_1$。记
$$
 \begin{aligned}
   g(t)&=\frac{2t}{1-e^{-2\beta t}},\qquad g(0)=1/\beta,\\
   W&=\tfrac12\sum_{j\sim0}
             [s_0^\perp\cdot s_j^\perp-r_0r_j+g(r_0r_j)\omega_{0j}].
 \end{aligned}
$$
有固定 $\sigma>0$，一致于 $J$，
$$
 \boxed{\quad
  \partial_\beta\log\rho
     =2\pi l^3\big[\mathbb E(W\mid C_{xy})-\mathbb E W\big]
          +O(l^{-\sigma}).
       \quad}                                                       \tag{1}
$$
右侧只条件一次长连接，不读两端的半径。也可将条件桥再按 $f(r_x)h(r_y)$ 加权，其中 $f,h$ 是任意非负 Borel 函数，在单球先验下
$$
              \int |Y| f(|Y|)\,ds=\int |Y|h(|Y|)\,ds=1 .
$$
在这两次积分有限且等于一的约定下，误差常数对 $f,h$ 一致。因而允许端点轮换、收缩至任意小正半径甚至趋零。

逐表置
$$
       \widehat U(r)=\nu(U\mid r),\qquad
       B_l=\frac{1}{2\,\mathbb P(C_{xy})}\sum_{j\sim0}
         \mathbb E\big[g(r_0r_j)
                   \operatorname{Cov}_{\phi_r}(\omega_{0j},\mathbf1_{C_{xy}})\big].
$$
则还有单侧形式
$$
 \boxed{\quad
   \partial_\beta\log\rho
       =2\pi l^3\big[B_l+
                    \mathbb E(\widehat U\mid C_{xy})-\mathbb E\widehat U\big]
                         +O(l^{-\sigma}),\qquad B_l\ge0.
       \quad}                                                       \tag{2}
$$
故若有序分支有有限右端 $b$，任取内部 $u$ 有
$$
   \lim_{v\uparrow b}\liminf_{l\to\infty}
       \int_u^v l^3
               [\mathbb E\widehat U-\mathbb E(\widehat U\mid C_{xy})]_+\,d\beta
         =+\infty .                                                  \tag{3}
$$
同一条件也适用于上述任一固定非负端点加权，因为 (2) 中分子、分母均可加入此权。这里未证实该积分有限。与[整面预测](mirror.md)不同，本式的有利项由单份条件符号图给出，未控的局部得分可只读一根横轴的绝对值表。

## 归一化不损失小半径

写 $F=\sigma_0 f(r_0)$，$G$ 同理。对这种奇测试，先在原点作一次完整 Gibbs 更新，其局部条件均值在任意固定阶范数有一致上界。确实令 $b=\beta\sum_{j\sim0}s_j$，在单球积分里成对翻转 $Y$ 符号，指数因子在该轴换成 $\sinh(b_Y |Y|)$，它及关于 $b$ 的任何固定阶导数均至多 $C|Y|$。分母有一致正下界。故即使 $f$ 的普通先验积分很大，[一般远窗](probe.md#先验一阶范数足够)中的误差也只用带 $|Y|$ 的积分。以下先取有界 $f,h$，最后用递增截断。桥均值有有限极限，因为两端均不接触原点的星时，可先给定两端之外的自旋，在两端独立更新，刚给出的同一上界适用。

令 $k_f$ 是 $u_F(n)$ 在 $T$ 沿 $Y$ 大圆的导数。其余方向导数均为零，且
$$
                     c_J m\le k_f\le C_J m .                        \tag{4}
$$
为证明下界，取 $F$ 与一枚远处的 $Y_z$ 配对。给定全部横轴 $Y$ 的绝对值以后，符号二点非负。给定 $r_{i\ne0}$，令 $p(t)$ 为根半径设为 $t$ 时的 $p_{0z}$，取自由盒极限。对所有 $0<t\le1$，
$$
                         c t p(1)\le p(t)\le C t p(1).
$$
先在有限自由盒用 Ising 高温展开，星上至多六条边。分子根度为奇，至少有一条星边，每条新 $\tanh$ 权不超过原来的 $Ct$ 倍且不增。保留下界时要避免用多条 $t$ 因子。可将根直接积掉，改写为删根图中
$$
      \frac{\langle \sigma_z \sinh(t\sum_{j\sim0}\beta r_j\sigma_j)\rangle}
            {\langle \cosh(t\sum_{j\sim0}\beta r_j\sigma_j)\rangle}.
$$
分母在固定常数之间，分子下界保留一次项 $t\sum_j\beta r_j\langle\sigma_z\sigma_j\rangle$。任一高次奇项的符号矩至多为 $z$ 到所列各点二点之和，由 FK 中 $z$ 必与某个标签同簇得到。对同一个被连接的标签保留 $\beta r_j$，其余强度和有界，求和、取自由极限即得上述比较。给定其余半径时根半径相对单球先验的密度在两个正常数之间，源自原模型有限作用。故
$$
             c\nu(Y_0Y_z)\le \nu(FY_z)\le C\nu(Y_0Y_z).
$$
另一方面，按[一般远窗中的一次项分解](probe.md#两窗只留各自的一次项)而去掉 $D$，两处中心化窗的普通配对为
$$
       \nu(F_xG_y)=\frac{k_f k_h}{4\pi\rho |x-y|}+O(|x-y|^{-1-\sigma}).
                                                                    \tag{5}
$$
这里只需两点高阶平均。一次项之外的乘积以两份范数相乘给 $O_\epsilon(|x-y|^{-3/2+\epsilon})$，一次项用[横向核 (3)](harmonic.md#零场四阶的幂余量)。取另一枚读数为 $Y_z$ 就得 (4)。未加权的 $f=h=1$ 对应固定常数归一，(4)、(5) 同样适用。

## 得分和桥的联合读取

条件于 $r$ 的 Ising 符号二点就是 $p_{xy}$。自由 FK 极限可用递增耦合，自由盒中的连接事件向整图连接事件递增，因为有限连接总有一条有限路径。任意固定组符号矩同样用每簇偶标签的条件。对 $e=0j$ 还成立
$$
 \begin{aligned}
   &r_0r_j\operatorname{Cov}_{\rm Ising}
                  (\sigma_0\sigma_j,\sigma_x\sigma_y)\\
    &\hspace{15mm} =g(r_0r_j)
                       \operatorname{Cov}_{\phi_r}
                                      (\omega_{0j},\mathbf1_{C_{xy}}).
 \end{aligned}                                                       \tag{6}
$$
有限图里对单边逆温度求导，FK 权的得分在扣常数后正是 $g(r_0r_j)\omega_{0j}$。用上述耦合送极限，未对无限图的变温作交换。又给定符号开边前的自旋，$\omega_e$ 均值为 $(1-e^{-2\beta r_0r_j})\mathbf1_{\sigma_0=\sigma_j}$，故 $\mathbb E(W\mid r)=\widehat U$。于是
$$
     \operatorname{Cov}_\nu(U,F_xG_y)
          =\operatorname{Cov}_{\mathbb P}
                         (W,f(r_x)h(r_y)\mathbf1_{C_{xy}}).
                                                                    \tag{7}
$$
确实，一边的条件协方差由 (6) 给出，垂直于 $Y$ 的其它坐标给定 $r$ 后不影响该号图。两边条件均值部分相同。不能仅从给定自旋后的单边均值推出 (7)，因为长连接使用了同一张开边表。

按[纯态两窗 (2)](probe.md#结论)，(7) 的左侧为
$$
          \frac{k_f k_h\rho'}{16\pi^2\rho^2 l^4}
                                    +O(l^{-4-\sigma}).
$$
以 (5) 作分母，利用 (4) 即证 (1)。按 (6) 及 FK 正关联得 (2)。亦可在 $B_l$ 中只留两对端点分属两簇的情形。具体地 (6) 的右侧至少是 $r_0r_j$ 乘 $0,j$ 分属不同簇而 $x,y$ 各与其中一个相连的概率，两个顺序都取。因为给定 FK 后四号矩正好是两对分别相连或上述两簇事件，另有两个连接指标的非负协方差。最后按[退序时刚度消失](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/stiffness.md)在有序紧区间先积 (2) 再趋右端，得 (3)。
