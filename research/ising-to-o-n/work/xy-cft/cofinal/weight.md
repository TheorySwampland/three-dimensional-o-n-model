# 降低逐级试验的重复费用

**研究推导，待复核。** 对[共同球谱检测](slot.md)和[局部词线性检测](select.md)均适用。记号见[固定坐标](coordinate.md)及[均方费用](cost.md)。旧级本就在后级中，若每一层都用同一权重对整个新态计费，会[自动压掉固定级的非零方向](cost.md#对旧槽重复计费的限制)。这里将后级费用降低。另给一项不依赖矩阵阶数、只比较有界局部酉词的判据。

## 不计阶数的一块估计

对两个共用矩阵空间的密度 $\rho,\sigma$，定义
$$
          u_{\rm o}(\rho,\sigma)=
            \sup_{E\ge0}
             \frac{|\operatorname{Tr}(\rho-\sigma)E|}
                         {\operatorname{Tr}(\rho+\sigma)E}
                \in[0,1],
$$
分母为零的项省略。它满足三角不等式。对每个固定 $E$，非零概率时该比值为两概率的对数差绝对值除二再取双曲正切；双曲正切在非负轴次可加。一个概率为零时按连续的单侧极限和两零时距离为零读取。对共同处理后的边缘该量不增。

取某一[级差 $T=T_{\ell n}$](slope.md#中点一阶式和二次余项)及 $t=\varepsilon_{\ell,n-1}$。在两场上各块四项条件信息均至多 $4t$。令 $u=u_{\rm o}$，$b=\min(\sqrt t,u)$。有
$$
  \begin{aligned}
        |T(\sigma)-T(\rho)|+|L|&\le C\sqrt t\, b,\\
        |T(\sigma)-T(\rho)-L|&\le C b^2 .                         \tag{1}
  \end{aligned}
$$
当 $u<\min(1/4,\sqrt t)$ 时，$L=\partial T_\rho(\sigma-\rho)$ 是[端点的矩阵熵导数](cost.md#一次真实差商)，否则取零。

证明取 $0<u<1/4$，令 $w=(\sigma-\rho)/(3u)$。由定义 $-\rho\le w\le\rho$。对任一边缘和 $|s|\le3/4$，在共同支撑上考虑 $\rho+s w$。矩阵熵沿此线段的二阶导绝对值由
$$
          4\operatorname{Tr}(w\rho^{-1}w)\le4
$$
上盖，这里只在本式中以原字母代表边缘。确实用[熵的预解积分](filter.md#补片相对熵的对称估计)，$\rho+s w\ge\rho/4$，零点 Hessian 的对数差商不超过两个逆本征值的算术平均。又 $\|\rho^{-1/2}w\rho^{-1/2}\|\le1$。故每个条件信息的二阶导有统一上界。利用两侧的非负性，在零点往正负各取 $\min(\sqrt t,1/2)$ 步，真空值至多 $4t$，得到每项沿 $w$ 的导数为 $O(\sqrt t)$，这里 $t$ 有固定上界。在活动块上取 $s=3u$ 即得 (1)。其余块直接用 $|T|\le Ct$ 即可。

## 有权量

固定 $0<\alpha<1/2$。在每一个块上可以选用下列费用中的一种。

* 用 $u_{\rm o}$ 时按上段取 $b$。对[线性仪器 (4)](select.md#严格正的线性矩阵)，每块的矩阵均有固定正下界，因此 $u_{\rm o}$ 在标记场上连续。
* 用 Bures 距离 $u_{\rm B}$ 时，令 $b=\min(\sqrt t,\sqrt K u_{\rm B})$，$K=1+\log d_{\ell n}+\log_+(1/t)$。可先按[逐槽酉](coordinate.md#连续伪距离)对齐，也可固定基。$L$ 取中点式，(1) 仍按[均方估计 (2)](cost.md#一份均方费用)成立。

定义
$$
                  \mathfrak w_\alpha^2=
                     \sum_{\ell,n}|c_\ell| t_{\ell n}^\alpha
                                                      b_{\ell n}^2 .
                                                                    \tag{2}
$$
只要每块预定的距离连续，就是连续伪距离。对任意指标集 $J$ 及 $1/2<q<1/(1+2\alpha)$，
$$
 \boxed{\begin{aligned}
     \sum_{(\ell,n)\in J}|c_\ell|
          (|T_{\ell n}(Q)-T_{\ell n}(P)|+|L_{\ell n}|)
        &\le C\left(\sum_{(\ell,n)\in J}
                  |c_\ell|t_{\ell n}^{1-\alpha}\right)^{1/2}
                                               \mathfrak w_\alpha ,\\
    |2[m(Q)-m(P)]-\sum_{\ell,n}c_\ell L_{\ell n}|
        &\le C_{\alpha,q}\,\mathfrak w_\alpha^{2q}.
 \end{aligned}}                                                     \tag{3}
$$
第一行是 Cauchy。第二行用 (1) 后，按 $b^2\le t$，
$$
       \sum |c_\ell|b^2\le
          \mathfrak w_\alpha^{2q}
              \left(\sum |c_\ell|
                            t^{1-\alpha q/(1-q)}\right)^{1-q}.
$$
两个所需的 $t$ 幂次都严格大于 $1/2$，故和有限。特别[均方差商 (5)–(6)](cost.md#一次真实差商)及[后选响应](response.md)均可把假设中的 $\mathfrak e$ 换成 (2)。证明中用 (3) 给共同的余尾，固定块上 $u_{\rm B}$ 仍至多为常数乘 $\mathfrak w_\alpha$。先选 $u_{\rm o}$ 时，活动块上用 $\sigma=\rho+3u_{\rm o} w$，相对熵由上面的 Hessian 积分上盖为 $C u_{\rm o}^2$ 即得此点。

## 只按固定词的实际差商读取

用[线性仪器](select.md)，取 $P_i,Q_i$ 收敛到同一标记场的词坐标 $x$，$a_i\downarrow0$。设 $\mathfrak w_\alpha(P_i,Q_i)=O(a_i)$，在 (2) 中不另换矩阵基。若每个固定酉词 $w$ 的真空矩差除以 $a_i$ 趋向 $v(w)$，则
$$
  \boxed{\qquad
     \lim_i\frac{2[m(Q_i)-m(P_i)]}{a_i}
       =\sum_{\ell,n}c_\ell\,\partial T_{\ell n,\rho_{\ell n}(x)}
                      \left(\sum_{w\in\mathcal W_{\ell n}}
                                           A_{\ell n,w}v(w)\right).
    \qquad}                                                        \tag{4}
$$
右边的矩阵和在每一块内先计算，再读外层的绝对可和级数。确实矩阵差商是所写词差商的固定有限线性函数，且本块在 $x$ 处的态严格正。故每个固定块都可按普通有限维熵微分。由 (3) 送截断即得 (4)。给定一对实际场时，计算 (2) 的每一项只用同一份有限线性函数下的两个矩阵态。未将相对熵估计要求在整个真面成立。

在固定 $\ell$ 上，$t_{\ell n}^\alpha$ 沿 $n$ 可求和，因而若各级 $u_{\rm o}$ 都由 $C_\ell a_i$ 上盖，重复读取这一个旧方向本身只付 $O_\alpha(a_\ell^\alpha C_\ell^2 a_i^2)$，尚不含外层的 $|c_\ell|$。这是与同权平方和的区别。对于无穷多个 $\ell$ 仍需总费用 (2)，仅逐个 $\ell$ 的上界不足。
