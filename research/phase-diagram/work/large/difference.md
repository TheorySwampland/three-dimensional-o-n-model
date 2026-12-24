# 远点作差后的小质量界

研究推导，待复核。沿用[主部抵消](cancel.md)的全部假设与记号，$N$ 充分大。$D_0$ 的近场三点积误差本身有 $1/N$ 阶，单独换成大分量极限会影响临界平移。这里比较两个远点，共同的近场修正随之消去。

## 结论

对 $a\ne0$ 有
$$
   \boxed{\quad
    |\beta\mathcal L g(a)|
       \le C L^{70}\left(\langle a\rangle^{-2}
                              + N^{-1-1/240}\right)g(a)+C N^{-18}.
    \quad}                                                           \tag{1}
$$
在 $g(a)\ge N^{-18}$ 时可去掉末项。核心是比较两个满足此下界的 $a,a'$。以 $\Delta$ 表示由 $a$ 换到 $a'$ 的差，令
$$
     H=\min(N^{51/100},|a|_\infty,|a'|_\infty),\qquad
     r=\lfloor H/L^3\rfloor .
$$
当 $H\ge L^{20}$ 时证明
$$
   |\Delta D_0|\le C L^{70}
                    \left(H^{-2}+N^{-1}H^{-1/120}\right).             \tag{2}
$$
[主部抵消 (1)](cancel.md#结论)和该页引用的响应界可用共同的 $H,r$，因为把较大的 $H$ 减小只会减小适用盒并放宽右侧。

## 内窗的响应差

先证明
$$
        |\Delta R_{pq}|\le C L^{35}H^{-2/5}
                         \qquad (p,q\in Q_{10 H^{1/5}}).             \tag{3}
$$
这一步还允许 $g(a),g(a')\ge N^{-19}$ 和 $H\ge L^{20}/2$。由[主部抵消的第二式](cancel.md#结论)有
$$
                    |\Delta D_p|\le C L^{32}/(H\langle p\rangle)
                                             \quad(p\in Q_r).
$$
在 $p,q$ 上各用[半径 $s=\lfloor H^{2/5}\rfloor$ 的平均 (1)–(2)](average.md#结论)。两个远点的平均主项均至多 $C L^6/s$，此时 $3s\le r$。对于单次平均误差，将[响应方程 (2)](response.md#两次求导)作差。源项取 $|\Delta w_v|\le Cs/H$，$E$ 取粗界，$D$ 项用
$$
 \sum_{u\in Q_s(p)}
   \frac1{\langle u-p\rangle\langle u\rangle\langle u-v\rangle}
                \le C L ,
$$
此式用三次 Hölder 即得。因而每步误差至多
$$
            C\left(s/H+L^{33}/H+s^2/N\right).
$$
这给出 (3)，平均所用权可取相同。

再证明
$$
      |\Delta W_z^{jk}|\le C L^{36}H^{-1/5}
                           \qquad(z,j,k\in Q_{H^{1/10}}).            \tag{4}
$$
以半径 $h=\lfloor H^{1/5}\rfloor$ 的 $T^z$ 测试[三点积方程 (3)](response.md#两次求导)之差。两个 $B^{jk}$ 都有粗界，故左端至多 $C/h$。$W$ 所乘的 $g$ 换成 $G$ 花费至多 $C\varepsilon h$，$\varepsilon=C L^{30}/N$。注意 $A^{jk},\lambda^{jk}$ 不依赖远点，且 $\lambda$ 由[主部抵消 (3)](cancel.md#归纳时的局部估计)给出
$$
                \sum_{u,v}|T^z_{uv}|\,|\lambda_u^{jk}|
                                      \le C(1+h/\sqrt N).
$$
故 $\Delta D$ 和 $\Delta R$ 两项分别至多 $C h L^{32}/H$ 与 $C L^{35}H^{-2/5}$。$U$ 项也用 (3)，各个 $O(N^{-1})$ 项总计至多 $C h/N$，无须作差改进。

原点源项须用作差。除已计项外的两项为
$$
 \mathbf1_{u=0}\left[
   \frac N{g(a)}\operatorname{Cov}(C_{av},C_{jk})
                  -R_{jk}g(u-v)\right].
$$
第一项的方括号内读数可写成 $w_v R^{(a-v)}_{j-v,k-v}$，上标表示换远点。由[远端变化 (2)](cancel.md#初始界的半径)，$|w_v-1|\le C h/H$，且新远点的二点至少 $N^{-19}$，两份远点共同的尺度至少 $H/2$。平移后的标签都落在 (3) 的范围。两项作差后至多 $C L^{35}H^{-2/5}$，第零行绝对和有界，故 (4) 成立。

## 原点

以半径 $r$ 的 $T=T^0$ 测试[二点积方程 (2)](response.md#两次求导)的差。由 (3)–(4) 和[主部抵消 (1)](cancel.md#结论)，
$$
            \sum_{p,q}|T_{pq}|\,|\Delta E_{pq}|
                           \le C L^{36} H^{-1/120}.
$$
具体地，$\max(|p|_\infty,|q|_\infty)\le H^{1/10}$ 的部分用 (3)–(4) 乘绝对和 $O(H^{1/10})$。余下二进环带半径为 $s$ 时，由 $|T_{pq}|\le C s^{-4}/\langle p-q\rangle$，两指标分别求和给出
$$
     \sum_{\text{该带}} |T_{pq}|(\phi_p^{1+\omega}+\phi_q^{1+\omega})
                                                         \le C s^{-\omega}.
$$
故余下总和给出 $H^{-\omega/10}$。

对左端用[测试 (5)](response.md#对角测试的权)和 $R$ 的衰减，至多 $C L^{20}/r^2$。第零行源项由偶性及[远端变化 (2)](cancel.md#初始界的半径)至多 $C L^2/H^2$。最后，因 $g$ 与远点无关，换为 $G$ 的总误差仅为
$$
       C\varepsilon\sum_{p,q}|T_{pq}|\,|\Delta D_p|
         \le C\varepsilon L^{33}/H\le C' L^{63}/(NH).
$$
相加即得 (2)。

## 消去共同值

令 $H_0=N^{51/100}$。用[原点恒等式 (4)](../../../ising-to-o-n/work/phase-diagram/leg.md#二允许插入长边的局部方程)，(2) 意味着对所有 $|a|_\infty\ge H_0,\ g(a)\ge N^{-18}$，$\beta\mathcal Lg(a)/g(a)$ 两两相差至多 $C L^{70} N^{-1-1/240}$，因为 $51/(100\cdot120)>1/240$。

重复[不可和性求和](mass.md#用不可和性确定常数项)。取 $N^{9/4}\le R\le N^6/2$ 使 $X_{2R}\le64X_R$。存在性仍由 $cR\le X_R\le C R^3$ 倍增得到。内盒 $Q_{H_0}$ 的二点总和至多 $C H_0^2$，小于 $N^{-18}$ 的二点总和至多 $C R^3 N^{-18}$，两者之和为 $o(X_R)$。因而上述远点存在，固定一个远点，把比值记为 $\kappa$。用 $|\kappa|\le2$，同一平滑截断给出
$$
 |\kappa|
 \le C\left[ N/R^2+L^{70}N^{-1-1/240}
                   +(N+H_0^2)/R+R^2 N^{-18}\right]
 \le C' L^{70} N^{-1-1/240}.
$$
对其余尺度用 (2)，当 $H\le H_0$ 且 $H\ge L^{20}$ 时注意 $H^{-1/120}/N$ 在 $H\le\sqrt N$ 时至多 $H^{-2}$，在 $H\ge\sqrt N$ 时至多 $N^{-1-1/240}$。更小尺度取粗界。二点小于 $N^{-18}$ 时再用 $|\beta\mathcal Lg|\le2g$。得到 (1)。
