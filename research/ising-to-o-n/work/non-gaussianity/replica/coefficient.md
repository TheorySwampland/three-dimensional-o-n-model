# 稀少的同号标记之后，另一根同号探针的相对误差

**研究推导，待复核。** 有限零场铁磁单位球面图，$N\ge2$，$z=s^1+\mathrm i s^2$。允许[实横场的稳定背景](../../continuity/cone-source.md#两个独立荷源及定向作用)，但须保留平面转动及固定反号源以后的同号实稳定逼近。取非负窗 $W$，记
$$
    Z(p)=\left\langle e^{z_p+\bar z_W}\right\rangle,\quad
    V(p,W)=\langle z_p\bar z_W\rangle,\quad
    S_W(p,p)=V(p,W)^2-\tfrac12\langle z_p^2\bar z_W^2\rangle .
$$
给定任意非负 $p_1,\ldots,p_k$，$P=\prod_i z_{p_i}$，要求 $A=\langle P\bar z_W^k\rangle/k!>0$。定义
$$
          Z_P(v)=\frac{\langle P e^{z_v+\bar z_W}\rangle}{A} .
$$
以下上界均**不含 $A^{-1}$ 的损失**。

## 一个带号方向

对任意实窗 $v$，令 $\ell_P(v)=\partial_t\log Z_P(tv)|_{t=0}$，$S_P(v,v)=-\partial_t^2\log Z_P(tv)|_{t=0}$。则
$$
 \boxed{\begin{gathered}
     0\le S_P(v,v)\le S_W(v,v),\qquad
     |\ell_P(v)-V(v,W)|\le\sqrt{k S_W(v,v)},\\
     |Z_P(tv)|\le
     \exp\!\left(\Re(t V(v,W))+|t|\sqrt{k S_W(v,v)}
                                +\tfrac12 |t|^2 S_W(v,v)\right)
                               \qquad(t\in\mathbb C).
 \end{gathered}}                                                     \tag{1}
$$
特别地，$S_W(v,v)=o(1)$ 且 $V(v,W)$ 有界时，对任意固定 $k,m$，
$$
       \frac{\langle P z_v^m\bar z_W^{k+m}\rangle}{(k+m)!\, A}
                             = V(v,W)^m+O_{k,m}(\sqrt{S_W(v,v)}).
                                                                    \tag{2}
$$
常数允许依赖普通响应上界。$v\ge0$ 时 $\ell_P(v)\le V(v,W)$。若 $P=z_p^k$，也可以将 (1) 中一次项的 $\sqrt{k S_W}$ 换成 $S_W$ 所对应的前 $k$ 个根参数绝对值之和。

## 实对称矩阵的删行

先作[固定反号源的齐次稳定逼近](../traceaxis/pole.md#一个带任意纵向背景的三阶符号)，将反号源改为倒数，正、负两类背景都取严格正。在记号上令 $Q$ 为所得实齐次稳定多项式，$x$ 为严格正基点，$u$ 非负、$v$ 任意实方向，两者都只改变正源。由 [Borcea–Brändén 文中定理 5.2](https://arxiv.org/pdf/math/0607755#page=12)，
$$
           \frac{Q(x+a u+b v)}{Q(x)}
                          =\det(I+a L+b M),\qquad L\succeq0 .
                                                                    \tag{3}
$$
确实 $Q(c x+a u+b v)$ 关于 $(1,0,0)$ 双曲，因为沿 $x$ 的直线只有实根。所得 $L,M$ 实对称，$a\ge0$ 处无零，故 $L$ 半正定。这里允许 $v$ 带号，不要求 $M$ 非负。

设先给 $k$ 枚同窗 $u$ 标记。将 $L$ 对角化，特征值为 $\lambda_j$。上式取 $a^k$ 项再除以其常数项，得到
$$
       \frac{D_u^k Q(x+b v)}{D_u^k Q(x)}
         =\frac{\displaystyle\sum_{|J|=k}\prod_{j\in J}\lambda_j\,
                       \det(I+b M_{J^c,J^c})}
                {\displaystyle\sum_{|J|=k}\prod_{j\in J}\lambda_j}.
                                                                    \tag{4}
$$
其中只改正源，所以齐次化时的单项式不产生导数。按右侧的权取随机 $J$，一次导数与 $\operatorname{tr}M$ 的差为 $-\mathbb E\sum_{j\in J}M_{jj}$，模至多 $\sqrt{k\operatorname{tr}M^2}$。也至多 $M$ 的前 $k$ 个最大奇异值之和，由谱分解后投影的对角权介于零一且和为 $k$ 即可。对数二阶导数的相反数为
$$
        \mathbb E\operatorname{tr}(M_{J^c,J^c}^2)
                           -\operatorname{Var}\operatorname{tr}(M_{J^c,J^c}).
$$
它非负，因为 $D_u^k Q$ 仍为齐次稳定多项式，且不超过 $\operatorname{tr}M^2$。这已经证明了同窗情形的首行。

对任意 $k$ 枚正标签，不必有多元行列式表示。每新加一枚正标记，以当前的 $Q$ 重作 (3) 并在 (4) 取 $k=1$。设一次导数的变化为 $\Delta$，两次对数曲率的差按原来减新记为 $D$。则
$$
            \Delta^2\le \mathbb E M_{jj}^2
                 \le \mathbb E[\operatorname{tr}M^2-
                             \operatorname{tr}(M_{j^c,j^c}^2)]\le D .
$$
因此沿任意正标记表，所有一次增量的平方和至多最初的曲率。Cauchy 给 (1)，更精确地可以把一次误差中的 $S_W$ 换成 $S_W-S_P$。此处并未从同窗的逐数值不等式直接取多元系数。

最后，任意实 $v$ 的一元多项式沿 $b$ 可以写成一次因子 $1+b\mu_j$ 的乘积，$\mu_j$ 实。用 $|1+z|\le\exp(\Re z+|z|^2/2)$ 即得 (1) 的整函数界。取有限图极限与背景到零，按局部一致收敛传导数；正分母按假设保留。前 $k$ 个根参数可按模排列，非零者取极限，缺位补零。由 (1) 的曲率，每个二阶以上固定阶的对数导数都至多相应的阶乘常数乘 $S_W$ 的阶数一半次幂，故得 (2)。

## 原图中的一批桥

取 $P=z_0^k$。在从 $0$ 到 $W$ 的 $k$ 条指定普通桥上，按总质量 $A$ 归一，$q$ 为扣完这些桥以后余下的平方半径，余图磁窗仍含实际半径。则
$$
     \ell_P(v)=
                \mathbb E_{\rm 桥}\langle z_v\bar z_W\rangle_q .
$$
实际上所有负端相同，接法等权，先读完 $k$ 条指定桥即得。特别，在[非消失普通振幅分支](../summable/loss.md#在一段上读出二荷比)，$N\ge3$，取 $r\ll s$，$W$ 为半径 $s$ 上的非负光滑壳窗，按 $V(0,W)=1$ 归一，$v$ 是半径 $r$ 内的任意固定形状光滑概率窗。若 $c_s/c_r\to1$，则由[两弱端的极限](../arrival/ratio.md#结论)，
$$
               V(v,W)\to1,\qquad S_W(v,v)\to0 .
$$
故即使 $A$ 趋于零，给定 $k$ 条从同一真点到远窗的桥后，追加任意固定条数的 $v$ 到 $W$ 的桥，平均质量仍趋于一。也允许不同的非负起窗，按有限次极化即可。这个结论没有把新桥的起窗换成真点。
