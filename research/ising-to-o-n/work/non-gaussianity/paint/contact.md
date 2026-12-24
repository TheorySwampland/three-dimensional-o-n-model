# 同图共同访问的两点消去

**研究推导，待复核。** 单点的[访问后时间律](../reconnect/pin.md#真实时间在钉点的分配)本身没有给出一张样本里各个访问点的时间分布。这里给出经验分布的二阶误差界。要同时估计共同访问的两个位置时，若一处的每条桥只用一次接合，则该处的中心化标记恰消失。对余项，一种检验保留每根外腿的二荷费用，另一种多付两次点间的普通传播。

## 有限图结论

任意有限铁磁图的零场单位球面模型。沿用[钉点](../reconnect/pin.md)的规范，$X=s^1$ 不带 $\sqrt2$，$z=s^1+\mathrm i s^2$，$\kappa=N/2$。令
$$
    G_{ij}=\langle z_i\bar z_j\rangle,\qquad
    K_{ij}=\langle z_i^2\bar z_j^2\rangle .
$$
给定 $2r$ 枚非负实窗 $f_1,\ldots,f_{2r}$ 和它们的一种指定配对，$r\ge1$。$\Pi_r$ 是这 $r$ 条普通桥共用一张图、每条按单实色计、只除一次真空配分的正测度。固定端点也允许，外腿和标记位置可重合。记
$$
 T_i=(T_i^1,\ldots,T_i^r),\quad J_i=\prod_{a=1}^r\mathbf1_{\{T_i^a>0\}},
 \quad P_i=\int J_i\,d\Pi_r,\qquad
 D_r=\operatorname{Dirichlet}(1,\ldots,1,\kappa)
$$
其中 $D_r$ 略去最后的余量坐标。给每点一个复 Borel 函数 $h_i$，模至多一，当有任一时间为零时取零，且 $\int h_i\,dD_r=0$。置
$$
          E_{ij}=\int h_i(T_i)\overline{h_j(T_j)}\,d\Pi_r .
$$
则
$$
 \boxed{\quad |E_{ij}|\le C_{N,r}\min(P_i,P_j)K_{ij},\qquad N\ge2 .\quad}       \tag{1}
$$
对 $N\ge3$ 还有，对所有 $\lambda>0$，
$$
 \boxed{\quad |E_{ij}|\le C_{N,r}G_{ij}^{r+2}
            \prod_{a=1}^{2r}\big(\lambda G_{i f_a}+\lambda^{-1}G_{j f_a}\big).
              \quad}                                                         \tag{2}
$$
这里核对窗线性求和。特别地，全部外腿为 $f$ 时 (2) 右侧可用 $C_{N,r}G_{ij}^{r+2}(G_{i f}G_{j f})^r$。若放弃中心化条件，则 (2) 改用 $G_{ij}^{r}$ 仍成立，包括 $\int J_iJ_j\,d\Pi_r$ 本身。

各式可先固定全部外端再积分，因而也能用于端点之间带相依权的情形，右边要按同一权求和。对角 $i=j$ 直接用 $K_{ii},G_{ii}$ 为正常数和[钉点 (2)、(3)](../reconnect/pin.md#不读根点的配对)给出的 $P_i\lesssim\prod_a G_{i f_a}$。

## 两点各须多一对

设 $i\ne j$。先固定外端。按[同时拆两点](../../large-charge/universalwire.md#同时拆两点)给各边的副本编号，只读 $i,j$ 以外的配对，求掉外部闭圈的颜色。一旦有两枚外腿在外部已互接，指定配对不成立或至少一条桥未到标记，贡献为零。其余情形设 $a$ 枚腿先到 $i$，$2r-a$ 枚先到 $j$，另有 $m$ 条跨过两标记的线及各自的回线。端头就在标记时允许零长。先略去两处回线，配好余下端头，称为内配对。接合数分别是
$$
                     d_i=(m+a)/2,\qquad d_j=(m+2r-a)/2 .
$$
只需考虑 $m\equiv a\bmod 2$。两点都共同访问要 $d_i,d_j\ge r$。

条件于外部和内配对，依次恢复两处回线。与[单点的插法](../reconnect/pin.md#真实时间在钉点的分配)一样，每添一根回线只会独立地在该点选一对插入，或另成一圈。它不改变指定配对、两处各桥的到访情况及另一点各桥的接合数。给定所有配对后两处的时间取样独立。平均掉插法后，两点时间仍条件独立，各按内配对上的分配数取 Dirichlet 律，余量参数为 $\kappa$ 加闭圈分配数。若两点都共同访问而 $d_i=r$，则 $i$ 处每条桥恰有一对，其 Dirichlet 律恰为 $D_r$。$j$ 处同理。因此只须估计
$$
         m\ge\max(p-a,p-2r+a),\qquad p=2r+2 .                            \tag{3}
$$
放弃中心化时取 $p=2r$。余下的带号质量取绝对值，至多为该外部下所有内配对按同一实色计的总质量。若 $e,v$ 为两独立均匀方向，$t=e\cdot v$，$q_m=\mathbb E|t|^m$，则去掉共同外部权后此总质量为
$$
                   \mathbb E\, e_1^a v_1^{2r-a}t^m\le q_m .
$$
两处回线在这个积分里只各乘一。以下用两个非负检验覆盖 (3) 下的 $q_m$。

## 一个平面内的检验

置 $p=2r+2$，取
$$
                 F=\left\langle z_i^p \bar z_j^2
                                       \prod_{a'=1}^{2r}\bar z_{f_{a'}}\right\rangle .
$$
配对非负，任何两枚外腿直接互接均为零。在上述外部，其积分为
$$
            \mathbb E\, z(e)^p\bar z(e)^a\bar z(v)^{p-a}t^m .
$$
球面配对中可令 $a$ 枚在 $i$ 的反号腿就地接正号腿，$p-a$ 枚在 $j$ 的经跨线接正号腿，剩余偶数跨线两两配成圈。由 (3) 该项严格正。而且积分至少为 $c_{N,r}q_m$。确实，按 $|t|^m/q_m$ 倾斜后 $e$ 仍均匀，$v$ 到 $\operatorname{sgn}(t)e$ 的距离依概率趋零，因为任意固定的内区 $|t|\le1-\epsilon$ 的倾斜质量趋零。由奇偶相合，除以 $q_m$ 的积分趋于 $\mathbb E|z(e)|^{2p}>0$。只余有限个 $a$ 和有限个小 $m$，可用严格正性。

于是 $|E_{ij}|\lesssim F$。按[钉点后的同号源 (2)](../reconnect/pin.md#钉点后的同号源)在 $i$ 分出两条 $j$ 腿，
$$
    F=\frac{p!}{(\kappa)_p} A_i(f_1,\ldots,f_{2r},\delta_j,\delta_j)
       \lesssim A_i(f_1,\ldots,f_{2r}) A_i(\delta_j,\delta_j)
       \lesssim P_i K_{ij}.
$$
交换 $i,j$ 即得 (1)。此处可以在窗求和后才用钉点。

## 三个复零向量的检验

取 $u=e_1+\mathrm i e_2,\ v_0=e_1-\mathrm i e_2,\ w=e_1+\mathrm i e_3$。三者各自的双线性平方为零，互相内积均严格正。写 $U=u\cdot s_i,\ V=v_0\cdot s_j,\ W_{a'}=w\cdot s_{f_{a'}}$。取 $p=2r+2$ 或 $2r$，检验
$$
                          L=\left\langle U^p V^p \prod_{a'=1}^{2r}W_{a'}\right\rangle .
$$
仍逐项非负。在满足 (3) 的外部，积分为
$$
  \mathbb E\,(u\cdot e)^p(v_0\cdot v)^p(w\cdot e)^a(w\cdot v)^{2r-a}t^m .
$$
若 $a\le r$，在 $i$ 处把 $a$ 枚 $w$ 接给 $u$，在 $j$ 处把 $r$ 枚 $w$ 接给 $v_0$，再把剩余的 $p-r$ 枚 $v_0$ 和 $r-a$ 枚 $w$ 经跨线接给 $i$ 处余下的 $p-a$ 枚 $u$。多出的偶数跨线配圈。$a\ge r$ 交换两点。故积分严格正。与上段同样，除以 $q_m$ 后趋于
$$
               \mathbb E\,(u\cdot e)^p(v_0\cdot e)^p(w\cdot e)^{2r}>0
$$
因为能各用 $r$ 枚 $w$ 接给另两色，再令余下的 $u,v_0$ 互接。得到 $|E_{ij}|\lesssim L$。

最后设 $g=G_{ij}$，$d_{a'}=\lambda G_{i f_{a'}}+\lambda^{-1}G_{j f_{a'}}$，取
$$
              H=g^{-1/2}(\lambda U+\lambda^{-1}V)
                                     +g^{1/2}\sum_{a'=1}^{2r}W_{a'}/d_{a'} .
$$
可先加小正耦合和正窗再取极限。$H$ 的各项均沿同一纵轴加模等于纵向系数的纯虚横向量，$\langle H^2\rangle\lesssim_r1$，因为同类收缩为零。按[锥管与非负系数](../symmetric/exponential.md#给每种访问次序自己的边权)，$\langle\exp(tH)\rangle$ 为偶指数型整函数，零点都在虚轴，各混合矩非负。比较 $2p+2r$ 次项，
$$
    \frac{g^{r-p}}{(p!)^2\prod_{a'}d_{a'}} L
          \le [t^{2p+2r}]\langle e^{tH}\rangle
          \le \frac{(\langle H^2\rangle/2)^{p+r}}{(p+r)!} .
$$
这就给出 (2) 及未中心化版本。三个方向必须让外腿彼此收缩为零，否则会留下绕开两个标记的普通配对。
