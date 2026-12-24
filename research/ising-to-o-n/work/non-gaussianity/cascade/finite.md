# 只需预先指定多项式套数的稀疏累加

**研究推导，待复核。** 本页把[稀疏计数的高矩条件](count.md)限制到一批单调累加的最大值。每个法向档 $v$ 的每个对齐块只用 $C v^{-A_0}$ 套系数，指数 $A_0$ 固定，和实际格距无关。系数本身可以随报告连续变化。这里只证明代回开关所需的归约。

## 速率和矩条件

取[开关试验](switch.md)的 $N=3,4$ 偶周期磁化率端点 $\beta_*$、两枚开关和同样的二荷纪录。XY 可取该页的自由磁化率端点。固定 $0<\delta,\xi<1/4$，
$$
     0<\eta<\min(10^{-6},\delta/20,\xi/1000),\qquad
       \rho=1+\eta,\quad\gamma=1-3\eta,\quad
          n=R^3,\quad b=b_R,\quad Y=n b^2 .
$$
允许在[时钟分母 (2)](switch.md#一份时钟)的 $p=8$ 上进一步减速。具体要求
$$
   \lambda_k=(\tau/Y)\omega_k,\qquad
      0<\omega_k\le d_k^{-8},\qquad
   \lim_{L\to\infty}\limsup_R
      \frac1n\mathbb E_\nu\int\sum_{k\in J_s}
             \mathbf1_{\{\omega_k<L^{-1}\}}\,ds=0 .                \tag{1}
$$
速率仍是可预测的。只在活跃时段谈 $\omega_k$。在证明[每个目标的费用](switch.md#每个目标的恢复费用)时，有关逆速率的步骤改按 $\omega_k\ge L^{-1}$ 及其补集分开即可，所得概率上界是 $C L D/\tau$ 加上 (1) 的例外比例。原文其它时钟条件只被加强。

对每个二进档 $1/R\le v\le1$，按 $vR$ 张面取对齐时间块 $D_0$。符号 $D$ 仍指开关磁窗四阶亏损。下节在每块列出至多 $C v^{-A_0}$ 套非负可预测系数 $a_{hk}(s)$，满足
$$
  0\le a_{hk}\le1,\qquad
     \int_{D_0}\sum_k a_{hk}^{\,2}/\omega_k\,ds
                       \le n v^{2-\delta},\qquad
     \int_{D_0}\sum_k a_{hk}\,ds
                       \le n v^{2-\delta}.
                                                                    \tag{2}
$$
置
$$
  M=n b v^{1-\eta},\qquad
  V_h(u)=M^{-1}\int_{D_0\cap[0,u]}\sum_k
                           a_{hk}(s)(q_k-\widehat q_k(s))\,ds .
$$
这里 $\widehat q_k(s)$ 是相应时刻的后验均值。若对每个固定 $p\ge2$ 和每块有
$$
              \left\|\max_h\sup_{u\in D_0}|V_h(u)|\right\|_p
                                      \lesssim_p v^\xi ,             \tag{3}
$$
则不可能同时有 $D/\tau\to0,\ \tau\to0$。只须在所有充分小的档使用 (3)。也可只用一个依赖 $\eta,\xi$ 的充分高固定阶。下述代入的高阶 Markov 截断都只用有穷多个预先指定的阶数。

## 小立方体代表和连续权

在 $D_0$ 上取 $D(j,v)$ 与该段相交的全部目标 $j$ 为 $\mathcal J$，共 $O(nv)$ 枚。用[未来目标的小立方体](scatter.md#一段内的目标)，边长 $\max(1,\lfloor Rv^A\rfloor)$，$A$ 固定且充分大。每个小立方体 $c$ 内的目标共用一枚代表位置的平滑 $A_c$，记 $c(j)$ 为 $j$ 所属格。各立方体与代表点可预先确定，共不超过 $C v^{-3A}$ 枚。仍有[平方误差及截断 (2)](scatter.md#一段内的目标)和
$$
    \|A_c\|_{p,\nu}+\|\overline A_c\|_{p,\nu}
                           \lesssim_p m,\qquad
                             m=b v^{-1-3\eta}.
$$
这里估计的是每个 $j$ 在 $D(j,v)\cap D_0$ 的平方误差。取上界时可将代表点平滑的三阶量积分扩大到整个 $D_0$，不要求其它时刻也有与原点相同的预测误差。

对每枚开关 $T$ 分别作如下选择。令
$$
  H=b^2 v^{-1+\delta/4},\quad
  U_{ck}=\min(1,(|K_{T A_c k}|/H-1)_+),\qquad
  N_c(s)=\int_{D_0\cap[0,s]}\sum_k\omega_k^{3/4}U_{ck}\,dt .
$$
被积函数取时刻 $t$ 的值。取 $\psi$ 为 $[0,1]$ 值的分段线性函数，在 $[0,1/2]$ 为一，在 $[1,\infty)$ 为零，其间为直线。写
$$
        L_{ck}=U_{ck}\psi(N_c/(n v^{2-\delta})).
$$
对所有代表点对 $c,d$，将以下两套非负系数放入表中，
$$
   \boxed{\quad
      a_{cdk}^{\,\pm}
       =\omega_k^{7/8} L_{ck} L_{dk}
            \left(\pm\frac{B_{cdk}}
                      {\max(|B_{cdk}|,R^{-100})}\right)_+ ,
       \qquad B_{cdk}=\mathcal T(T,q_k;A_c,A_d).
      \quad}                                                        \tag{4}
$$
$\mathcal T$ 为[四阶交换量 (2)](exchange.md#交换量)。正负两套不同时为正。每个被积函数在 (2) 两项中都不超过 $\omega_k^{3/4}U_{ck}\mathbf1_{\{N_c<n v^{2-\delta}\}}$，故满足 (2)。两开关合计可取 $A_0=6A$。$\omega_k$ 给定时，门槛、计数和有号权均可用上述连续局部 Lipschitz 公式，不用按当前符号或阈值跳变。特别是用过去的累计表决定当前速率时，(4) 无需先知道将来的速率。

## 缩到这张表仍需支付的费用

给定两份无序对，按[开关的非负交换](switch.md#一份时钟)，
$$
               |K_{T A_c k}|\le2\operatorname{Cov}_s(\overline A_c,q_k).
$$
右端后验协方差为非负超鞅。故每个 $c$ 的 $\mathbb E N_c(\mathrm{end}(D_0))$ 至多为 $C H^{-1}Y v^{1-2\eta}=C n v^{2-2\eta-\delta/4}$，用到该块与代表位置相隔至多 $C vR$ 及[薄层行和](exchange.md#合并)。每个 $j$ 在同一档只用到有界多个块，故因 $N_{c(j)}$ 达到截断量一半而被删除的目标，跨 $v\le v_0$ 各档的期望比例至多
$$
                         C\sum_{v\le v_0}v^{3\delta/4-2\eta}.
$$
此处只按目标平均，无须对全部代表取并。其余目标在 $|K_{T A_{c(j)} k}|\ge2H$ 时 $L_{c(j)k}=1$。在小于 $2H$ 时，
$$
   |K_{Tq_jk}|^2
      \le 8 H C_{jk}
                    +4|K_{Tq_jk}-K_{T A_{c(j)} k}|^2 .
$$
用一次初值和平方误差，按单档求和除以 $Y$ 后至多付 $C\tau v^{\delta/4-2\eta}$。因此若 $D/\tau,\tau\to0$，由[开关检验 (3)](switch.md#一份时钟)，仍须有
$$
   \liminf\frac1Y\sum_{v\le v_0}\sum_{D_0,T}
       \mathbb E\int_{D_0}\sum_{k,j:\,s\in D(j,v)}
             \lambda_k L_{c(j)k}|K_{Tq_jk}|^2\,ds>0 .               \tag{5}
$$
只需 $v_0$ 充分小固定。

## 子段、符号和绝对权

取任一确定子段 $B=[r,t]\subset D_0$，以 (4) 的正套减负套累加 $W_B$，以两者相加累加 $\overline W_B$。对单套，若减去积分中各时刻的均值，结果为 $M(V_h(t)-V_h(r))$。此时再减去段末后验均值，至多多付两倍，积分中的均值项因段末已知而消去。故 (3) 直接给
$$
              \|W_B^\circ\|_p+\|\overline W_B^\circ\|_p
                                      \lesssim_p M v^\xi .
$$
若对积分完毕的系数才取绝对值，则逐项至多是 $\overline W_B$ 的系数，由[有号和的凸比较](../discovery/tilt/clock.md#一份有符号的顺序和)也得到该界。与整层的 $M(|B|/(vR))^{1-\eta}$ 界插值，得到[稀疏计数所用的子段幂](count.md#代回四阶量)。不再将每个子段放入表中，也不用对 $V_h$ 按不同子段重新减速。

在[四阶量的可预测累加](sparse.md#在各项保留小因子)中代入 $a^+-a^-$，所得系数微分项为
$\omega_k^{7/8} L_{ck}L_{dk} B_{cdk}^2/\max(|B_{cdk}|,R^{-100})$，与所需的带权绝对值每项至多相差 $R^{-100}$。整块的误差至多 $C n v R^{-100}\lesssim M b^2 v^{10}$，用 $b\gtrsim R^{-\rho}$ 及 $v\ge1/R$。因此对任意 $j,l\in\mathcal J$ 仍有
$$
 \begin{aligned}
    &\mathbb E\int_{D_0}\sum_k \omega_k^{7/8}
                    L_{c(j)k} L_{c(l)k}|B_{c(j)c(l)k}|\,ds\\
    &\qquad\lesssim_\eta M v^{-40\eta}
               (v^{\xi/8}+\tau v^\gamma)
             \big(\operatorname{Cov}_0(\overline A_{c(j)},
                                      \overline A_{c(l)})+b^2\big).
 \end{aligned}
$$
按[整格绝对权的矩界 (3)](scatter.md#一段内的目标)取切向宽度一，右侧括号对 $j,l$ 的合计为 $O(M^2)$。在[交换后的 Cauchy (4)](exchange.md#交换量)中将每枚 $A_j$ 乘 $L_{c(j)k}$，得
$$
       \mathbb E\int_{D_0}\sum_{j\in\mathcal J,k}\omega_k^{7/8}
                       L_{c(j)k}|K_{T A_{c(j)} k}|\,ds
                           \lesssim_\eta M^2 v^{-21\eta+\xi/16}.
$$
最后按[平方误差及截断](scatter.md#一段内的目标)回到原信号，用 $\lambda_k c_{Tk}\le(\tau b/Y)\omega_k^{7/8}$，每档至多付 $C_\eta\tau v^{\xi/16-30\eta}$，已包括 $O(1/v)$ 个块并除以 $Y$。这与 (5) 矛盾。
