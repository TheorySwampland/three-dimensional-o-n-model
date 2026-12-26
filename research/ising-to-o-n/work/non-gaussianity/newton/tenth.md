# 用整棵真边树排除过慢的二荷时间

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取周期热力学极限。记
$$
 z=s^1+\mathrm i s^2,\quad
 X_r=\sum_{v\in Q_r}\langle z_0\bar z_v\rangle,\quad
 b_r^2=\langle z_0^2\bar z_{re_1}^2\rangle,\quad
 x=\limsup_r\log_r X_r,\quad p=\limsup_r\log_r(r^3 b_r).
$$
以下不用 Wick。由[初图算子](../splice/reserve.md)及[两次调号](arm.md)得到
$$
                   \boxed{\qquad p>1.112 .\qquad}                  \tag{1}
$$

## 普通磁幂

反设 $p\le1+e$，固定
$$
       e=0.112,\qquad\beta=2-e=1.888,\qquad \lambda=1.5592.
$$
由[两种费用的初图算子 (1)](../splice/reserve.md)已有[真迹上的算子界 (8)](separate.md#初始算子越过原端点)。按[慢二荷时间的比较](../returnpath/slow.md#在普通磁纪录上比较)，把初图输入换成此界即得 $\lambda_*=3-x\ge7/4-2e=1.526$。我们先说明 $\lambda_*>\lambda$。

若 $\lambda_*\le\lambda$，则 $1.526\le\lambda_*\le1.5592$。此时[两次角比较的参数式 (8)](explicit.md#有初图算子界时的参数式)仍成立，式中以 $\lambda_*$ 代 $\lambda$。这里扩大了原稿的 $e$ 范围，核对幂次如下。

* [两次比较](twice.md#第一次比较)的算子输入即上述真迹界。取 $\eta$ 略小于 $s=(\beta-\lambda_*)/2$，仍有 $2\eta-\beta<-\lambda_*$，且最内档使用 $(11+2e-5\beta)/3<2$。无内边表改用下面的估计，外盒仍有 $3+\lambda_*-3\beta<0$。
* [长腿插值](pin.md#只换两部分位置的费用)取 $\kappa=15-27/\beta$，仍使两项几何平均后 $T$ 的求和幂为零。$13/4-19\beta/12$ 与 $10/3-5\beta/3$ 都严格正，且 $3-\lambda_*-5\beta/6,\ 3-\lambda_*-\beta,\ 6-\lambda_*-5\beta/2$ 都严格负。
* [剩余位置](reach.md#第一处仍在原盒)的求和还用 $1<\beta<2,\ 3-4\beta/3>0$，并且 $\Psi=6+\lambda_*-4\beta-\eta\lambda_*/6<0$。只需此负号，不用比较 $\Psi$ 与其它总幂。

补上[无内边表](twice.md#先估计第二张桥后没有内边的项)的原盒估计，以免要求 $5+6e-3\beta<0$。这里 $R$ 为磁历史纪录，$A_R^2=X_R/R^3$，$B_r=\max_{l\le r}(l/r)^3 b_l$，$Y$ 为半径 $\lfloor R^\eta\rfloor$ 的小盒均匀概率，$F$ 为远处大窗。用[混合窗 (2)](mixed.md#随距离改变小窗系数)的指数尾大窗 $W_0\ge F$。当 $4R^\eta<D=|j|\le8R$，
$$
 \langle z_j\bar z_{W_0}\rangle\gtrsim A_R,\quad
 \langle z_j^2\bar z_{W_0}^2\rangle\lesssim_* B_R,\quad
 \langle z_j^2\bar z_Y\bar z_{W_0}\rangle\lesssim_* A_R B_D.
$$
最后一项可先在 $Y$ 上固定一点，距 $j$ 可比 $D$，用[一访与大窗 (3)](../returnpath/triangle.md#三个零方向)。在 $j$ 作[钉点同号源比较 (2)](../reconnect/pin.md#钉点后的同号源)，由两根 $W_0$ 启动，始终保留一枚 $W_0$ 作背景，每次加一枚 $Y$ 至多付 $C_* B_D$。于是
$$
      Z(j)\le\langle z_j^4\bar z_{W_0}^2\bar z_Y^2\rangle
                          \lesssim_* B_R B_D^2 .                  \tag{2}
$$
因为 $3-2\beta<0$，合计为 $O_*(B_R)=o(A_R^2)$。这里星号允许乘 $R$ 的任给小正幂。

故确有该处 (8)。它的右侧对 $\lambda_*$ 递增，在 $1.5592$ 处小于 $-0.00016$，矛盾。遂有
$$
                    p\le1+e<47/42\le x<3-\lambda ,
$$
其中用[普通上增长](../splice/cut.md)。

## 两种树费用

按[磁尺度与游程](../returnpath/gap.md#磁尺度与游程)取 $\Phi,g,h$，本节及下文的对数以 $R$ 为底。于是
$$
 \begin{gathered}
     g(u)=\Phi(u)-u,\qquad h(u)=\max_{0\le v\le u}(\beta v-\Phi(v)),\\
     1\le\Phi'\le3,\qquad (\lambda-1)u\le g(u)\le2u,\qquad
                  (1-e)u\le g(u)+h(u),\qquad
     h(u)\le k_1g(u),\quad k_1=(\beta-\lambda)/(\lambda-1).
 \end{gathered}
$$
在同一张角图上独立取两条未归一真桥 $P,Q$，四个预定点端均在 $Q_{C R}$ 内，两桥留盒。联合质量包括初始振幅的平均。顺 $Q$ 列出访问 $P$ 整迹的全部点，连续两访为一游程，端距对数记为 $\ell_i$。给定固定的正门槛下限后，可对任意高于下限的门槛 $t$ 选择全部 $\ell_i\ge t$ 的 $m$ 条。除任给负幂例外，$m$ 有固定上界，且相邻所选游程间的连接段端距对数至多 $t/\omega+o(1)$，$\omega<1$ 可充分接近一。这里[薄片位移](../returnpath/slab.md)和[条数界](../returnpath/finite.md)只用 $8\beta/5>3$ 及 $3-4\beta/3<1$。

记 $s_v$ 为每一枚所选游程端点到最近其它编号的距离对数上截至 $t$，重合时取零。置
$$
                       \rho=1/5,\qquad \zeta=0.0001 .
$$
固定所有次序、重合型和距离二进档，这批位置合计后的质量，其负对数至少为
$$
      \sum_i [A(\ell_i)+\zeta\ell_i]
               -\tfrac12\sum_v B(s_v)
                   -3(1/\omega-1)mt-C_0-o(1).                     \tag{3}
$$
$C_0$ 与门槛及 $m$ 无关。以下两组 $A,B$ 均可使用。

第一组用[全长估计 (1)](arm.md#全长估计)。以 $P$ 为其中的 $W$，只需要普通标记。除去未选首尾、缺入步、过近固定端等有界枚例外，各编号都有两条 $P$ 臂、一条所选开段和一条连接段。$P$ 上按不同位置首次访问删入步，其真边保留一棵连遍编号的树。重复编号可依次列在一起，补零长边。令
$$
      K(u)=\Phi(u)-\rho e u,\qquad J(u)=3u-K(u).
$$
$K,J$ 不减，所以真边的 $K$ 费用至少为最小生成树的 $K$ 费用。计入位置后这棵树只需支付 $J$。再按[门槛积分 (6)](../returnpath/balance.md#在生成树上积分)用
$$
   \sum_{\rm 树边}J(u_b)
     \le\sum_i J(\ell_i)+\tfrac12\sum_v J(s_v)
                           +3(1/\omega-1)mt+o(1).
$$
代入全长估计，得到 (3) 中的
$$
 \begin{aligned}
 A(u)&=2\Phi(u)-(3+\rho e+\zeta)u,\\
 B(u)&=(3+3\rho e)u-(1+\rho)\Phi(u)-(4+2\rho)h(u).
 \end{aligned}                                                       \tag{4}
$$
第二组直接用[门槛上的树估计](../splice/chain.md#在选定门槛上使用树估计)，得
$$
 \begin{aligned}
 A(u)&=(2-\rho)\Phi(u)-(3+\rho e/2+\zeta)u,\\
 B(u)&=(3+\rho e/2)u-(1+2\rho)\Phi(u)-(4+2\rho)h(u).
 \end{aligned}                                                       \tag{5}
$$
这两项位置估计没有用三腿点对的额外增益。

## 选择门槛

两组分别取
$$
\begin{array}{c|c|c|c|c}
         & b &c&C&d\\ \hline
 (4)&(1+e-2\rho+4\rho e)/(1-e)&3+\rho-b&
              (1+\rho e+\zeta)/(1-e)&2-C\\
 (5)&(1+e-4\rho+2.5\rho e)/(1-e)&3-b&
              (1+\rho+\rho e/2+\zeta)/(1-e)&2-\rho-C
\end{array}
$$
由 $(1-e)u\le g(u)+h(u)$ 直接得
$$
              A\ge d g-C h,\qquad B\le b g-c h .
$$
在满足 $h\le k g$ 的区间令 $a=d-Ck$。第一组用 $k=k_1$，第二组用 $k=k_2=0.2$。代入数值得

| 组 | $a$ 下界 | $4cka-b^2$ 下界 | $cd-bC$ 下界 | $b(b-d)/(cd-bC)$ 上界 |
| --- | --- | --- | --- | --- |
| (4) | $0.171$ | $0.111$ | $0.90$ | $0.054$ |
| (5) | $0.163$ | $0.165$ | $0.56$ | $0$ |

第二组有 $b<d$。故可使用[两种系数的递推](../returnpath/peak.md#追踪已经出现的最大值)。为明确第二组的右端截断，写出步骤。

给定 $U$，令 $P(t)=\max_{0\le s\le t}(b g(s)-c h(s))$。若
$$
                 P(t)\le A(l)\qquad(t\le l\le U)                  \tag{6}
$$
就选择此门槛。设一个区间内没有这种门槛。以下用下标 $i$ 简记函数在 $t_i$ 处的值。从区间内的 $t_i$ 向前移到满足 $A(l)\le P(t_i)$ 的最远 $l\in[t_i,U]$，记为 $t_{i+1}$。只要在所用区间至 $U$ 有 $h\le k g$，就有
$$
            t_i<t_{i+1}\le 2b t_i/[a(\lambda-1)] .
$$
这里在 $t_i$ 处有严格违反的右端并用连续性。以下只从离 $U$ 足够远处开始，碰到 $U$ 即停止。若 $t_{i+1}$ 仍在不可用区间且 $t_{i+1}<U$，则 $P_{i+1}>P_i$，否则与取最远点矛盾。新最大值在 $t_i$ 之后取得，因此 $P_{i+1}\le b g_{i+1}-c h_i$。

当 $h_i>0$ 后写 $r_i=P_i/h_i$。由 $d g_{i+1}\le P_i+C h_{i+1}$ 及 $a g_{i+1}\le P_i$，
$$
 r_{i+1}\le
 b\min\left(\frac{r_i z}a,\frac{r_i z+C}d\right)-c z ,
                   \qquad z=h_i/h_{i+1}\in[0,1].
$$
右边在切换点 $z=a/(k r_i)$ 至多为
$$
         r_i-\left(2\sqrt{ca/k}-b/k\right),
$$
在 $z=1$ 时至多为 $r_i-[cd-bC-(b-d)r_i]/d$，在 $z=0$ 时等于零。因此第一组只要以 $h_i\ge k_2g_i$ 启动，$r_i\le b/k_2$，就有固定降幅或不能继续。第二组对所有 $r_i>0$ 都有同一结论。在第二组即使开始时 $h_0=0$，一步后也有 $h_1>0$ 及 $r_1\le bC/(d-b)$，由 $d g_1-C h_1\le b g_0\le b g_1$ 得出。

第一组取 $U=2$。因此存在固定 $K_1$，若 $[T,t_0]$ 内无可用门槛且 $t_0<1$，就在 $[T,t_0/K_1]$ 有 $h<k_2g$。第二组以 $U=t_0/K_1$ 为右端，在这个区间中任给 $[T,K_2T]$ 内存在可用门槛，$K_2$ 亦为固定常数。两者都可用上面的步长倍率上界取充分大固定次幂，预留最后一步的距离。

## 同根两桥

在 (3) 预取 $3(1/\omega-1)<\zeta/2$。门槛满足 (6) 时，$\ell_i\le U$ 的每条游程都有 $\zeta\ell_i/2$ 的净余量。另一批游程先按 $U$ 固定用条数上界，各至多损固定幂。按[外层游程只计一次](../returnpath/gap.md#外层游程只计一次)，对任给 $M$，除去 $O(R^{-M})$ 质量，
$$
                  L(t)=\sum_{\ell_i\ge t}\ell_i\le C_M(U) .
$$
确实 $L(t)$ 超出充分大的定值时每档质量由 (3) 至多为 $O(R^{-M-1})$，只须合计固定对数幂。次数固定后才取 $R$ 充分大。$C_M(U)$ 不依赖下限 $T$。

给定任意小 $c_0,v_*>0$，写 $v_j=2^{-j}v_*$、$N(v)=\#\{\ell_i\ge v\}$。若 $t\le v_J$，就有
$$
           \tfrac12\sum_{j<J}v_jN(v_j)\le L(t).
$$
先以 $C_M(2)$ 选 $J>2 C_M(2)/c_0$，固定 $t_0\le v_J$。再以 $U=t_0/K_1$ 取 $J'>2 C_M(U)/c_0$ 并令 $K_2T<\min(U,v_{J'})$。按第一组或第二组的可用门槛，总能从上述固定有限列选到 $vN(v)\le c_0$。

最后取磁纪录 $R$ 满足 $X_R\asymp R^3 G(0,Re_1)=R^{x+o(1)}$。按[同一根的两条角桥](../returnpath/balance.md#同一根的两条角桥)取从归一体积窗到原点的两条留盒桥。平均质量至少 $c X_R/R^3$。选 $0<\alpha<(x-p)/4$，首次接触点离原点至多 $R^\alpha$ 的质量至多 $C_* R^{3\alpha} B_R=o(X_R/R^3)$。其余部分取 $v_*<\alpha\omega/2$，在上述 $v$ 下的全部所选游程满足 $L(v)\ge\alpha-o(1)$。仅保留首次接触前缀和所选开段，按所引证明末段的指定边及位置数，上界为
$$
     C_* \frac{X_R}{R^3}
       R^{-(2\lambda-3)\alpha+(3-\lambda)(c_0+v_*)/\omega}.
$$
由于 $2\lambda>3$，预取 $c_0,v_*$ 充分小后仍为 $o(X_R/R^3)$。窗的多项式权已可预先计入例外次数，遂与该正底矛盾，得到 (1)。
