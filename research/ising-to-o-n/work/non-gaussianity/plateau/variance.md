# W 迫使单圈读数的方差比无界

**研究推导，待复核。** 采用[根闭迹硬命中](hit.md)的 W、可积二荷纪录、牛顿核、固定有限 $N\ge3$ 及共同子列。无须 $b_R/g_R$ 有正下界或二荷余核为零。

## 结论

固定非负非零光滑紧支窗 $v$。再选非负光滑紧支窗 $u$，在 $\operatorname{supp}v$ 的固定邻域上至少为一。对每个 $\epsilon>0$，有确定性的、有界非负连续函数 $\Phi$，只依赖单枚圈的空间占用测度 $L$ 在有限个光滑紧支窗上的读数。令

$$
          g(L)=L(u)^2\Phi(L)-L(v),\qquad
               H(v)=\frac\alpha2\sum_{a=1}^N\int v{:X_a^2:}.
$$

则按[格点圈表](../coloring/limit.md)的同一编号和单位，

$$
 \boxed{\quad
 \begin{aligned}
    \limsup_R\mathbb E\sum_\gamma g(L_{\gamma,R})^2
                                  &<\epsilon ,\\
    \liminf_R\operatorname{Var}\sum_\gamma g(L_{\gamma,R})
                            &\ge \operatorname{Var}H(v)-\epsilon .
 \end{aligned}
      \quad}                                                        \tag{1}
$$

其中 $\operatorname{Var}H(v)=N\alpha^2\iint v(x)G(x-y)^2v(y)\,dx\,dy/2>0$。每个 $\epsilon$ 只用一份 $\Phi$，固定后才送格距。两式先取热力学极限，可在实现连续圈表的共同子列上读。$\sum_\gamma L_{\gamma,R}(v)$ 在有限图为确定性常数，故第二式实际只测非负项 $\sum_\gamma L_{\gamma,R}(u)^2\Phi(L_{\gamma,R})$ 的方差。第一式则量出在单个圈上把这些非负项换回线性读数的总平方误差。

因此在这类测试上若有

$$
       \operatorname{Var}\sum_\gamma g(L_{\gamma,R})
                          \le C\,\mathbb E\sum_\gamma g(L_{\gamma,R})^2
                                                                    \tag{2}
$$

且常数与 $\Phi$ 无关，哪怕只在两边格距极限以后成立，便可排除该 W 平台。独立 Poisson 圈的相应式为等式，固定每个格点总量后这里还没有这样的上界。下文不使用 (2) 作为输入。

## 从局部乘法撤掉密度

记 $L_\gamma$ 为连续圈表。选定[一列局部乘法](../nullcone/weight.md#选取共同极限) $\mathcal B_j$，每一项是同一母窗的 $\mathcal B_r$ 在趋零半径尾部的有限凸组合。规范同[磁平方和](trace.md)。令 $F_\gamma(x)$ 为相应的局部密度极限。它只依赖 $x$ 和这一圈的 $L_\gamma$，因为被取极限的每个局部密度都如此，可取共同可测版本。由[反局部密度 (5)](hit.md#反局部密度)，在 $\lambda_*$ 下 $F>0$ 几乎处处。

取 $M\ge1$，$w(t)=\min(M,1/t)$，零处取 $M$。对单枚圈 $L$ 定义

$$
                 U_{j,M}(L)=\mathcal B_j(w(F)L,L).
$$

在单圈平方和范数 $\|V\|_{\rm circ}^2=\mathbb E\sum_\gamma |V(L_\gamma)|^2$ 中有

$$
   \lim_{j\to\infty}
       \left\|U_{j,M}(L)-\int v\min(1,MF)\,dL\right\|_{\rm circ}=0,
    \qquad
   \lim_{M\to\infty}\left\|\int v\min(1,MF)dL-L(v)\right\|_{\rm circ}=0.
                                                                    \tag{3}
$$

首式是[单圈自乘 (7)](../nullcone/weight.md#选取共同极限)。次式由 $F>0$ 及总平方和可积，或用 $\int F^{-1}d\lambda_*$ 将误差平方上控为 $C_v/M$。这里不会计算连续表中可能发散的 $\sum_\gamma L_\gamma(v)$。

## 同圈项的磁投影

固定 $M$ 和足够大的 $j$，$0\le U_{j,M}(L)\le C_{j,M}L(u)^2$，故整个无色和 $S_{j,M}=\sum_\gamma U_{j,M}(L_\gamma)$ 有有限二阶矩。在[对角染色耦合](trace.md#在所有对角无迹方向取平均)中，

$$
              \mathbb E[S_{j,M}-\mathbb E S_{j,M}\mid X]
                        \longrightarrow H(v)
                   \quad(j\to\infty)\quad\text{于二阶范数}.         \tag{4}
$$

取与该页相同的中心颜色标准正交基 $\mathcal U$。在

$$
        (N-1)^{-1}\sum_{a\in\mathcal U}
                   \mathcal B_j(D_a[w(F)],D_a[1])
$$

中，同圈项正是 $S_{j,M}$，给定圈表后不同圈项的平方范数由[带权异圈界 (4)](../nullcone/weight.md#随点的权)趋于零。按[局部密度函数的分解 (6)](../nullcone/projection.md#取值一的部分)，

$$
             D_a[w(F)]=w(1)Q_a+E_{a,w}=Q_a+E_{a,w},
$$

其中全部余项及原染色张量的余项共同与磁场独立。这里 $w$ 有界，可用该文对有限批密度像测度加全一原子后的多项式逼近，或先用简单函数。把上式代入乘积，取条件于 $X$ 的中心化均值，交叉项为零，纯余项为零，只留下高斯的中心化乘积。按[局部平方公式](../coloring/square.md#高斯局部平方的误差)再在基上平均即得 (4)。特别给出 $\liminf_j\operatorname{Var} S_{j,M}\ge\operatorname{Var}H(v)$，不需余项的乘积范数对 $j$ 一致有界。

## 送回格点

由 (3)、(4) 先选 $M$ 再选 $j$，使两处误差小于所需界并留出余量。令 $U=U_{j,M}$。在 $L(u)>0$ 时取 $U(L)/L(u)^2$，在其余处取零。这是一个非负有界 Borel 函数。用同一上界的非负连续柱函数 $\Phi_n$ 逼近之，可使在有限测度

$$
              \mathbb E\sum_\gamma L_\gamma(u)^2\delta_{L_\gamma}
$$

下几乎处处收敛。确实可数个光滑紧支窗决定局部有限测度，先按前几个读数取条件期望，再用有限维连续函数逼近及截断，抽子列即可。于是 $\sum_\gamma L_\gamma(u)^2\Phi_n(L_\gamma)$ 在二阶范数收敛到 $S_{j,M}$，单圈读数在 $\|\cdot\|_{\rm circ}$ 也收敛。两项都由 $\sum L_\gamma(u)^2$ 的高矩支配。

取足够大的一个 $n$ 得到 $\Phi$。固定 $\Phi$ 后，上述无色和及其二阶矩、单圈读数和 $L(v)$ 之差的平方和均值，都由[按同一编号的极限](../coloring/limit.md#同一份编号)及高矩截尾从格点传来。利用有限图的总量恒等式即得 (1)。
