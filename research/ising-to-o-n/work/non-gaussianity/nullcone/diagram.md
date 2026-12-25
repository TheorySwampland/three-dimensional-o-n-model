# 将每一份指定配对按自己的牛顿边归一

**研究推导，待复核。** 固定 $N\ge3$，取[宽二荷纪录上的磁链](../tensor/apply.md#结论)、W 和牛顿核 $G(x)=|x|^{-1}$。本页只用逐点分离的普通磁矩及**至多两处**张量，不要求纯二荷余核消失。若在可积纪录上，还可在真实时间的各阶读数里直接使用以下上界。证明的要点是给每个位置单独选择一根复零向量，让它们的双线性内积补偿相应磁二点的奇性。

## 指定配对

取 $2s$ 个磁点、$n$ 个二次标记，位置表为互异的 $x_1,\ldots,x_m$，$m=2s+n$。令 $l=s+n$。在各磁点放一根编号腿，各标记放两根编号腿。每个完美配对 $\pi$ 有 $l$ 条边，去掉在同一标记处自配的配对。沿任意趋于这些位置的格点表，以如下权读 $\rho_{R,\pi}$。

* 每条边是一条[普通裸路](../traceaxis/active.md#普通链的绝对时间)，两端取未作空间定标的 $\sqrt2$ 实腿，全部边用同一份时间预算。
* 扣完全部实际时间，用共同余图的径向配分与原图的比，乘 $g_R^{-s}b_R^{-n}$，无其它因子。

这与[指定圈的编号](../permutation/vacuum.md#圈的测度)相同，也允许同时出现开链。只看一条依次读完全部标记的开链时，就是相应次序的真实时间密度。固定格距时先取给出原物理矩的热力学极限，配对表可再取聚点。则有
$$
       \boxed{\quad
       \limsup_R\sum_\pi
          \frac{\rho_{R,\pi}}{\alpha^n
                         \prod_{\{i,j\}\in\pi}G(x_i-x_j)}
                       \le C_N^l(2l-1)!! .
           \quad}                                                    \tag{1}
$$
同一对位置间的多重边计入乘积。空表取一。右侧按**所有**完美配对的个数计费，左侧逐份按自己的边归一。因此即使只有一个配对含有某些长边，也无需用另一份配对中的短边去支付它。未主张右端可换成逐图常数的 $l$ 次幂。

例如两个近点 $x_1,x_2$ 和另外两个近点 $x_3,x_4$ 各放二次标记。单圈按 $1234$ 的指定配对至多为
$$
          \frac{C_N}{|x_1-x_2||x_2-x_3||x_3-x_4||x_4-x_1|} .
$$
两组间距离固定时，两个小距离各付一次逆幂。单纯用允许两个近点互相双配的永久式，会在两个小距离上各出现二次逆幂。

## 复颜色

令 $e$ 为第一单位实色，每点另选 $u_i\perp e$ 的单位实色，记
$$
   q_i=(e+\mathrm i u_i)/\sqrt2,\quad
   p_{ij}=q_i^{\mathsf T}q_j=(1-u_i\cdot u_j)/2,\quad
   P_i=X_{q_i},\quad D_i=D_{q_i q_i^{\mathsf T}} .
$$
双线性内积有 $p_{ii}=0,\ p_{ij}\ge0$。$X,D$ 均按上述磁链的单点单位。若 $I$ 为标记集合，由实配对
$$
      \left\langle\prod_{i\notin I}P_i\prod_{i\in I}D_i\right\rangle
           =2^{-n}\sum_\pi\rho_{R,\pi}\prod_{\{i,j\}\in\pi}p_{ij}.
                                                                    \tag{2}
$$
每个二次标记有 $1/2$ 是因为普通磁腿含 $\sqrt2$，而张量用原单位球面自旋的二次式。

## 复颜色与两个可选次数

另记一个有限图上的偶次特例，供[相反荷](../continuation/scales/groups.md#四个指定位置)、[低阶增长](../continuation/energy/growth.md)及[互补对](../continuation/decay/fast.md)使用。固定偶数枚磁腿，每根可选腿 $L_j$ 给因子 $1+t_j L_j$。各腿可独立选上述零方向及非负空间权，允许位置重合。所得期望在开右半平面乘积内无根或恒零，证明见下节微分和截取的步骤。任意一批变量可先作 $t_j\mapsto 1/t_j$ 并各乘回 $t_j$，因每个变量的次数至多一，仍是同样稳定的多项式。

若把各变量再取为单变量 $t$ 的正倍数，得到偶多项式 $\sum_j c_j t^j$，次数至多 $2a$，$a\ge1$，$c_0>0$，则
$$
          c_{2a}\le c_0\left(\frac{c_2}{a c_0}\right)^a .
                                                                    \tag{3}
$$
确实系数非负，根都在虚轴，按二次因子用算术几何平均。无倒换时偶性自动成立。倒换偶数个变量也保留偶性。

## 实根的平方和

旧的偶多项式估计有一处阶数损失。若有 $2a$ 枚可选腿，$a\asymp M$，且 $c_2/c_0\le C M^3$，则算术几何平均只给 $c_{2a}/c_0\le(C M^2)^a$。要得到本页的阶乘界，下面引入同一方向的辅助磁腿，保留一次系数，估计对数的二次系数。

设 $L=\max_{i,j}|x_i-x_j|$，假定 $m\ge2$，写 $A_i=\sqrt L P_i$，$B_i=L D_i$。在 $d$ 个互异辅助点 $o_1,\dots,o_d$ 放同一方向 $q_0=(e+\mathrm i u_0)/\sqrt2$ 的磁腿，位置均异于原表。考虑
$$
 \begin{aligned}
 F_{R,d}(t,z)
   &=\mathrm i^m\left\langle
       \prod_{i\notin I} A_i
       \prod_{i\in I}(A_i-\mathrm i t B_i)
       \prod_{h=1}^d(1-\mathrm i z A_{o_h}/d)
                          \right\rangle\\
   &=\sum_{j=0}^n c_j(z)t^j .
 \end{aligned}                                                       \tag{3a}
$$
系数暂省略 $R,d$。每一项只在磁腿总数为偶数时非零，所有颜色内积为实数，故这是实系数多项式。两根辅助腿的内积恒为零，每根辅助腿都须接向原表，所以 $\deg_z c_j\le m+j$，与 $d$ 无关。

在 $\operatorname{Im}t,\operatorname{Im}z>0$ 时，(3a) 无根或恒零。先用每根腿独立的开右半平面变量。各方向的源在 $e$ 方向的实部不少于横向虚部的模，先在每点补任意小正纵源。由[球面锥管的多项式逼近](../../continuity/cone-source.md#实铁磁图)可逐枚微分固定腿并代零，每个可选变量只保留零次、一次，见[平面标签的截取](../tensor/coarse.md#平面标签的根式交换)。因 $B_i=(g_R/2b_R)A_i^2$，可选腿只需乘正标量，再把两组变量分别代成 $-\mathrm i t,-\mathrm i z$。撤去小正源、取热力学极限和将 $z$ 专门化为实数都可用 Hurwitz 定理。

也可从 [D’Ambrosio 定理 1.1](https://hexagonmath.org/pdf/2612.05780v1#page=1) 给出的有限铁磁图严格锥内无零性出发。该定理的陈述没有给出上述稳定多项式逼近，用它时补以下步骤。

* 固定别的源，任一尚未处理的腿变量 $w$ 都给出至多 $1/2$ 阶的整函数。确实先积掉该点自旋，令局部总场为 $v+wq$，$v$ 在其它源的紧集上对邻点自旋一致有界。单点级数为 $\sum_{k\ge0}[(v+wq)^{\mathsf T}(v+wq)/4]^k/[k!(N/2)_k]$。因 $q^{\mathsf T}q=0$，其模至多 $C\exp(C\sqrt{|w|})$。其它变量的有限次微分、代零和一次截取由 Cauchy 估计保留这一增长界。
* 若当前函数 $f$ 在开右半平面乘积内无零点，按 $w$ 作亏格零的 Hadamard 分解，得 $\operatorname{Re}(\partial_w f/f)\ge0$，因为每个零点都在闭左半平面。这一全纯比值若在域内为零就恒零。故微分保留无零性或给恒零。又 $f(\epsilon)+w\,\partial_w f(\epsilon)$ 在 $\epsilon>0$ 时无零点，送 $\epsilon\downarrow0$ 后可作一次截取。逐个变量如此处理即可。

固定实 $z$ 且 $c_0\ne0$ 时，关于 $t$ 的根全实。写 $F_{R,d}(t,z)/c_0=\prod_{j=1}^n(1+\lambda_j t)$，次数不足时补零。故 $n\ge1$ 时
$$
    \sum_j\lambda_j^2=\left(\frac{c_1}{c_0}\right)^2-2\frac{c_2}{c_0},
 \qquad
    |c_n|\le |c_0|
        \left(\frac{(c_1/c_0)^2-2c_2/c_0}{n}\right)^{n/2}.           \tag{4}
$$
$n=1$ 时取 $c_2=0$。右边只用至多两枚二次标记。

## 只读低阶系数

在分离点，只有普通磁腿的矩收敛到以 $p_{ij}G(x_i-x_j)$ 配对的 Wick 和。记 $\gamma=\alpha/2$。在 (3a) 的前三项中，先按 Wick 规则将每个 $B_i$ 替成 $\gamma A_i^2$，同点两腿禁止自配。由[二磁端链与二荷夹逼](../tensor/apply.md#结论)，唯一修正是两枚标记 $i,j$ 自成一对时，在 Wick 值上再加
$$
       E_{ij}=\frac{L^2 p_{ij}^2}{4}
                  \left[K(x_i-x_j)-2\alpha^2G(x_i-x_j)^2\right].
$$
此项乘余下全部磁腿的 Wick 和。因此 $0\le E_{ij}\le C(Lp_{ij}G(x_i-x_j))^2$。此处只对互异位置使用极限公式，两根同点腿仅是代换后的配对记法。

核对不同平面的两枚张量也在该引用范围内。单枚无迹矩阵由非对角实矩阵单位之和在不同实正交基中的旋转张成。先将第一枚取成 $E_{12}+E_{21}$。若第二枚非对角，两条无向边总有共同的二分，故在同一反对角块表内。若第二枚为一对对角差，在该两轴间旋转 $45$ 度后它变成非对角。若该对就是 $1,2$ 用同一平面，否则第一枚变成若干非对角矩阵之和，逐项用前一种情形。复系数最后用多线性即可。

## 用一个实角补偿不同距离

设 $m\ge2$，$L=\max_{i,j}|x_i-x_j|>0$，平移后 $z_i=x_i/L$ 在单位球内。可在 $e^\perp$ 的固定实二维平面上随机选 $u_i$，都位于同一条长度不超过 $1/10$ 的圆弧，并使
$$
         W_{ij}=L p_{ij}G(x_i-x_j)\le C,\qquad
                  \mathbb E\log W_{ij}\ge-C\quad(i\ne j).           \tag{5}
$$
确实在单位球上取随机函数
$$
        F(z)=\sum_{k=0}^{k_*} 2^{-k/2}
           \sum_{a\in\mathbb Z^3}\xi_{ka}\,
                      \prod_{\nu=1}^3(1-|2^k z_\nu-a_\nu|)_+ ,
$$
其中 $\xi_{ka}$ 独立均匀于 $[-1,1]$。取 $k_*$ 使 $2^{k_*}\min_{i\ne j}|z_i-z_j|_\infty\ge3$，整个构造只用有限个随机数。每层内和是分片三线性函数，模至多一，Lipschitz 常数至多 $C2^k$。按两个点间距离分层，得到 $F$ 一致有界且 $1/2$ 阶 Hölder 常数一致有界。以 $c F(z_i)$ 为 $u_i$ 的辐角，$c$ 充分小固定。第一式即得。

给定一对不同的点，选层使 $3\le2^k|z_i-z_j|_\infty<6$。两个点所用的该层随机数集合不交。在第一点至少有一枚插值权不小于 $1/8$，给定其余随机数后，$(F(z_i)-F(z_j))/\sqrt{|z_i-z_j|}$ 的密度一致有界。因此其绝对值的对数负部期望有界，$1-\cos t$ 在所用区间内与 $t^2$ 可比，(5) 得证。对任一指定配对，无须不同边的角差独立，便有
$$
                 \mathbb E\prod_{\{i,j\}\in\pi}W_{ij}
                                      \ge e^{-C l}.                 \tag{6}
$$

## 辅助磁腿与匹配多项式

固定 (5) 的选角，在距各原位置均为 $\asymp L$ 的一点 $o$ 附近放置辅助点。取 $u_0$ 与原弧中点方向相反，令
$$
               H_i=Lp_{i0}G(x_i-o),\qquad 0<h\le H_i\le H .
$$
先固定 $d$ 和互异位置作格距极限，再送 $d\to\infty$，使 $\max_a|o_a-o|\to0$。不对重合的辅助点使用分离公式。

令 $V$ 为原来的 $m$ 个编号。对标记 $i$ 可添加一个新编号 $i'$，沿用其 $H_i$ 和所有边权 $W_{ij}$，置 $W_{ii'}=0$。对其中任一编号集 $S$，定义
$$
       M(S)=\sum_{\mathcal M}
          \prod_{\{u,v\}\in\mathcal M}(-W_{uv})
          \prod_{u\in S\text{ 未配}} z H_u ,
$$
$\mathcal M$ 遍历 $S$ 上允许留点的匹配，$M(\varnothing)=1$。写 $S+u$ 为添一个新编号，$S-u$ 为删一个旧编号。上述两步极限下，(3a) 的前三项系数满足
$$
 \begin{aligned}
       c_0 &\longrightarrow M(V),\\
       c_1 &\longrightarrow -\gamma\sum_{i\in I} M(V+i'),\\
       c_2 &\longrightarrow \sum_{\{i,j\}\subset I}
          \left[\gamma^2 M(V+i'+j')+E_{ij} M(V-i-j)\right].
 \end{aligned}                                                       \tag{7}
$$
确实，每个未配点必须连接一个不同的辅助点。若有 $k$ 个未配点，各种指派给出的平均权趋于相应 $H$ 的积，因为 $d(d-1)\cdots(d-k+1)/d^k\to1$。在第 $j$ 个系数的 Wick 项中，若有 $r$ 条内部配对，则 $k=m+j-2r$，相位 $\mathrm i^m(-\mathrm i)^{j+k}=(-1)^{j+r}$。修正项少四根腿，相位不变。这给出 (7)，无需其余系数存在极限。

## 添一个编号的代价

固定足够大的常数 $A$，取 $A\sqrt m\le z\le 2A\sqrt m$。对于至多 $m+2$ 个编号的表，$M(S)>0$，并且当下式所涉集合都在这个大小范围内时，
$$
 \begin{aligned}
      R_u(S)&=\frac{M(S+u)}{M(S)},\qquad
      \tfrac12 Ah\sqrt m\le R_u(S)\le 2AH\sqrt m,\\
      |R_u(S+v)-R_u(S)|&\le C/\sqrt m .
 \end{aligned}                                                       \tag{8}
$$
按 $u$ 的配对对象展开，
$$
             R_u(S)=zH_u-\sum_{a\in S}\frac{W_{ua}}{R_a(S-a)} .
$$
由 $W\le C_0$，$|S|\le2m$，取 $A$ 使 $8 C_0/(Ah)^2\le1/2$。从空表开始按大小归纳，右端的和至多 $4 C_0\sqrt m/(Ah)$，即得正性和第一行。取 $D$ 为第二行左端在可用表上的最大值。递推式相减，新添的一项至多 $2C_0/(Ah\sqrt m)$，公共项的差之和至多 $8 C_0 D/(Ah)^2$。这证明第二行。

## 高次项

置 $r_i=R_{i'}(V)$。由 (8)，
$$
  \left|\frac{M(V+i'+j')}{M(V)}-r_i r_j\right|
     = r_i\, |R_{j'}(V+i')-R_{j'}(V)|\le C,
  \qquad
     \frac{M(V-i-j)}{M(V)}\le C/m .
$$
故在 (7) 的极限中，(4) 的平方和至多为
$$
 \begin{aligned}
 &\gamma^2\sum_{i\in I} r_i^2
   +2\gamma^2\sum_{\{i,j\}\subset I}
           \left|r_i r_j-\frac{M(V+i'+j')}{M(V)}\right|
   +2\sum_{\{i,j\}\subset I}
           E_{ij}\frac{M(V-i-j)}{M(V)}\\
 &\hspace{40mm}\le C(nm+n^2+n^2/m)\le C'nm .
 \end{aligned}
$$
关键是每对不同标记的第一项乘积与第二项抵消到常数量级。又 $0<M(V)\le (C\sqrt m)^m$。固定上述区间中任一 $z$，对充分大的 $d$ 及其后充分大的 $R$，$c_0(z)\ne0$。由 (4) 及 $m+n=2l$，
$$
      \limsup_{d\to\infty}\limsup_{R\to\infty}|c_n(z)|
         \le (C\sqrt m)^m(Cm)^{n/2}\le C^l l^l .                    \tag{9}
$$
$n=0$ 时直接用常数项。

最后令 $D=2l$，在 $z_j=A\sqrt m(1+j/D)$，$0\le j\le D$ 处作 Lagrange 插值。因 $\deg_z c_n\le D$，外推到零时系数绝对值之和至多
$$
          \sum_{j=0}^D\frac{(2D)^D}{j!(D-j)!}
                         =\frac{(4D)^D}{D!}\le (4\mathrm e)^D .
$$
而 $c_n(0)$ 与 $d$ 无关。在有限 $R,d$ 上先插值，再对有限多个值用 (9)，得到
$$
       \limsup_R L^l
            \left\langle\prod_{i\notin I}P_i
                             \prod_{i\in I}D_i\right\rangle
                                      \le C_N^l l^l .
$$
由 (5) 可先选一组满足全部 $p_{ij}>0$（$i\ne j$）的角。由 (2) 的正性，每个 $\rho_{R,\pi}$ 有界。沿实现 (1) 左边上极限的子列再令这些有限多的权逐份收敛。现在对任一选角将 (2) 代入上式，取限后再对 (5) 的选角积分。由 (6) 及 $l^l\le {\rm e}^l(2l-1)!!$，吸收 $\alpha^{-n}\le2^n$ 等因子便得 (1)。$m=1$ 时没有可用的配对。

本页的格点上极限约定为 $m$ 固定且位置趋于指定的互异点。相应地，在可积纪录上若给这些位置各放测试窗并取联合极限，所得每一配对的密度也满足 (1) 中的和界。可先限制在避开对角的紧集，逐列选点版本保证上界对这份紧集统一，再用[任意混色的正上界及去对角](../polar/uniform.md#平滑张量的矩)撤掉限制。
