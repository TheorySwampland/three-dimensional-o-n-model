# 在一个后段保留末步首达，自洽估计共同终点

**研究推导，待复核。** 固定 $N=3,4$。在[首达的定量证明](../response/bridge.md)中，负响应处把两条独立路径都切开后，仍可在一条的后段保留全部末步首达条件。把普通桥的一次矩按切口反向求和，则右边出现待估的末步首达质量。由此把原来的 $1+1/225$ 改进为
$$
       \boxed{\qquad x=\limsup_{R\to\infty}\log_R X_R
                         >1+\frac3{625} .\qquad}                     \tag{1}
$$
这里没有假定四点 Wick 公式。这个界控制普通盒和的上增长指数，未得二荷的相同结论。

## 设定与沿用的输入

取[周期磁化率端点和态](../energy/README.md#模型和极限)的三维零场最近邻单位球面铁磁模型。不预设自发磁化阈值。令 $z=s^1+\mathrm i s^2$，$G(i,j)=\nu(z_i\bar z_j)$，$Q_R=[-R,R]^3\cap\mathbb Z^3$，$X_R=\sum_{Q_R}G(0,i)$，$a^2=X_R/R^3$。距离取最大模。反设 (1) 不成立，设
$$
       e>3/625,\qquad \lambda=2-e,\qquad A=R^{1+e}.
$$
$e$ 与 $3/625$ 充分接近，则 $R^3 a^2\lesssim A$，$G(i,j)\lesssim(1+|i-j|)^{-\lambda}$。写 $\lesssim_*$ 允许任意小的 $R$ 正幂损失。每个 $R$ 先取充分大的偶周期体积，最后取热力学上、下极限。

用[首达的窗与目标层](../response/bridge.md#假设和桥的质量)，沿无穷多次二荷宽纪录，负侧起窗 $w$、正侧终窗 $f$ 都是固定小盒内的均匀概率窗除以 $a$。令 $\mathcal C=Q_{C_1R}$ 为留路盒，$\mathcal D=\mathcal C\cap\{|y_1|\le R/4\}$ 为目标集。$\mu_{uv}$ 表未归一的实际时间普通桥，质量 $G(u,v)$。对 $y\in\mathcal D$，$E_y$ 要求整路留在 $\mathcal C$ 且末步才首次到达 $y$ 所在高度。置
$$
              b_y=\mu_{wy}(E_y),\qquad S=\sum_{y\in\mathcal D} b_y^2.
$$
这里点下标 $b_y$ 有别于轴向二荷的平方根。

先记下所引证明中仍成立的下界。取 $\tau=31/200$，$\theta=(2\lambda-2)/(6\lambda/5)$。因
$$
              (11\lambda/5-3)\theta-1>\tau ,
$$
在[留出一段路](../response/bridge.md#留出一段路后的四阶矩)中取 $m=\lceil C_2 R^{e/\tau}\rceil=o(R)$，得到
$$
       S\gtrsim R^{\,1-e(5/3+(8+4e)/(3\tau))}.                     \tag{2}
$$
只须上述严格不等式使游程求和可用。这里和下文均检查参数改变所影响的指数。

## 保留事件的后段核

按[两路公共点前的分解](../response/bridge.md#两条路在首次公共点以前)，在两份 $w\to y$ 的独立 $E_y$ 路径上，读到第一对公共点之前。未相交前缀在时刻 $t,s$ 的位置 $i,j$ 对应的负响应是 $V=(-\partial_i\partial_j\log H(q))_+$，$H$ 为方向配分乘径向幂，$q$ 是扣除两前缀占时的平方半径。若左下矩形上的累计负响应直到第一对公共点仍至多一，取公共点至 $y$ 的截断距离 $R^{1/5}$。所引证明给此部分
$$
           \lesssim_* A R^{(3-2\lambda)/5}+R^{4/5+e}.               \tag{3}
$$
余下路径以累计尚不超过一处的 $V\,dt\,ds$ 计费，其总积分至少为一。

同该文将 $1+|i-y|,1+|j-y|,|i-j|$ 分入二进档 $d,D,\ell$，对称后 $d\le D$。写 $E(i,j)$ 为对应前两档的候选 $y$ 集。用 $\mathcal E$ 表对 $\mathcal C$ 内满足第三档的 $i,j$ 求和，并对两条独立的完整前臂 $P,P'$ 按 $\mu_{wi}\otimes\mu_{wj}$ 积分。设 $p,p'$ 分别是两前臂各自留下的余表，令
$$
 C_i(y;P)=\frac{1}{p_i}
    \int\mathbf1_{\{P\circ B\in E_y\}}\,d\mu^p_{iy}(B),\qquad
 c_j(y;P')=\frac{G_{p'}(j,y)}{p'_j},\qquad
 \widetilde M=\sum_{y\in E(i,j)} C_i(y;P)c_j(y;P').
$$
$P\circ B$ 把前臂的末次停留和后臂的首次停留相加。只要求第一路保留末步条件。沿用[负响应权的定义](../response/bridge.md#先求和终点再保留最高层)，取 $W=p_i p'_j V$ 在两前缀留盒、不交、左下矩形所付负响应至多一、且存在候选终点高度不低于两前缀最高层时，别处为零。原证明两条后段都放开的上界 $\mathcal E(WM)$ 现可用 $\mathcal E(W\widetilde M)$ 替换。对于第二条只保留了存在高度条件，放开其它条件给上界。若放开第一路后段则恰恢复原 $M$。

改进为
$$
        \boxed{\qquad
          \mathcal E\widetilde M
              \lesssim_* A\ell^3 d^{1+e}D^{-\lambda}
                         \left(\frac S A\right)^{1/2}
                     +O_K(R^{-K}) .
             \qquad}                                                 \tag{4}
$$
这里 $K$ 可任意大。第二路由[单桥一次矩](../beyond/thin.md#单桥上的两个矩)有 $\int c_j(y;P')d\mu_{wj}\lesssim aD^{-\lambda}$，给定 $i,y$ 有 $O(\ell^3)$ 个 $j$。对第一路先求和 $i$，实际时间切口恰给
$$
   \sum_{d\le1+|i-y|<2d}\int C_i(y;P)d\mu_{wi}(P)
      =\int\mathbf1_{E_y}
          \int_{d\le1+|I_t-y|<2d}\frac{dt}{p_t(I_t)}\,d\mu_{wy},
                                                                    \tag{5}
$$
$p_t$ 是整路读到 $t$ 的余表，$I_t$ 是当前位置。确实停留分成两段的变量代换给单位 Jacobian。保留末步事件即使在最后一次停留内切开也成立。

对 (5) 求和 $y$。所用未筛选的参照测度是 $\sum_{y\in\mathcal D}\mu_{wy}/(R^3a)$，它就是取终窗为 $\mathbf1_{\mathcal D}/(R^3 a)$ 的普通桥。由[局部占时的高矩](../response/bridge.md#两条路在首次公共点以前)式 (5) 的证明，对任意 $\zeta>0$，除任意负幂质量外，任意上述 $y$ 周围的 $2d$ 盒内占时至多 $C R^\zeta d^{1+e}$。此处终窗也满足支撑和逐点上界，使用空间盒的高矩只需 $G(w,i),G(i,\mathbf1_{\mathcal D}/(R^3a))\lesssim a$，不要求两窗分离。

在单点 $i$ 记总占时为 $t_i$，权后占时为 $-\log(1-t_i)$。由[命中后的时间分布](../../traceaxis/slope.md#同一点的时间分布)，给定命中时 $t_i$ 有 $\mathrm{Beta}(1,N/2)$ 律。因此全部 $\mathcal C$ 内格点的 $-\log(1-t_i)$ 同时至多 $C_K\log R$，例外质量可任意负幂。非例外时 $-\log(1-t_i)\le C'_K(\log R)t_i$，例外时对盒中所有格点的权后占时之和用二次矩，其二阶范数至多 $C R^3$，故 Cauchy 仍只损失任意负幂。全部概率估计先去掉 $E_y$ 再取上界，不假设给定 $E_y$ 时仍有原分布。乘回 $R^3a$ 至多损失固定幂。

于是 (5) 的和至多为 $C_\zeta R^{2\zeta}d^{1+e}\sum_y b_y$ 加任意负幂误差。由 $\sum_y b_y\lesssim R^{3/2} S^{1/2}$，再乘第二路的 $C a\ell^3 D^{-\lambda}$，得 (4)。

## 代回三种距离

取
$$
                  \alpha=316/1000,\qquad \beta=579/1000.
$$
由 $\widetilde M\le M$ 及[原矩估计 (6)](../response/bridge.md#先求和终点再保留最高层)，
$$
  \mathcal E W\lesssim A\ell^{3-2\lambda},\quad
  \mathcal E W^{5/2}\lesssim A\ell^{3-3\lambda},\quad
  \mathcal E\widetilde M^4\lesssim A\ell^3D^{6e}.
$$
在 $\ell\le R^\alpha,D\le R^\beta$ 还有
$$
                       \mathcal E W^{1/2}
                 \lesssim_* R^{\beta+e}\ell^{1+e}.
$$
确实原 (7) 的中段留盒半径改为 $16R^\beta$，留盒部分仍只计最高层以下 $O(R^\beta)$ 层，出盒部分至多 $C A\ell^3 R^{(2-2\lambda)\beta}$，代入
$1+(2-e)\alpha<(3-2e)\beta$ 即可。

现在直接用[三种尺度上的 Hölder 权重](../response/bridge.md#三种尺度)，列出各档对 $\mathcal E(W\widetilde M)$ 的上界。

* $\ell\ge R^\alpha$ 时，依次给 $W,W^{5/2},\widetilde M^4$ 权 $7/12,1/6,1/4$，得到上界 $C R^{u_1}$，其中
  $$
       u_1=1+5e/2+\alpha(3-5\lambda/3).
  $$
* $\ell\le R^\alpha,D\le R^\beta$ 时，给 $W^{1/2},W^{5/2},\widetilde M^4$ 权 $7/16,5/16,1/4$，得到 $\lesssim_*R^{u_2}$，其中
  $$
     u_2=9/16+7\beta/16+5e/2+\alpha(1/4+11e/8).
  $$
* $\ell\le R^\alpha,D\ge R^\beta$ 时，给 $W^{5/2},\widetilde M^4,\widetilde M$ 权 $2/5,2/15,7/15$。代入 (4) 及 $d\le D$，忽略可任意小的负幂项，得到
  $$
     \mathcal E(W\widetilde M)
        \lesssim_* R^{u_3}(S/A)^{7/30},\qquad
      u_3=1+e+\alpha(3-6\lambda/5)+\beta(-7+26e)/15.
  $$

加总各档的对数幂损失包含在 $\lesssim_*$ 中。若 (3) 或前两档已支付 $S$ 的一半，则只需其相应指数。否则最后一档支付至少一半，移项后
$$
                       S\lesssim_* R^{(30u_3-7(1+e))/23}.
$$
在 $e=3/625$，(3) 的指数小于 $0.81$，$u_1<0.909195$，$u_2<0.908899$，$(30u_3-7(1+e))/23<0.908328$，而 (2) 右端的指数大于 $0.909221$。同时 $(11\lambda/5-3)\theta-1>0.15508$。这些不等式在 $e$ 略增后仍成立，故与 (2) 矛盾，证明 (1)。

这个改动只改善了负响应一次矩。下界 (2) 中抛弃中段所付的幂仍很大。[二荷增长必要条件](../energy/window.md#对全部磁标度极限的限制)要求的指数是 $p\ge9/8$。即便在 W 下另有[排除纯接触所给的 $p=x$](../scales/interval.md#全部半径上的二荷比较)，本页仍达不到这个门槛。
