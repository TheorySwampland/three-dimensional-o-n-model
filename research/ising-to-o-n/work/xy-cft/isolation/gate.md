# 非共形邻场的梯度替换只用基场的空环

**条件定理，待复核。** 在[一根的两侧](../exit/moving.md#一根的两侧)及[环上双份似然](../exit/ring.md)的设定中，梯度及其余至多四次附加导数的局部化**不需要邻场的任何空环假设**。只保留基场 $P$ 的径向准备、两场各自的真实条件预测以及原来的报告光滑估计。这里暂不处理外微分原函数及所得标量势的配对。

## 两个端点的因子

沿用[分成内、环、外](../exit/ring.md#分成内环外)的 $A,B,C$，相应两份密度为 $p,q$，假设
$$
        \widetilde p=p_{AB}p_{C\mid B},\qquad
        \widetilde q=q_{AB}q_{C\mid B},\qquad
        H(p,\widetilde p)+H(q,\widetilde q)\le e ,
        \qquad H(p,q)=d .
$$
密度对共同正测度书写，$H$ 取密度平方根之差的二阶范数。置
$$
       \ell=\frac{q-p}{q+p},\qquad l=\frac{q_{AB}-p_{AB}}{q_{AB}+p_{AB}},
      \qquad v=\frac{q_{C|B}-p_{C|B}}{q_{C|B}+p_{C|B}},
      \qquad \widetilde\ell=\frac{l+v}{1+lv}.
$$
报告有高斯平滑，可取各密度严格正。取 $f$ 在 $[-1,1]$ 上二阶连续可微，记
$$
          g(t)=(1-t^2)f'(t)/2,\qquad b(t)=1-t^2.
$$
对任一只读 $A$ 的量 $u$，令 $w(B)=\mathbb E_q[v^2\mid B]$。

则
$$
          0\le w\le1,\qquad
        \mathbb E_p v^2+\mathbb E_p w+\mathbb E_q w\le C d^2,       \tag{1}
$$
而且有以下只在 $p$ 上用乘积的上界，
$$
       \boxed{\quad
       \int |u|^2|g(\ell)-g(l)|^2(p+q)
              \le C_f\,\mathbb E_p\!\big[|u|^2(v^2+w)\big]
                       +C_f e\left(\int |u|^4(p+q)\right)^{1/2}.
            \quad}                                                 \tag{2}
$$

证明 (1)。由[条件密度差 (4)](../exit/ring.md#额外的似然只在远端)，$\mathbb E_p v^2+\mathbb E_q v^2\le C d^2$。因为 $\sqrt w\le1$，
$$
             \|\sqrt w\|_{2,p_B}\le\|\sqrt w\|_{2,q_B}+d,
$$
所以 (1) 成立。这里不需要 $q_{C|B}$ 和 $p_{C|B}$ 逐赋值接近。

核心代数是
$$
          |g(\widetilde\ell)-g(l)|
              \le C_f |v|\big(b(\widetilde\ell)+b(l)\big).
$$
若 $|v|\le1/2$，用
$|\widetilde\ell-l|=|v|b(l)/(1+lv)\le2|v| b(l)$
与 $g$ 的 Lipschitz 界。其余情况直接上盖两项。因 $b$ 也 Lipschitz，故
$$
       |g(\ell)-g(l)|
           \le C_f\big(|\ell-\widetilde\ell|
                             +|v| b(\ell)+|v| b(l)\big).           \tag{3}
$$
而 $\|\ell-\widetilde\ell\|_{2,p+q}\le C e$，见[单位向量比较](../exit/ring.md#额外的似然只在远端)。结合上确界二，首项所需的平方积分乘 $|u|^2$ 按 Cauchy 即给 (2) 中的误差。

因为 $b(\ell)=4pq/(p+q)^2$，有
$$
         b(\ell)^2(p+q)\le 4p,\qquad
                         b(l)^2 q_{AB}\le4p_{AB}.
$$
第一式直接处理 (3) 的第二项，第三项在 $p$ 下也直接上盖。只剩 $q$ 下的第三项。以 $q_{AB}q_{C|B}$ 代 $q$，积分的误差至多
$$
    \int |u|^2 |q-\widetilde q|
                  \le 2e\big(\mathbb E_q |u|^4\big)^{1/2}
$$
因为两份密度在 $A$ 上边缘相同。代换后先积分 $C$，再用第二式，
$$
      \int |u|^2 b(l)^2 v^2 q_{AB}q_{C|B}
                 =\int |u|^2 b(l)^2 w\, q_{AB}
                 \le 4\mathbb E_p[|u|^2 w].
$$
得证 (2)。特别地，这里没有去掉 $b$ 后单独估计 $\mathbb E_q[|u v|^2]$。

## 原来的梯度和五阶误差

取[环上比较](../exit/ring.md#指定一枚导数)的一根 $i$，$u=u_i=\partial_i\log(q_{b_i}/p_{b_i})$。在原参数中以 $D$ 表参考小量，$d\le C D\epsilon^{-12}$，$e\le C D^8$。设 $P$ 有原来的有限带准备。$u_i$ 的小盒与 $B$ 以及 $BC$ 都隔开至少一片半径比为 $\epsilon^{-c\kappa}$ 的环，$c>0$ 固定。于是[基场低带投影](../exit/ring.md#乘积二阶矩)可分别用于 $|u_i|^2$ 与 $v^2$、$|u_i|^2$ 与 $w$。

本质是 $\sqrt w$ 在 $p$ 下与 $v$ 有同样的二阶小量和上确界一，且仍是远侧报告的确定函数。故 (2) 的右端至多 $C\epsilon^{-C_1}D^{3.7}$，$C_1$ 在固定 $K,\kappa$ 前可取定。由于两份梯度各自是 $g(\ell)u_i$ 或 $g(l)u_i$ 加[单点局部化](../exit/turn.md#平滑所给的指数)的高阶误差，原有的一阶 $D^{1.85}$ 和再微分至五阶的 $D^{3/2}$ 界保持。微分时仍只对原来两份真实函数的梯度差作高阶差商，不对 $w$ 或 $v$ 作微分。取 $f$ 为相应的固定多项式即足够。

因而[移动格距](../exit/moving.md#实验和额外输入)中的第三项只在后续另有使用处保留。此处没有从单场 $P$ 的条件屏蔽推断 $Q$ 的相应条件，(2) 同时使用了两份真实报告的贴环比较。
