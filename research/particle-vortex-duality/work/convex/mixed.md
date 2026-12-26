# 磁密度与质量的混合导数

**研究定理，推导待复核。** 采用[标量热磁压强](thin.md)的记号。$q(t,b)=P(t)-A(t,b n)$ 关于实质量平方增量 $t$ 凸、关于带符号密度 $b$ 凹。在每个参数紧集上联合 Lipschitz。下面的估计不要求先知道两个变量都可微。

## 平方可积性

分布意义下有
$$
                      \boxed{\quad q_{tb}\in L^2_{\rm loc}(\mathbb R^2).
                                  \quad}                           \tag{1}
$$
更具体地，对任意非负光滑紧支函数 $\phi(t,b)$，
$$
       \int\phi |q_{tb}|^2
          \le\frac12\int
           [\phi_{tt} q_b^2+\phi_{bb} q_t^2-2\phi_{tb} q_t q_b].
                                                                    \tag{2}
$$
证明只需在两个参数上用非负核平滑 $q$。光滑时有逐点恒等式
$$
       q_{tb}^2-q_{tt}q_{bb}
         =\tfrac12\partial_{tt}(q_b^2)+\tfrac12\partial_{bb}(q_t^2)
                                   -\partial_{tb}(q_t q_b).
$$
平滑保留两个纯二阶导数的相反符号，所以左边控制 $q_{tb}^2$。配对得平滑版本的 (2)。右边有共同界，且由一阶导数在局部 $L^2$ 强收敛趋于所写结果。左边取弱下半连续即得。

## 两类方程状态

在[热斜率例外集](thin.md#结论)之外记 $r(t,b)=q_t(t,b)$，在[平台密度例外集](plateaudensity.md#所有质量的共同例外集)之外记 $h(t,b)=\partial_b A(t,bn)$。于是
$$
                   \partial_b r=-\partial_t h=q_{tb}
                         \quad\text{在局部 }L^2\text{ 中}.          \tag{3}
$$
特别对几乎每个 $t$，磁密度曲线 $b\mapsto r(t,b)$ 在紧区间绝对连续。对几乎每个 $b$，质量曲线 $t\mapsto h(t,b)$ 同样绝对连续。由 Fubini 和一维弱导数公式即可，所引两页的连续版本保证相应切片上的逐点值无须另选。比如对第一类 $t$，
$$
        |r(t,b_2)-r(t,b_1)|
            \le |b_2-b_1|^{1/2}
                 \left(\int_{b_1}^{b_2}|q_{tb}(t,s)|^2ds\right)^{1/2}
                              \qquad (b_1<b_2).
$$
这样的估计按 $t$ 平方积分后在整个参数紧集共用。

对任意矩形 $[t_1,t_2]\times[b_1,b_2]$，还直接有
$$
 \begin{aligned}
    \int_{t_1}^{t_2}[r(t,b_2)-r(t,b_1)]\,dt
       &=\int_{b_1}^{b_2}[h(t_1,b)-h(t_2,b)]\,db\\
       &=\int_{t_1}^{t_2}\int_{b_1}^{b_2} q_{tb}(t,b)\,db\,dt .
 \end{aligned}
$$
端点不要求属于特定好集合。两边只在积分变量的几乎处处需要所写导数。第一行按 $q$ 的矩形增量给出，第二行由 (3) 的切片结论。

## 共存线斜率

对几乎每个 $t$，令 $h_\alpha$ 遍历正磁折点，$[b_{\alpha,-},b_{\alpha,+}]$ 为相应共存段。定义 $\dot h_\alpha$ 为[共存线的图导数 (3)](coexistence.md#折点集的参数化)。在每个实质量紧段 $J$ 和有界非负源段 $K$，
$$
    \int_J\sum_{h_\alpha\in K}
         (b_{\alpha,+}-b_{\alpha,-})\,|\dot h_\alpha|^2\,dt
                                 <\infty .                          \tag{4}
$$
确实磁密度在所用参数上有共同上界 $B$。这些共存段的内部互离，且 $q_{tb}=-\dot h_\alpha$ 在每段内部几乎处处成立，故左侧至多为 (2) 取 $\phi\ge1$ 于 $J\times[0,B]$ 的上界。可按有理数对的固定枚举给每个段选第一张图，故和式可测。由 Cauchy 在质量紧段及有界源段上还可用同一权控制所有共存线的绝对斜率积分。
