# 固定电导比的大分量全温区

沿用[大分量路径比较](saddle-path.md)的缩放约定，任意固定连通图，边强为
$$
                  N J_g/t,\qquad J\in\mathcal K\Subset(0,\infty)^E,
                              \qquad 0<t<\infty.
$$
电导比可在任意固定正紧集内变化。记 $L_{ef}(J/t)$ 为使用缩放后参数 $J/t$ 的受限鞍点响应，见[主项公式](cubic/cross.md#结论)。则对全部实际键 $e,f$，
$$
        \boxed{\quad
        \left|N\operatorname{Cov}(C_e,C_f)-L_{ef}(J/t)\right|
                        \le \frac{C}{N} L_{ef}(J/t)
                              \quad (N\ge N_0).\quad}                 \tag{1}
$$
$C,N_0$ 只依赖图和 $\mathcal K$，对整个温区统一。特别地，分量数充分大时，任意两条实际键在所有温度正关联，在同一个无割点块内且不为自环时严格正。若原图无割点且至少三个点，测量边还可以是任意点对。

此前[有缩放上界的结论](saddle-path.md)允许任意趋向零的耦合比例。这里可去掉总强度上界，只在总强度无界时使用电导比条件。关键是避免先取低温极限再取大分量极限时的严格性损失。一个逐点看起来有用的正项在 $N=\infty$ 恰好消失，须用与它同阶的两个端点项替代。

## 归一化

先处理至少三个点的无割点图。令 $\eta=1/N$，在[低温差分方程](cold-path.md#精确差分方程)中将原先的小参数改为 $t/N$。特别地
$$
     T_\eta(e,e)=-\frac{2\log g_e}{(1-\eta)t},\qquad
     V_{\eta,f}(e,e)=-\partial_{J_f}T_\eta(e,e),\qquad
     N\operatorname{Cov}(C_e,C_f)
           =\tfrac12(1-\eta)t^2\,g_e V_{\eta,f}(e,e).                 \tag{2}
$$
仍按双线性读 $T_\eta,V_{\eta,f}$。$\eta=0$ 表示固定 $J,t$ 后取鞍点，$g$ 换成 $G$，(2) 左侧换成 $L$。由[有界缩放耦合的鞍点展开](cubic/saddle.md#一致余项)此极限及固定阶 $J$ 导数均存在。

## 在低温端一致的光滑估计

对任何固定阶 $k$，可取 $t_0>0$ 及足够大的 $N_0$，使
$$
       \|T_\eta-T_0\|_{C^k(J,\,0\le t\le t_0)}
                                      \le C_k/N .                     \tag{3}
$$
同样允许对额外边在零处求导。证明如下。

令 $F$ 为自旋 Gram 矩阵，取一个根点 $o$，对其余 $n-1$ 个指标置
$$
 Y_{ij}=(F_{ij}-F_{io}-F_{oj}+1)/t,\quad
       y=\operatorname{diag}Y,\quad
       h(Y)=y^{\mathsf T}Y^{-1}y/4 .
$$
把 $Y$ 在根行列补零时，$F_{ij}=1-\frac t2 (Y_{ii}+Y_{jj}-2Y_{ij})$。在正定的 $F$ 上，相应条件恰为 $Y\succ0,\ t h(Y)<1$，并有
$$
                 \det F=t^{n-1}\det Y\,(1-t h(Y)).
$$
这就是关于根点的一次 Schur 补。记 $L_*$ 为接地根点后的电导 Laplace 矩阵。由[Gram 先验](cubic/saddle.md#约束鞍点)，略去公共常数，$Y$ 在固定正定锥上的密度为
$$
 (\det Y)^{(N-n-1)/2}
       (1-t h(Y))_+^{(N-n-1)/2}
                         \exp[-N\operatorname{tr}(L_*Y)/2].         \tag{4}
$$
$t=0$ 也照此式定义。最大化函数为
$$
       \Phi=\tfrac12\left(\log\det Y+
                      \log(1-t h(Y))-\operatorname{tr}(L_*Y)\right).
$$
在 $t=0$ 有一致非退化最大点 $Y_*=L_*^{-1}$，落在正定锥内的固定紧集。对小的 $t\ge0$ 最大点及其参数导数仍一致有界且非退化。确实，$L_*$ 一致正定，$\log(1-th)\le0$，故在 $t=0$ 的最大点邻域以外可保留统一能隙。局部用隐函数定理即可。

说明边界无一致可微性损失。对 (4) 求至多 $k$ 次 $t,J$ 导数，先取 $(N-n-1)/2>k+1$。跨过 $1-t h=0$ 的导数无边界项，每项至多增加 $N$ 的固定次幂、$Y$ 的多项式及 $h(Y)^l(1-th)^{-l}$，$l\le k$，仅在 $th<1$ 内看后一个因子。由于 $h$ 是多项式除以 $\det Y$，从 $e^{N\Phi}$ 预留固定份数的指数就能吸收所有这些负幂及原来偏离 $N/2$ 的固定负幂，并在无穷处保留固定指数衰减。故最大点邻域外各项均受统一指数小量控制。局部沿用[固定仿射空间上的一致积分](cubic/uniform.md#在固定仿射空间上作一致展开)的 Taylor 论证，或将 $Y$ 的线性源加入 $\Phi$ 后对对数积分求导。得到
$$
                    \mathbb E Y=Y_*+O_{C^k}(1/N)
$$
其中 $Y_*$ 现指当时的最大点。用 $F_{ij}$ 关于 $Y$ 的表达式，二点误差还有一个 $t$ 因子。$-\log(1-t x)/t$ 在小 $t$ 上为光滑函数，故可去掉它的表面除法，得到 (3)。$V$ 的同一结论只须多取一阶。

## 低温系数的多项式依赖

$T_\eta$ 的每个固定阶 $t$ 展开系数都是 $\eta$ 的多项式，$V_{\eta,f}$ 也如此。事实上[差分式 (5)](cold-path.md#精确差分方程)此时为
$$
 T_\eta(e,l)=T^0(e,l)+t\sum_{g=i-k}^{\to}J_g h_i
   \left[\eta V_{\eta,g}(i-\bar l,l)-b_\eta(g,l)T_\eta(g,l)\right],
$$
其中
$$
 b_\eta(g,l)=\frac1t\left[
   e^{(1-\eta)t T_\eta(g,\bar g-\bar l)}
      \operatorname{sinhc}\big((1-\eta)t T_\eta(g,l)/2\big)-1\right].
$$
每一级都只用前面各级及其电导导数，因此由递推得到。式 (3) 保证 $\eta=0$ 的系数也由该多项式取值。

取 $R>|E|+2$，用 $[V_{\eta,f}]$ 表示到 $t^R$ 的 Taylor 多项式。由 (3)，
$$
      V_{\eta,f}-V_{0,f}-[V_{\eta,f}]+[V_{0,f}]
                                                  =O(\eta\, t^{R+1}).
                                                                        \tag{5}
$$
固定 $J,t$ 考虑方括号内的多项式，取有限个不同的 $\eta=1/N$ 作插值，个数超过所用全部级的最高 $\eta$ 次数。对每个插值点，[低温路径定理](cold-path.md#定理)给出
$$
        |[V_{\eta,f}(e,e)]|\lesssim\mathcal P_t(e,f).
$$
因为只在有限个固定的 $N$ 处使用，$t/N$ 与 $t$ 在 (1) 所有路径项上各自可比。且 $\mathcal P_t\gtrsim t^{|E|}$，可由[相邻测量端点的严格转移](cold-path.md#路径的阶和电势的阶)和紧性得到，足以吸收 Taylor 余项。故对全部 $\eta\in[0,1/2]$，多项式 $[V_{\eta,f}(e,e)]$ 及其 $\eta$ 导数均有上述界。与 (5) 合并，
$$
          |V_{\eta,f}(e,e)-V_{0,f}(e,e)|
                                      \lesssim \eta\,\mathcal P_t(e,f).
                                                                        \tag{6}
$$

## 鞍点在电流抵消时仍严格

最后需证 $V_{0,f}(e,e)\gtrsim\mathcal P_t(e,f)$。取任意趋向低温的序列，使用[路径阶的约定](cold-path.md#阶的约定)，$\epsilon=\sqrt t$。这里全部式子均在形式扰动置零之后使用，$\delta_e$ 仍取转移路径中的最小代价。对每个固定插值点，[首项 (23)](cold-path.md#正首项与统一常数)给出
$$
 \begin{aligned}
 V_{\eta,f}(e,e)\equiv_{2\delta_e}{}&
       T^0(e,f)^2+\frac t2\sum_{g=i-k}J_g T^0(e,g)^2\\
   &\cdot\big[\eta V_{\eta,f}(g,g)+(1-2\eta)
     (V_{\eta,f}(i-p,i-p)+V_{\eta,f}(k-p,k-p))\big],
 \end{aligned}                                                       \tag{7}
$$
$p$ 为 $e$ 一端，边只计一次。固定 $N$ 下改用 $t/N$ 不改变阶。两边可都用 Taylor 截断，取足够多插值点，有限线性组合保持严格高阶余项。于是 (7) 在 $\eta=0$ 也成立，且 (6) 前的插值上界给 $\nu V_{0,f}(e,e)\ge 2\delta_e$。

在 $\eta=0$ 时，按 $\delta_e$ 递增归纳。能对 (7) 的首项作贡献的每个新测量对 $v$ 都有 $\delta_v\le\delta_e-1$，其首项严格正。若直接项已经严格则够用。否则取一条最小代价路径，首个中间边为 $g=i-k$，有
$$
                      1+b(e,g)+\delta_g=\delta_e.
$$
虽然 $V_{\eta,f}(g,g)$ 的系数在 $\eta=0$ 消失，但
$$
               \min(\delta_{i-p},\delta_{k-p})=\delta_g .
$$
事实上左边至多为 $\delta_g$，由[点对三角式 (11)](cold-path.md#路径的阶和电势的阶)得到。左边至少为
$\delta_e-1-\delta(e,g)\ge\delta_e-1-b(e,g)=\delta_g$，
由同页 (13) 得到。故剩下的两个端点项至少有一个提供严格正的所需首项。于是 $V_{0,f}(e,e)$ 沿该子列与 $\mathcal P_t(e,f)$ 同阶且最终为正。取反例子列即得统一下界。

由 (2)、(3)、(6) 及该下界，(1) 在低温区间得证。对余下的 $t$，所有 $J_g/t$ 有统一上界，直接用[顶点不交路径的相对误差](saddle-path.md#结论)。两个顶点的单边情况也可照用上述低温证明，此时所有转移只需直接项。一般图对实际键沿割点分块，各阶读数均精确分解，得到所述结论。

特别地，对给定图和正电导紧集，存在 $t_0>0$ 使全部整数 $N\ge2$ 和 $0<t<t_0$ 在实际强度 $NJ/t$ 下都有两键正关联。只须把上述大分量统一结论和剩余有限个 $N$ 的[低温定理](cold-path.md)合并。固定顶点数下若某些 $J_g/t$ 无界且正边之间的比值同时退化，当前的 (1) 尚未覆盖。
