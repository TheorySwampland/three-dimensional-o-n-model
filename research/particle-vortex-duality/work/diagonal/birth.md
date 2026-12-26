# 在真实整数流中试加闭桥的方差下界

**研究推导，待复核。** 采用[真实物质 Fourier 流](matter.md#有限格与极限)，固定 $\kappa>0$，格点电荷 $g\downarrow0$，站点势吸收跳跃对角后写为
$$
                (3-a g^2)y+\kappa g^2 y^2,\qquad y=\rho^2 .
$$
允许 $a$ 随 $g$ 在一个固定紧段内变化，特别允许总裸质量平方 $-2ag^2$ 为负。先取每个固定 $g$ 的热力学极限。假定
$$
          a_*=(8\kappa+1)G_*,\qquad
             0<\eta\le a_*-a\le D,\qquad
          \limsup_{g\downarrow0}\limsup_{n\to\infty}E y_0\le2G_* .
                                                                    \tag{1}
$$
$n$ 是环面边长。最后一条在冻结 GG 中心加非负质量的各层成立，由[中心二矩](counterterm.md#对紫外局部律的后果)及[径向 FKG](../gauge/limit.md#热场的全律)。只要有这一均值上界，无须先验的标量相关长度。

## 结论

令 $\Gamma_g$ 为实际模型中整数物质流 $I$ 的协方差，$K^{(s)}$ 取[自由复标量键角 Hessian (3)](polarization.md#自由标量的格步计算)。对每一热力学极限，按二次型有
$$
   \boxed{\quad
         \Gamma_g(v)
             \ \ge\ (v,K^{((a_*-a)g^2)}v)
                                      -o(g^{-1})\|dv\|_2^2 .
          \quad}                                                    \tag{2}
$$
$v$ 为实有限支撑键表。误差系数可在全部 $v$ 同用。这里 $d$ 为外差分。这是对磁通方差**亏损**的下界。另一方向见[有限程比较](noise.md)。

## 停留时间、绕数和插入率

在环面使用[正整数流表示 (1)–(2)](variation.md#正整数流表示)，并如[停留时间的构造](hop.md#每次访问附一段停留时间)把各站标量平方 $y$ 写成包括无步圈在内的总占时。因 $a$ 不要求为负，以参数四代替该构造的 $3+\nu$ 作为参考，另乘
$$
       \exp\left[(1+a g^2)\sum y_x-\kappa g^2\sum y_x^2\right] .
$$
参考 Poisson 的有步圈总强度有限，含每步参数四的时间积分。无步圈占时可直接用独立指数变量。站点单纯形积分仍精确。要求总整数流 $I$ 绕数为零，可有单圈绕接。

为了在插入时保留调和模式，不先做完[周期 Gaussian 和](variation.md#正整数流表示)。若 $I=d^* S$，把整数填面 $S$ 各方向分量分别求和再除 $n^2$，所得三维向量模整数记为 $\sigma(I)$。选择另一张整数填面只改变整数，因为闭的整数二链在三环面上由三张坐标整层及三胞的边界生成。另取
$$
            H\in \mathbb Z^3+\sigma(I)
$$
用计数测度，并在圈权中乘
$$
             \exp\{-g^2[(I,G_n I)+n|H|^2]/2\}.
$$
这就是实际模型；$G_n$ 逐键方向取周期 Laplace 零均值逆。下文每次只加无绕数的圈 $\gamma$。给它选局部整数填面，记相应实代表 $\sigma_\gamma$，更新 $H\mapsto H+\sigma_\gamma$，这在前后两个纤维间一一对应。

写 $l=L(\gamma)$ 为步数，$L_x^\gamma,T_\gamma$ 分别为占时和总时间，$j_\gamma$ 为圈流。将该圈的插入率相对于每根闭路的
$$
             d\zeta(\gamma)=\frac{6^{-l}}l
                        \prod_{i=1}^l (3e^{-3s_i}ds_i)
$$
计算。此处只在指定步数范围插圈，可以使用三的时间率。置
$$
   V(\gamma,\gamma')=
        2\kappa g^2 (L^\gamma,L^{\gamma'})
       +g^2 (j_\gamma,G_n j_{\gamma'})
       +g^2 n\,\sigma_\gamma\cdot\sigma_{\gamma'} .
$$
在给定整份背景 $\mathcal B$ 时插入密度为
$$
    r_\gamma(\mathcal B)=
      \exp\left[
       a g^2 T_\gamma-\tfrac12 V(\gamma,\gamma)
          -2\kappa g^2 (L^\gamma,y)
          -g^2\{(j_\gamma,G_n I)+n\,\sigma_\gamma\cdot H\}
      \right].                                                     \tag{3}
$$
直接取前后权比即得。特别 $r_{\gamma'}(\mathcal B+\gamma)=
r_{\gamma'}(\mathcal B)e^{-V(\gamma,\gamma')}$。


## 一个居中的试验量

取固定 $0<\delta<D_1<\infty$。只对满足下列条件的圈作插入，
$$
        \delta\le g^2 l\le D_1,\qquad
        T_\gamma+\|L^\gamma\|_2^2+(j_\gamma,G_n j_\gamma)
                                                    \le C_1 l .
                                                                    \tag{4}
$$
$C_1$ 取充分大固定常数。固定 $g$ 后，$n$ 可取到所有这些圈在一盒内提升到无限格，且 $n|\sigma_\gamma|^2\le1$；最粗的 $O(l^2)$ 面积界已足够。记此集为 $\mathcal C$。在此集上
$$
          c_{\delta,D_1}\le E r_\gamma,\qquad
                       E r_\gamma^2\le C_{\delta,D_1}.              \tag{5}
$$
首式按 Jensen 用 $E I=E H=0$ 及 (1)。第二式在平方后丢掉非正的占时交叉项，将 $I,H$ 的线性项用 $2j_\gamma,2\sigma_\gamma$ 完全平方。移位后高斯权的配分与原配分之比不超过一。确实把周期和回到[实面与整数流的公式](variation.md#正整数流表示)，此比就是在未改变标量积分的原模型中插入一条模一的 Wilson 字符 $e^{2i(j_\gamma,b)}$。因 $j_\gamma$ 绕数零，原来对 $I$ 的绕数约束不变。完全平方所余代价由 (4) 控制。

令 $Q_\gamma=(j_\gamma,v)$，$\mathcal C$ 内实际出现的每一圈都按编号计数。对实 $v$ 定义
$$
        U=\sum_{\gamma\in\mathcal B\cap\mathcal C} Q_\gamma
                    -\int_{\mathcal C}Q_\gamma r_\gamma(\mathcal B)
                                                        d\zeta(\gamma),
       \qquad
        D_v=\int_{\mathcal C} Q_\gamma^2 E r_\gamma\,d\zeta(\gamma).
$$
删去一枚指定圈，把它当成在其余背景上新加的圈，依 Poisson 阶乘抵消及 (3) 得
$$
 \begin{aligned}
   E U&=0,\qquad E U(I,v)=D_v,\\
   E U^2&=D_v+
     E\iint_{\mathcal C^2} Q_\gamma r_\gamma Q_{\gamma'}r_{\gamma'}
           (1-e^{-V(\gamma,\gamma')})\,d\zeta(\gamma)d\zeta(\gamma').
 \end{aligned}                                                       \tag{6}
$$
具体对任一测试 $Y$，$E UY$ 为
$\int Q_\gamma E[r_\gamma(Y(\mathcal B+\gamma)-Y(\mathcal B))]\,d\zeta$。
取 $Y=U$ 即第二式。固定体积可先算有界截断，所用混合二矩由 (5) 与加两枚圈的同一完全平方式控制。

## 整条长程相互作用的算子范数

在 $L^2(\mathcal C,d\zeta)$ 上，核 $V$ 为 Gram，且
$$
                       \|V\|\le C_{\delta,D_1} g .                 \tag{7}
$$
需要先送体积，具体对每个小 $g$ 及充分大的 $n$ 成立。分别将定义中的三项写成 $B^*B$，在另一侧估计 $BB^*$，可放开 (4) 的第二个限制。

1. 占时项按非负矩阵行和，去掉 $2\kappa g^2$ 后至多
   $\sum_l p_l(0) E T_\gamma^2/l\le C\sum_{l\le D_1/g^2} l^{-1/2}\le C/g$。
   这里 $p_l(0)$ 为普通最近邻回返概率，环面已足够大。
2. 对流项，$\int j_\gamma\otimes j_\gamma\,d\zeta$ 是平移不变算子。按[闭桥界 (2)](walk.md#结论)，乘子除以 $\Lambda(p)$ 后范数至多 $C\sum_l p_l(0)l\le C/g$。总键流均值为零的每枚闭路没有零频问题。这里保留了 Coulomb 核的符号，逐位置取绝对值会丢掉此估计。
3. $\sigma_\gamma$ 的三个分量是有向投影面积除以 $n^2$。每个面积的桥二矩至多 $C l^2$。例如在方向 $i,j$ 上它是闭路的 $\sum S_k^i \xi_{k+1}^j$，两半各自从原点走，未约束半程为鞅和，按[半程比较](walk.md#半程与自交)即得。故 $n\int |\sigma_\gamma|^2 d\zeta\le C \sum_l p_l(0) l$，其中根点数 $n^3$ 正好抵消分母。

(4) 还使 $V(\gamma,\gamma)\le C_{\delta,D_1}$。因此逐项幂核 $V(\gamma,\gamma')^k$ 的算子范数至多
$\|V\|(\sup V(\gamma,\gamma))^{k-1}$。
事实上将单位 Gram 分量的 $k-1$ 重张量作为逐点乘入的向量，原算子张量恒等后再压回，乘子范数就是相应的对角幂开根。按指数级数得 $\|1-e^{-V(\cdot,\cdot)}\|_{\rm op}\le C_{\delta,D_1}g$。由 (5)–(6)，$E U^2\le (1+C_{\delta,D_1}g)D_v$，故
$$
                 \Gamma_g(v)\ge (1-C_{\delta,D_1}g)D_v .           \tag{8}
$$
此处 $\Gamma_g$ 暂取有限图。可对实、虚部分别用 (8) 得复方向的二次型不等式。


## 恢复自由 Hessian 的下界

在 (3) 用 Jensen，沿固定 $g$ 先送体积后，有
$$
    E r_\gamma\ \ge\
       \exp\left[
            a g^2 T_\gamma
          -\kappa g^2\|L^\gamma\|_2^2
          -\tfrac12 g^2 \mathcal E(j_\gamma)
          -2\kappa g^2 T_\gamma(2G_*+o_g(1))
            \right]                                                 \tag{9}
$$
按下极限理解。每个固定长度的闭路都可无绕提升，$n|\sigma_\gamma|^2\to0$。若 (4) 的边界出现等号，可在右边只保留取严格小于的圈，或先把 $C_1$ 在右边减一。固定 $g$ 所用长度有限，不影响有限支撑窗的求和。由[长闭桥的三个大数极限](walk.md#结论)，选足够大的 $C_1$ 后，在 $\delta\le g^2 l\le D_1$ 的普通闭桥和独立停留时间下，所留概率一致趋一，(9) 右边与
$$
           e^{-(a_*-a) g^2 l/3}
                   =\left(\frac3{3+(a_*-a)g^2}\right)^l+o(1)
$$
的差依概率一致趋零。指数在所留集上有界，$Q_\gamma$ 在单频的平方按 $l^2\Lambda(p)$ 定标后一致可积，见[闭桥矩界 (2)](walk.md#结论)。故由 Parseval、根点求和及
$\sum_{l\le D_1/g^2} p_l(0)l=O_{D_1}(1/g)$，
(8) 给自由有步圈在此长度范围上的方差下界，误差至多
$o_{\delta,D_1}(g^{-1})\|dv\|_2^2$。

所删短端及长端的自由贡献至多
$C_\eta(\sqrt\delta+e^{-c_\eta D_1})g^{-1}\|dv\|_2^2$，
直接用 $\sum e^{-c_\eta g^2 l} l^{-1/2}$。先令 $g\downarrow0$，再分别放开两端，得到 (2)。证明只在试验圈上截断长度，没有删改背景中的长圈或绕数。
