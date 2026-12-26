# 得分允许按比例下降的热响应

研究推导，待复核。沿用[同源恢复](source.md#观测和试验)中的角坐标与允许不发分的记录。固定 $J=[t_0,T]$，$\gamma=1/T$。本页改变的是每个角的单角分配次数 $K$，角边分配次数 $M$ 只须预先取一个充分大的常数。所有下述常数一致于 $K\ge K_0$。所报符号在比较中保持一致。

## 结果

令 $t$ 为逆温度，物理键不变，另加 $a B_\Lambda$，$B$ 可为同向单点场或固定位移的平面试验边，$0\le a\le1$。给定实得分表 $0\le b_j\le K+M\deg_\Gamma j$，在有限图上对任一读数 $X_i$ 或 $F_{il}$（$i\ne l$）取其条件均值 $G(t,a,b)$。存在 $c,\zeta>0$ 使
$$
 \boxed{\qquad
   (\partial_t+\gamma a\partial_a)G
         \ \ge\ cG+\zeta\sum_j(1+b_j)\partial_{b_j}G,
                  \qquad \partial_{b_j}G\ge0 .
 \qquad}                                                            \tag{1}
$$
有限图可以是三维自由盒或周期盒，常数只用到分量数、逆温紧区间及物理键与试验键的度和行和上界。

所以 $\beta\le\theta$、$\delta=\theta-\beta$、$e^{\gamma\delta}a\le1$ 时，
$$
     \forall j,\quad 1+b'_j\ge e^{-\zeta\delta}(1+b_j)
 \quad\Longrightarrow\quad
       G(\theta,e^{\gamma\delta}a,b')\ge e^{c\delta}G(\beta,a,b).   \tag{2}
$$
取 $\log(1+b_j)$ 的线性插值即可。这里比较的是实际读数，较高逆温时允许得分变小，涉及原点的低尾并无完整的随机支配。

对[整格记录变温式 (8)](source.md#正场下的变温增益)可把 $d$ 换为下列更弱的量，且误差系数仍与 $K$ 无关，
$$
  \inf_{\text{平稳耦合}}
       \Pr\big\{\text{原点有符号不符，或至少一角不满足 (2)}\big\}.
                                                                         \tag{3}
$$
确实对满足要求处用 (2) 再对 $a$ 积分。在坏点处先任意改表使 (2) 成立。对比原表和改过的表时，从两份后验中同时删去触及坏点的物理项、试验项和角边分母，一处代价 $O(1)$。删完后坏点单角因子在增压中完全约掉，故不必按 $K$ 付费。该结论也适用于[实温代价式 (9)](source.md#真实热压强所付的代价)中的耦合项，原来的熵项仍按选定的 $K$ 使用。

## 单角回归

按[联合密度](toss.md#联合密度)积分相位，用 $\mu$ 表示剩余各角 $y$ 的条件律。记 $F(y)$ 为给定角度后读数在圆周模型中的均值，$G=\mu F$。固定角 $j$，写 $x=y_j$。下面证明存在 $d_0,c_0>0$，使
$$
  g(x)=\mu(F\mid y_j=x),\qquad
  \boxed{\quad g(z)-g(x)\ge c_0(z-x)g'(x)\ge0
                           \qquad(0<x<z\le d_0).\quad}              \tag{4}
$$
$d_0$ 只取在各角坐标的左端一小段。记 $\mu_x$ 为其余各角的条件律，$F_x$ 为相应的 $F$。删去只依赖 $x$ 的因子后，余下密度记为 $W_x$，$s_x=\partial_x\log W_x$。单角分配因子已经被删去，故 $|s_x|\le C$，与 $K$ 无关。对其它角 $l$，用[混合导数 (6)](toss.md#联合密度)可知 $\partial_l s_x\ge0$。还要用较强的逐点比较
$$
        \partial_l s_z\ge c_1\partial_l s_x,\qquad
        \partial_z F_z\ge c_1\partial_x F_x\qquad (0<x<z\le d_0).
                                                                         \tag{5}
$$

对 $s_x$ 的非圆周部分，角边上的混合导数为
$$
         tH_{jl}+\frac{M}{(1+x+y_l)^2}.
$$
预先把 $M$ 取大，使它在每条角边上有严格正的统一下界，且有有限上界。非角边上为零。

对圆周部分，把场也接到额外点。写 $C_e$ 为一条角差余弦，$Z$ 为圆周配分。$Z^2\operatorname{Cov}(C_e,C_f)$ 对所有非负圆周耦合有非负幂级数系数。为见此，用两份独立相位作余弦差的乘积，把两份相位写成 $\xi+\eta,\xi-\eta$，其中 $\xi,\eta$ 独立均匀。这个环面满同态保持均匀律。余弦之差变成两份正弦的乘积乘 $-2$，和变成两份余弦的乘积乘 $2$。把指数展开，每一项是实积分的平方乘非负数。$e,f$ 不必是图上已有的边。

从 $x$ 增到 $z$ 只加强圆周耦合，且相位配分比有统一上界，因涉及的总耦合有界。故每个上述协方差至少保留固定比例。记各圆周耦合为 $w_e$。对数配分的 $j,l$ 混合导数为
$$
 \sum_e \partial_{jl} w_e\,\langle C_e\rangle+
       \sum_{e,f}\partial_j w_e\,\partial_l w_f\,
                                      \operatorname{Cov}(C_e,C_f).
$$
每项非负。当 $j$ 是半径坐标时，$r_j'$ 在 $[0,d_0]$ 有正下界，各系数从 $x$ 到 $z$ 至少保留固定比例。其它坐标对应的这部分为零。类似地 $F_x$ 是非负半径乘积乘余弦均值，其导数展开只用这些非负量。于是 (5) 成立。

令 $R=d\mu_z/d\mu_x$，则 $R\ge c_2$，且
$$
      \partial_l R=R\int_x^z\partial_l s_v\,dv
                   \ \ge\ c_1c_2(z-x)\partial_l s_x .
$$
所以 $R-c_1c_2(z-x)s_x$ 逐角非降。由 $\mu_x$ 的正关联和 $F_x$ 非降，
$$
 \begin{aligned}
 g(z)-g(x)
      &=\mu_z(F_z-F_x)+\operatorname{Cov}_{\mu_x}(F_x,R)\\
      &\ge c_1c_2(z-x)\big[\mu_x(\partial_x F_x)+
                             \operatorname{Cov}_{\mu_x}(F_x,s_x)\big]
       = c_1c_2(z-x)g'(x).
 \end{aligned}
$$
同一微分式给整个区间上 $g'\ge0$。这证明 (4)，不需要比较两套基律下协方差本身的大小。

## 对数和线性的响应

令 $Y=y_j$，$b=b_j$。下面给出一致于 $K,b$ 的界
$$
 \boxed{\quad
 (1+b)\operatorname{Cov}_{\mu}(F,\log Y)
          \ \le CK\operatorname{Cov}_{\mu}(F,Y).
 \quad}                                                             \tag{6}
$$
$Y$ 在 $(0,A)$ 上的边缘密度正比于
$$
    w(x)=x^{b+d}(A-x)^m(1+x)^{-K}L(x),\qquad
    d,m\ge0,\qquad |(\log L)'|\le C .
$$
这由单角先验和前面的 $|s_x|$ 界得到。取 $R=\epsilon(1+b)/K$，$\epsilon$ 为充分小的固定数，使 $8R<d_0$。对 $0<x<8R$，
$$
  \frac{d\log(xw(x))}{d\log x}
     =1+b+d-\frac{mx}{A-x}-\frac{Kx}{1+x}+x(\log L)'
      \ \ge\ (1+b)/2 .
$$
于是对 $0<v<u\le8R$，用缩放积分得
$\Pr(Y\le v)/\Pr(Y\le u)\le(v/u)^{(1+b)/2}$。特别
$$
   \Pr(Y\ge2R)\ge1/2,\qquad
   \mathbb E[\log(u/Y)\mid Y\le u]\le2 .
$$
并有 $\mathbb E Y\le CR$，因为积分 $(xw(x))'$ 后右端边界值非负，故 $K\mathbb E[Y/(1+Y)]\le1+b+d+CA$。

对 $f(x)=x,\log x$ 定义
$$
  D_f(t)=\int_{v<t<u}\big(f(u)-f(v)\big)\,d\mu_Y(v)\,d\mu_Y(u).
$$
所求协方差为 $\int_0^A g'(t)D_f(t)\,dt$。若 $t\ge R/2$，有 $D_{\log}(t)\le (C/R)D_{\rm id}(t)$。确实 $v\ge R/4$ 时直接用导数界，$v<R/4$ 时将对数比在 $R/4$ 处分开。下段对 $v$ 作条件平均至多二，上段仍用导数界，而 $u-v\ge R/4$。

若 $t\le R$，记 $P(t)=\Pr(Y\le t)$，则
$$
     D_{\log}(t)\le C(1+\log(R/t))P(t),\qquad
     D_{\rm id}(t)\ge R P(t)/2 .
$$
第一条用 $\mathbb E Y\le CR$ 和下尾对数界，第二条限于 $u\ge2R$。为处理 $t<R/2$ 的额外对数，由 (4) 取 $z=R$ 得
$$
 g'(t)\le (C/R)(g(R)-g(t))
        \le (C'/R)(g(R)-g(R/2)).
$$
末步是把第一个微分不等式从 $t$ 积到 $R/2$。故
$$
  \int_0^{R/2}g'D_{\log}
       \le C\big(g(R)-g(R/2)\big)P(R/2)
       \le (C'/R)\int_{R/2}^R g'D_{\rm id}.
$$
两段合并即为 (6)。

## 温度导数

沿 $\dot a=\gamma a$ 变温，仍用 $u_j=e^{\rho t}y_j$。取 $K_0$ 足够大，使[联合密度 (6)](toss.md#联合密度)中由 $K$ 产生的正项只用一半即可支付所有负项。若 $L_t$ 为变换后未归一角密度的对数，则
$$
   \partial_{u_j}\dot L_t \ge c_3 K e^{-\rho t}.
$$
固定 $u$ 时，读数 $F$ 由[正场端点增益](source.md#正场下的变温增益)有 $\dot F\ge cF$。对变换后盒域积分求导，向外移动的上端面项非负。事实上对每个角，在其余角已积分后，端面条件均值是非降回归的右端极限，不小于整体均值。各上端密度有限，先验为零的面无贡献。内点导数可积，由显式先验幂和有界的其余光滑因子即得。用正关联，
$$
   (\partial_t+\gamma a\partial_a)G
     \ge cG+\operatorname{Cov}_{\mu}(F,\dot L_t)
     \ge cG+c_3K\sum_j\operatorname{Cov}_\mu(F,y_j).
$$
最后 $\partial_{b_j}G=\operatorname{Cov}_{\mu}(F,\log y_j)$，故 (6) 证明 (1)。

允许按比例下降仍然不提供两份实际记录的耦合。尤其不能将不同温度的各点记录先独立耦合，再把所得联合律当成整格记录律的耦合。
