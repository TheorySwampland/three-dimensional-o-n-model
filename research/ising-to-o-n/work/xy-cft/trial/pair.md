# 外圈相同的比较表与全部似然比

**研究推导，待复核。** 取[两份势的分解](flux.md)及[试验的几何](color.md)。$p=p_{-k}$，$q$ 是同一不动律，$\mu=(p+q)/2$。$L$ 为不小于 $\mathscr L^2$ 的最小奇数，$\mathscr L=\log(e/d)$。设 $C_0 L^4\le R\le d^{-c_1}$，$c_1$ 固定。$A=\Lambda\setminus C$。写 $L_J=\log(p_J/q_J)$，$g_J=\tanh(L_J/2)$。

## 三种检验

取 $0<t\le1/4$，$d^{C_2}\le t$，$C_2$ 固定。定义地方坏事件 $B_i$，$i\in I$，以下任一项成立即计入。

* $p/q$ 在 $J_i=i+B_m$ 或 $i+B_l$ 的任一 $0\le l\le3L$ 上不在 $[1/2,2]$。$m=C_1 L^4$ 如[地方范围 (3)](color.md#有限范围)。
* 碰到[有限表式 (4)](flux.md#在有限表上准确消去平移差)的平移例外集，或 $|\tau_i\Pi_L^q W|>t$。

置 $B=\bigcup_{i\in I} B_i$，$D=B\cup\{|L_\Lambda|>t\}$。再令
$$
   O=\left\{a=y_A:\ \frac{\min(p_A,q_A)(a)}
                                    {\max(p_A,q_A)(a)}<\tfrac12
      \quad\text{或}\quad
      \sum_{y:y_A=a}\mathbf1_{D^c}(y)\min(p_\Lambda,q_\Lambda)(y)
                 <\tfrac14\max(p_A,q_A)(a)\right\}.
$$
$O$ 完全由远外圈 $A$ 读出。虽然用整盒概率计算表格，抽样时无需知道内部。

两边均有下列估计，可按需使用任意大固定 $M$。
$$
 \begin{aligned}
    \mu(B_i)&\le C(1+L)^C d^\rho+C d^{s\gamma_0}t^{-s}+d^M=:v,\\
    \mu_A(O)&\le C\left(R^3 v+t^{-\rho}
                                  \|g_\Lambda\|_{\rho,\mu}^\rho\right).
 \end{aligned}                                                       \tag{1}
$$
第一行分别用[距离上盖](../equator/overlap.md#实际假设和距离)、(4) 和[小势界 (1)](flux.md#势的分解)。在大盒 $J_i$ 通过时，局部事件从 $q$ 到 $p$ 只损二倍。第二行可直接在每个 $a$ 上算。$|L_\Lambda|\le t$ 的表对较大质量至少保留 $e^{-t}$ 倍给较小者。若 $p_A/q_A$ 不在 $[1/2,2]$，较大一侧的条件质量中有固定正份额不满足 $|L_\Lambda|\le t$。若所列和式不足四分之一，较大一侧同样有固定正份额落在 $D$。故 $\mu_A(O)\le C\mu(D)$。再用 $|\tanh(t/2)|\ge t/4$ 即得。整盒项可用 $C(1+R)^{a\rho}d^\rho$，也可用[体积式 (2)](../equator/sparse.md#结论)的 $C R^3(1+\mathscr L)^{a\rho}d^\rho$，后者需给足后续 $O(\mathscr L)$ 步。

## 结论

无须对整表有任何先验重叠。在每个给定 $M$ 下，存在 $N$，$\mu_\Lambda(N)\le d^M$，使
$$
  \boxed{\quad
     \{|L_\Lambda|>C_3(1+R)^3t\}
           \ \subset\ B\cup\{y_A\in O\}\cup N .
       \quad}                                                       \tag{2}
$$
这里 $C_3$ 可以固定，$d$ 的门槛允许依赖 $M$。

先看正尾，$y$ 取 $p_\Lambda$ 限在 $B^c$ 和 $y_A\notin O$ 的子概率。给定 $y_A=a$ 后按
$$
    \mathbf1_{\{y'_A=a\}}\mathbf1_{D^c}(y')
                    \min(p_\Lambda,q_\Lambda)(y')
$$
归一抽 $y'$。这样得到一份表对测度 $\xi$，$y'$ 的整表边缘至多两侧整表概率各自的四倍。$y$ 在每个 $J_i$ 上的边缘至多 $2q_{J_i}$，在整表上至多 $p_\Lambda$。于是用[本侧的双向比较 (2)](orbit.md#一侧两份典型样本)给 $p$ 的对数差作上界，另用[单向下界 (2)](bound.md)在[极限代表](orbit.md)上给 $q$ 的差作下界。除 $\xi$ 质量至多 $(1+R)^C e^{-cL}$ 外，
$$
    L_\Lambda(y)-L_\Lambda(y')
           \le \sum_{i\in I}\delta\big(\tau_i(F_{3L}-F_{3L}^*)\big)
                                          +(1+R)^C e^{-cL}.
$$
两表都通过地方检验。[截断平移差消去 (5)](flux.md#在有限表上准确消去平移差)使和式至多 $2|I|t+C R^3e^{-cL}$。又 $|L_\Lambda(y')|\le t$，故正尾超界的 $y$ 无论抽到哪份比较表都只能落在上述例外对中。其 $p$ 概率至多 $(1+R)^C e^{-cL}$。

负尾从 $q_\Lambda$ 抽 $y$，$y'$ 的做法不变。用 $q$ 自身的上界和实际 $p$ 的试验下界，在同一个 (5) 中取相反号，无须颠倒 $\sharp$ 的参照。两个尾上 $\mu$ 分别至多 $p,q$。因 $L\ge\mathscr L^2$，例外费用小于任意固定 $d^M$，得到 (2)。
