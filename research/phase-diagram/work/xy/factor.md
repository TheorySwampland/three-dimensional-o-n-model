# 整张时间表条件下的二点分解成两端随机系数

研究推导，待复核。假设三维最近邻零场 XY 有 $\beta_\chi<\beta_c$。取假设开温带中几乎每个 $\beta$。普通全格点积写作 $G$，真空的电缆时间律为 $P$。$G_u$ 指[实际的条件自由点积](logline.md)，$L_x=dQ_x/dP$ 为[普通单源的整表密度](equivalent.md#结论)。记 $R=|x-y|\ge2$，最大范数。

## 结论

存在常数 $c>0$，对每个固定 $1\le q<\infty$ 有
$$
        \boxed{\qquad
             \left\|\frac{G_u(x,y)}{G(x-y)}-L_x L_y\right\|_{L^q(P)}
                         \le C_{\beta,q} R^{-c/q}.
                 \qquad}                                          \tag{1}
$$
因而所有正阶矩范数都至多是普通二点的固定倍数。给定时间表后单个点的系数可以很小，但在 $P$ 下严格正且归一成均值一。对 $p>1$ 取[普通点积的严格幂](endpoint.md#结论)，有
$$
                 0\le\operatorname{Cov}_P(L_x,L_y)
                         \le C_{\beta,\epsilon} R^{-p+\epsilon}
                                      \qquad(\epsilon>0).
                                                                    \tag{2}
$$
特别 $G_u(x,y)/G(x-y)$ 的分布在距离趋于无穷时收敛到两份独立的 $L_o$ 之积。这里的正阶矩也都收敛。时间律混合，见[固定根的磁化率](logline.md#固定根的磁化率)，局部有界测试的混合可用 $L^2$ 逼近推广到本结论所需的任意两个固定位置的平移测试。本文采用普通温度预算，未在临界点得到上述分解。

## 中间时间表可舍去

以 $D_s(i)$ 表 $i+Q_s$ 内所有边，取
$$
          l=\lfloor R^{1/10000}\rfloor,\quad T=\lfloor R^{1/100}\rfloor,
           \quad D=D_l(x)\cup D_l(y),\quad B=D_{\lceil R^{10}\rceil}(x).
$$
有限披露集 $E$ 上的混合核仍记为 $G_u^E$，未披露边使用普通强度。定义
$$
       K=\frac{G_u(x,y)}{G(x-y)},\qquad
        K_E=\mathbb E_P[K\mid u_E]=\frac{G_u^E(x,y)}{G(x-y)}.
$$
先证
$$
                         \|K-K_D\|_2^2\le R^{-1/10000+o(1)} .
                                                                    \tag{3}
$$
在 $x+Q_{\lceil R^{10}\rceil}$ 中只读内部热核所得的自由二点不超过全格条件二点，平均不小于相应普通小盒自由二点，由[图增大时的随机序](quenched.md#先验条件尾与增大图)。普通小盒与全格的误差由[普通链的触面上界](inside.md#带根闭迹与内部二荷)的同一证明至多为 $C R^{-10}$，这里只需对六个删去面分别用距离至少 $R^{10}/2$ 的镜像点积。有限盒热核读数是 $u_B$ 的函数。因未归一读数在 $[0,1]$ 内，且 $G(x-y)\gtrsim R^{-2}$，按条件期望的最小均方误差即得 $\|K-K_B\|_2^2\le C R^{-6}$。

对 $u\sim K_D P_B$ 和 $v\sim K_B P_B$ 用[外圈有序耦合 (11)](equivalent.md#外圈的均方代价)。在 $D$ 上相同，$u\le v$，并且
$$
                  \sum_{e\in B}\Pr\{u_e\ne v_e\}
                                \le C_\beta \log^C(2R)
                                                                    \tag{4}
$$
由[单边时间均值 (7)](cable.md#逐边均值的费用)及[逐对温度预算 (1)](direction.md#结论)。同样有
$$
                   \|K_B-K_D\|_2^2=\mathbb E[K_B(v)-K_B(u)] .
$$
逐边改回 $u$。对 $e=ij\in B\setminus D$，每次代价至多为
$$
      C(1+\tau_e(v)^{-3/2})
          \frac{G_v^B(x,i)G_v^B(y,j)+G_v^B(x,j)G_v^B(y,i)}{G(x-y)}
                         =:W_e(v).
$$
这是[热核单边式 (4)](envelope.md#热核的单边和割边)及单调性。对任意固定 $1\le q<\infty$，用 Hölder、时间倒数的指数尾和[逐对高矩 (1)](direction.md#结论)，得
$$
                         \|W_e(v)\|_q\le R^{-1/10000+o(1)}.
                                                                    \tag{5}
$$
核的矩上界用于混合图只需 Jensen，密度 $K_B$ 也至多付任意小幂。若 $e$ 到一端距离不超过 $R/\log^3(2R)$，用[相对差分 (2)](direction.md#在多项式小的量级上插值)将较远端普通点积与分母相消，较近的距离至少为 $l$，故其实有 $l^{-p+o(1)}$。其余情况两个普通点积相乘至多 $R^{-2p+o(1)}$。此时在假设开温带内可用[倒数和下界](../../../ising-to-o-n/work/infrared/inverse.md#结论)及位置比较，$G(x-y)\gtrsim R^{-3/2}$，所以除后至多为 $R^{-1/2+o(1)}$。

将 (5) 乘改动概率的 $1-1/q$ 次幂再相加，按 (4) 至多额外付 $R^{30/q+o(1)}$。任取充分大的固定 $q$，再用上面的全格到 $B$ 误差，就得 (3)。

## 条件点积和单源系数的相邻行列式

简写 $A_{ij}=G_u^D(i,j)$，$\lambda_i=\mathbb E_P[L_i\mid u_D]$。对任一邻边 $e=ij$ 及另一点 $w$，有
$$
       \mathbb E_P|A_{iw}\lambda_j-A_{jw}\lambda_i|
                    \le \sqrt{2b_e(w)[G(i-w)+G(j-w)]}.
                                                                    \tag{6}
$$
这里 $b_e(w)$ 是普通[单源的能量增量](../../../ising-to-o-n/work/xy-threshold/profile.md#单位源和温度预算)。

事实上在相同混合图上用[有限图行列式 (1)](../../../ising-to-o-n/work/infrared/sharpness/charge.md#结论)，额外点取 $z$，得到
$$
     |A_{iw}A_{jz}-A_{jw}A_{iz}|^2
       \le 2\operatorname{Cov}^{D}(C_{i-j},C_{w-z})\,c^{D}(i+j-w-z).
$$
$C_d=\cos(d\cdot\theta)$，$c^{D}$ 为混合图的整数荷矩。可先在普通 XY 细分图使用该式。按 $P$ 平均，混合图协方差的期望不超过普通协方差，因为两个条件均值都是 $u_D$ 的递增函数，时间表正关联。第二因子平均恢复普通荷矩，至多为两种普通点积配对之和。用 Cauchy，除以 $G(w-z)$，送 $z$ 远去用[窗口密度极限 (4)](equivalent.md#有穷窗密度)及 Fatou 得 (6)。

取 $i,j\in x+Q_T,\ w\in y+Q_T$，或交换 $x,y$，则
$$
          \mathbb E_P\frac{|A_{iw}\lambda_j-A_{jw}\lambda_i|}{G(x-y)}
                      \le R^{-1/2+o(1)}
                                                                    \tag{7}
$$
由[单源逐点预算及相对差分](direction.md)和 $G(x-y)\gtrsim R^{-2}$。这些点、边共至多 $C T^6$ 个组合。故除了 $O(R^{-1/10})$ 的概率，所有 (7) 里面的比值都不超过 $R^{-3/10}$。

## 从小盒外向根传递

有两个只需在外部检查的估计。首先，对任意 $x'\in x+\partial Q_T,\ y'\in y+\partial Q_T$，都有
$$
                         A_{x'y'}\ge (1-O(R^{-1/200}))G(x-y).
                                                                    \tag{8}
$$
把 $D$ 全删得到更小的点积。从普通图出发逐条删去 $D$，每条代价至多为两种端点点积配对之和的固定倍，按[单边式](envelope.md#热核的单边和割边)的普通边版本。较远的一支由[相对差分](direction.md#在多项式小的量级上插值)放大到 $C G(x-y)$，较近一支至多 $C/T$。故总相对代价至多 $C l^3/T$。再用相对差分将普通 $G(x'-y')$ 与 $G(x-y)$ 比较即可。

其次，除了 $O(R^{-1/200})$ 的概率，同一批全部面点有
$$
                           |\lambda_{x'}-1|,\ |\lambda_{y'}-1|
                                        \le R^{-1/400}.
                                                                    \tag{9}
$$
由[单源耦合 (1)](cable.md#结论)及 (4) 所用的窗口密度，每个面点的 $\mathbb E|\lambda_{x'}-1|$ 至多是 $C\sum_{e\in D}b_e(x')$，按[单源的逐点上界](direction.md#结论)至多 $l^3 T^{-3} R^{o(1)}$。对至多 $C T^2$ 个面点用 Markov，因 $3/10000-1/100+1/400<-1/200$ 得 (9)。

将 $D$ 内时间全部限制到 $1+\tau_e^{-3/2}\le\log^3(2R)$，外加的例外概率比 $R$ 的任意负幂都小。若 $\lambda_x\ge R^{-1/100}$，则存在从 $x$ 至某个 $x'$ 的格路，全在 $x+Q_T$ 中，路上均有 $\lambda_i\ge R^{-1/16}$。若无此路，取根所在的合格连通分量为保留集，将[割边式 (5)](envelope.md#热核的单边和割边)另一端送至无穷。因外侧每一端 $\lambda_j<R^{-1/16}$，就有 $\lambda_x\le C T^3 \log^3(2R)R^{-1/16}<R^{-1/100}$，矛盾。对 $y$ 亦同。

现在假设 $\lambda_x,\lambda_y\ge R^{-1/100}$，沿上述两条简单路依次移动两端，观察
$$
                        \frac{A_{iw}}{G(x-y)\lambda_i\lambda_w}.
$$
在 (7) 后给出的好事件上，每一步的变化量至多 $R^{3/16-3/10}$，两路总长至多 $C T^3$。到达两外面时用 (8)、(9)，遂得
$$
                     K_D\ge(1-C R^{-1/400})\lambda_x\lambda_y .
$$
若某一端太小，则 $\lambda_x\lambda_y$ 在这个事件上的积分至多 $2R^{-1/100}$。若前述例外发生，其概率至多 $C R^{-1/200}$，用[单源密度的全部正矩](equivalent.md#结论)和 Cauchy 控制乘积。合起来有
$$
                  \mathbb E_P(\lambda_x\lambda_y-K_D)_+
                                      \le C R^{-1/400}.
$$
注意 $K_D$ 的均值为一，且 $\lambda_x,\lambda_y$ 都递增，故 $\mathbb E_P\lambda_x\lambda_y\ge1$。所以反向正部的积分也有同样的界。

因为 $D$ 含各自半径 $l$ 内全部边，可用[单源的均方逼近 (2)](equivalent.md#结论)把两份 $\lambda$ 换回 $L$，乘积的 $L^1$ 误差为 $O(l^{-p/2+o(1)})$。结合 (3)，得到 $\|K-L_xL_y\|_1\le R^{-1/20000+o(1)}$。用[任意高矩的逐对上界](direction.md#结论)和 $L$ 的全部正矩，在一阶和 $2q$ 阶之间插值即得 (1)，例如可取 $c=1/100000$。

## 单源间的协方差

最后证明 (2)。以 $E=D_{\lceil R^2\rceil}(x)$，先比较 $\lambda_x^E$ 与 $\lambda_y^E$，送回 $L$ 的协方差误差由[均方逼近](equivalent.md#结论)及 Cauchy 至多为 $R^{-p+o(1)}$。在 $E$ 上耦合 $u\sim P_E$ 与 $v\sim\lambda_y^E P_E$，使 $u\le v$ 且每条边的不等概率至多为 $C b_e(y)$。于是
$$
    0\le\operatorname{Cov}_P(\lambda_x^E,\lambda_y^E)
                      =\mathbb E[\lambda_x^E(v)-\lambda_x^E(u)] .
$$
逐边用[外圈改动上界 (13)](equivalent.md#外圈的均方代价)的证明。以 $r_z(e)=1+\operatorname{dist}(e,z)$，对任意固定 $q>1$，每条边代价在 $v$ 下的 $q$ 阶范数至多 $C_{\beta,q}r_x(e)^{-p}$，此处点积矩可以使用刚证的 (1) 去除小幂。$b_e(y)\le C_\beta r_y(e)^{-3}\log^C(2+r_y(e))$。故协方差至多
$$
             C_{\beta,q}\log^C(2R)
                   \sum_{e\in E}r_x(e)^{-p}r_y(e)^{-3+3/q}.
$$
按靠近任一端及两个距离都至少为 $R/3$ 分组，在第三组再按二进距离求和。取 $3/q<p$，所得至多 $C_{\beta,q}R^{-p+3/q}\log^C(2R)$。任取 $q$ 足够大得 (2)。
