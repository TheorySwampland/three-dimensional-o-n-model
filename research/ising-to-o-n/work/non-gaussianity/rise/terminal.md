# 以将要命中的真点为终点控制响应变差

**研究推导，待复核。** 三维零场最近邻单位球面，$N=3,4$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取同温周期热力学极限 $\pi$。$z=s^1+\mathrm i s^2$，$G(u,v)=\pi z_u\bar z_v$，$a_l=l^{-3}\sum_{Q_l}G(0,j)$。不要求 W。设
$$
            p=x_0=9/8,\qquad \lambda=3-x_0=15/8 ,
$$
$p,x_0$ 分别是 $r^3 b_r$ 与磁盒和的对数上指数。由[一行角桥 (1)](../fock/row.md#一条带窗腿的角表)，这里 $p=9/8$ 已足以给 $a_l=l^{-\lambda+o(1)}$。以下 $\lesssim_*$ 允许任给小幂 $R^\epsilon$，在固定倍数盒子内一致。

$w,f$ 为前后两枚非负体窗，支撑相距 $\gtrsim R$，总权均为 $\asymp 1/\sqrt{a_R}$，逐点至多 $C R^{-3}/\sqrt{a_R}$。取中间高度带 $J$，两窗和 $J$ 各有 $\gtrsim R$ 的高度间隔。令 $x\in Q=Q_{CR}$，$x_1\in J$。以下在到 $x$ 的**单臂** $\mu_{wx}$ 上估计当前普通二点
$$
             P_t=G_{q_t}(x,f),\qquad
             q_t=\mathbf1-T_{[0,t)} .
$$
$P_t$ 仍以原始格点 $x$ 作探针。臂是未归一[普通桥](../traceaxis/active.md#普通链的绝对时间)，$M_t$ 是运行到时刻 $t$ 为止的最高第一坐标。只计截至 $t$ 留在 $Q$ 的部分。

## 结论

记 $\mathcal J$ 为桥还活着且满足
$$
        h\le x_1-M_t<2h,\qquad L\le |I_t-x|_\infty<2L
$$
的上述时刻。$h,L$ 取二进整数，$1\le h\le L$。任取全臂事件 $E$，写 $\delta_t=\Pr_{wx}(E\mid\mathcal F_t)$，只给出到 $t$ 的真实步列及停留，当前停留只知已用部分。令 $G_*$ 为 $\mu_{wx}$ 的末图二点，另记
$$
       Y=\int d\mu_{wx}\int_{\mathcal J}
                  \delta_t\,G_*(I_t,f)\frac{dt}{q_t(I_t)^2} .
$$
则任给 $D>0$，
$$
  \boxed{\begin{aligned}
      Y&\lesssim_* a_R L^{9/8},\\
      \int_E d\mu_{wx}\int_{\mathcal J}|dP_t|
       &\lesssim_* a_R (L/h)^{11/16}
               \left(\frac{Y}{a_R L^{9/8}}\right)^{4/5}+R^{-D}.
       \end{aligned}}                                               \tag{1}
$$
可在每个有限图上先用右边的 $Y$，体积充分大即可。对固定 $R$ 只用有限个 $x,h,L$，估计常数不依赖事件。特别 $E$ 取全集，若按空带分档，位置距离和空带同阶时，每档只付任给小幂乘 $a_R$。两份 $\sqrt{a_R}$ 分别付初始标签 $w$ 和被测试的远腿 $f$。

## 先留下一条预报

取 $i=I_t$，$Q'=q_t$，设
$$
      B_i^{Q'}(x,f)=\langle z_i^2\bar z_x\bar z_f\rangle_{Q'}/2
$$
（各腿含实际半径）。设 $\int_{\mathcal A_i}$ 表读完一条 $\mu_{wi}$ 后，终切口满足 $\mathcal J$ 的限制。此处对前臂全程取终点，接回以后才是本次停留的内部切口。[两条路在同根接回](../stair/energy.md#应用到径向变化)和[双向导数 (1)](../traceaxis/slope.md#普通两点和一枚标记)给
$$
 \begin{aligned}
      Y&=\sum_i\int_{\mathcal A_i}
             \delta_t\,\frac{B_i^{Q'}(x,f)}{(Q'_i)^2}\,d\mu_{wi},\\
      \int_E d\mu_{wx}\int_{\mathcal J}|dP_t|
        &\le C\sum_i\int_{\mathcal A_i}
           \delta_t\,\frac{B_i^{Q'}(x,f)}{(Q'_i)^2}
                         G_{Q'}(i,x)\,d\mu_{wi}.
 \end{aligned}                                                      \tag{2}
$$
第一行用的是未读 $i\to x$ 的积分，末图还添一条 $i\to f$。给定前缀时两条路共表，其质量为 $B_i^{Q'}(x,f)$。这里 $\delta_t$ 不得换成给出 $G_*$ 后的新条件概率。

由[接回前臂 (3)](variation.md#接回前臂)及同号上界，每个 $i$ 在第一行的贡献至多为
$$
             C G(w,i) G(i,x)G(i,f)\lesssim_* a_R L^{-\lambda}.
$$
这里 $G(i,x)\lesssim_* L^{-\lambda}$ 用轴值上界及盒和，真窗 $f,w$ 的估计对 $i$ 落在窗内同样成立。求和即得 $Y$ 的界。

## 只平均桥的续路

在 $\mathcal A_i$ 内，用[空带的局部均值 (2)](../stair/local.md#设置和结论)于 $G_{Q'}(i,x)/Q'_i$。零面取在高度 $x_1-\lfloor h/2\rfloor$，有界 $h$ 时直接用真点。取 $x$ 周围半径 $c h$ 的均匀格点概率 $a$，$c$ 充分小，置 $F=c_1 a/\sqrt{a_h}$，使 $G(F,F)\le1$。这里用了[磁盒和及轴值比较](../../large-charge/tensorhardy.md#轴值与盒内和)。除去可付任意负幂的例外，
$$
          G_{Q'}(i,x)\lesssim_* \sqrt{a_h}\,G_{Q'}(i,F)+R^{-M}.
$$
($M$ 任给。) 例外及加性误差在 (2) 第二行合计仍只付 $R^{-D}$。确实给定 $i$ 外自旋，球面二阶谐波正交消掉单点方向密度展开的前两阶，故 $B_i^{Q'}(x,f)/(Q'_i)^2\lesssim\|f\|_1$，与[局部均值稿 (4)](../stair/local.md)相同。选 $M$ 足够大即可。此步不必对 $B$ 内的 $x$ 做平均。

如[两根探针的变差 (2)](variation.md#在终点窗添一枚公共角)，令
$$
    P_+(Q')=\langle z_i^3\bar z_x\bar z_f e^{6(z_F+\bar z_F)}\rangle_{Q'},
 \qquad
    P_-(Q')=\langle\bar z_i^3\bar z_x\bar z_f e^{6(z_F+\bar z_F)}\rangle_{Q'} .
$$
因 $G_{Q'}(i,F) B_i^{Q'}(x,f)
\lesssim (B_i^{Q'}(x,f))^{4/5}P_+(Q')^{1/6}P_-(Q')^{1/30}$，在 $i$ 和前臂上一起用 Hölder，(2) 第二行受控于
$$
        C_* \sqrt{a_h}\,Y^{4/5}Y_+^{1/6}Y_-^{1/30}+O(R^{-D}),
 \qquad
        Y_\pm=\sum_{i:\ L\le |i-x|_\infty<2L}
             \int \frac{P_\pm(Q')}{(Q'_i)^2}\,d\mu_{wi}.
$$
$Y_\pm$ 中都可放开历史与筛选。按[初图的配对价格](variation.md#初图只留到一枚窗的响应)，用
$$
        G(i,F)\lesssim_* L^{-\lambda}/\sqrt{a_h},\quad
        G(x,F)\lesssim\sqrt{a_h},\quad
        G(f,F)\lesssim \sqrt{a_R/a_h}
$$
得到
$$
          Y_+\lesssim_* a_R L^{3-2\lambda}a_h^{-1/2},
    \qquad
          Y_-\lesssim_* a_R L^{3-3\lambda}a_h^{-3/2}.
$$
事实上正三荷的两个伙伴 $x,f$ 各可接 $i$ 或场，负三荷的五枚标签都要接场。代入后，若先以 $Y$ 的上界计，所得为
$$
           C_* a_R L^{3-37\lambda/30}a_h^{11/30}
                      \lesssim_* a_R(L/h)^{11/16}
$$
因为 $8\lambda/5=3$。恢复 $Y$ 的实际值即为 (1)。

## 事件概率还能带到哪一档

记 $p_E=\Pr_{wx}(E)$。给定终窗在 $x$ 上方留出 $\gtrsim R$ 的空带，在 (1) 还有
$$
  \boxed{\qquad
        \frac{Y}{a_R L^{9/8}}\lesssim_*
        \min\{1,p_E(R/L)^{15/16}\}+R^{-D}.
        \qquad}                                                      \tag{3}
$$
因此与大尺度同阶的空带和位置档保留几乎 $p_E^{4/5}$。当 $L/R$ 很小时，(3) 可能只剩第一项。

事实上，$\delta_t$ 是值域在 $[0,1]$ 的鞅，可取通常增广的右连续版。由最大不等式，
$$
      \mathbb E_{wx}\sup_t\delta_t
           \le p_E(1+\log(1/p_E))\lesssim_*p_E+R^{-D'}
$$
其中 $D'$ 任给。设 $A$ 是处于 $\mathcal J$ 时可以访问的点集。它在 $Q_{2L}(x)$ 中且离 $f$ 的支撑至少 $cR$。逐点有
$$
                \int_{I_t=i}\frac{dt}{q_t(i)^2}
                          =\frac{T_i}{q_*(i)} .
$$
下证除去任给负幂的未归一质量，
$$
              \sum_{i\in A}T_i\frac{G_*(i,f)}{q_*(i)}
                              \lesssim_* L^{3/16}.                 \tag{4}
$$

对任一末表 $q$，在 $i\ne j$ 有
$$
          G_q(i,j)/q_i\le C\sum_{u\sim i}G_q(u,j) .
$$
直接对第一个停留和出步积分，出步后只在 $i$ 缩小平方半径，未归一二点分子不增，一星配分比有界，径向权的比也不超过一。
对固定邻步 $e$，用[两胞质量 (1)](../arrival/rectangle.md#结论)，第一侧时间权配 $i+e$ 的末图腿，第二侧用计数。仍有该页上界。具体在其 (4) 的分离位置高矩中，第一侧每个大胞的时间点 $i$ 接两根不同实色腿，第三色从 $i+e$ 出发。对每个真实配对按[保留搭档移步](../returnpath/offset.md#按指定配对移动一步)把第三腿移回，三根仍无相互自配。小胞一侧可以略去时间权，留下错开一格的固定单腿。故各个次数的分离上界不变。[两方向的分格](../arrival/rectangle.md#在两个方向分别排除集中)也无需变动，子胞的选取始终按 $i$。用边长 $c'L,c'R$ 的有界批胞分别覆盖两侧，$c'$ 充分小。第一侧指数 $3/16$，第二侧指数 $3-15/16$，抵掉 $f$ 的高度即给 (4)。左侧在例外上有多项式界。由 $G(w,x)\lesssim_*\sqrt{a_R}$，得到 $Y\lesssim_* \sqrt{a_R}\,p_E L^{3/16}+R^{-D'}$，证得 (3)。
