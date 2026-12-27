# 柱漂移可按相对任意阶由解析向量替换

**研究推导，待复核。** 三维临界自由 XY 的一份磁聚点。用[整闭包的解析性](valuation.md)和[共同配对](../taylor/metric.md)。以下给出原有限维形式漂移的一份解析替代。实际样本代入后的余项另列。

## 解析替代与相对配对

仍写 $F\in R^r$，$I_F=(F)R$，$\overline{I_F}=(h)R$，$h$ 为有限列实收敛生成元。写 $\widehat G$ 为一份共同实形式配对的对称提升，$G_0=\widehat G(0)>0$。对每个整数 $N\ge1$，存在实收敛向量 $f$ 和实解析正定对称矩阵 $G$，使
$$
 \begin{gathered}
     F-f\in \mathfrak m^N(h)R^r,\qquad
     \widehat G-G\in\mathfrak m^N,\qquad f\in(h)S^r,\\
     \boxed{\qquad
       c|h(x)|\le |f(x)|\le C|h(x)|,\qquad
       |\operatorname{skew}(G(x)Df(x))|\le C|f(x)|.
       \qquad}                                                       \tag{1}
 \end{gathered}
$$
$\mathfrak m=(x)$。不等式在小复球上成立，正定性只在实片要求。所有邻域及常数允许依赖 $N$。从而 $f(0)=0,Df(0)=0$，$f$ 的零集为[原约化驻定集](reduced.md)。任意一元实或复形式弧 $a$ 以原点为基，有
$$
        \operatorname{ord}(F-f)(a)
          \ \ge\ \operatorname{ord}F(a)+N\operatorname{ord}a .
                                                                    \tag{2}
$$
零弧按两边都消失解释。$F\equiv0$ 时取 $f=0$ 即可。以下设 $F\not\equiv0$。

## 只近似配对后的系数

从[在全部有限复弧上取商](../taylor/metric.md#全部有限弧上的同一配对)有
$$
            \operatorname{skew}(\widehat G\,DF)\in(h)R
$$
逐元素成立。具体地，反对称各项被任一杀掉 $I_F$ 的有限局部复弧杀掉。由[复弧整依赖](../weakform/jet.md#证明解析上盖)正是属于 $\overline{I_F}$。写 $F=U h$，$U$ 是实形式的 $r\times q$ 矩阵。乘法法则给
$$
        \operatorname{skew}(\widehat G\,U\,Dh)=0\pmod {(h)} .
$$
注意这里把未知的 $U$ 放到了导数外面。定义有限 $S$ 模的线性映射
$$
      S^{r\times q}\longrightarrow (S/(h))^{r\times r},\qquad
            L\longmapsto\operatorname{skew}(L\,Dh)\bmod(h) .
$$
其核的完成就是形式核，因而可在核中取 $L$ 与 $\widehat G U$ 同至 $N-1$ 阶。只须把一组有限收敛核生成元的形式乘子截断，最后作实对称于共轭的平均。取 $G=[\widehat G]_{N-1}$，在原点附近可逆。令
$$
                      f=G^{-1} L h .
$$
则 $G^{-1}L\equiv U\bmod\mathfrak m^N$，且 $\operatorname{skew}(G Df)\in (h)S$。这给所需的形式比较以及 $|\operatorname{skew}(G Df)|\le C|h|$。

## 生成元与解析向量的比较

记 $H=(h)R$。对充分大 $d$ 有 $H^{d+1}=I_F H^d$。确实每个 $h_i^{m_i}$ 由整依赖式可写到 $I_F H^{m_i-1}$ 中，任何总次大于 $\sum_i(m_i-1)$ 的乘积都含有这样的一段。利用 $F-f\in\mathfrak m H$ 逐元素成立，得
$$
                H^{d+1}=(f)H^d+\mathfrak m H^{d+1}.
$$
Nakayama 引理作用于两者的商即得 $H^{d+1}=(f)H^d$。两个理想都是解析理想的扩张，完成忠实平坦，故这份等式在 $S$ 中已经成立。对 $h$ 的全部 $d+1$ 次单项式取上盖，给 $|h|^{d+1}\le C |f|\,|h|^d$。这就完成 (1)。由[弧上等阶 (2)](valuation.md#结论)和形式比较得 (2)。

这里沿用 Ising [解析配对的选取](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Analysis/Rigidity/Arc/Criterion.lean)中的复弧检验。已有整闭包的解析生成元后，构造 $L$ 可完全用线性方程，无需对 $F$ 解一份收敛的非线性方程。

## 真实代入

在无非磁三次正底的基点取[实际等比轴 (3)](../taylor/chart.md#时间尾占优时不丢掉步)，柱增量 $\xi_i=x_i-x_*$，一步 $u_i$，时间尾 $s_i$。则 (1) 的**同一份** $f$ 满足
$$
    \boxed{\qquad
       |u_i-f(\xi_i)|\le C|\xi_i|^N|f(\xi_i)|
                   +C_m\big(|\xi_i|^m+s_i^{m/2}\big)
         \qquad(m\ge1).
        \qquad}                                                     \tag{3}
$$
近邻真不动律也有同一式，$u=s=0$，允许非磁三次正底，见[不动律的展开](../extended/fixed.md)。常数和起用门槛可依 $m$。第一项的常数可以只依赖 $f$。确实，把 $F-f$ 表为 $(U-G^{-1}L)h$，先把系数矩阵截断到 $m$ 阶，在对应该 $m$ 的充分小邻域内其范数受 $(1+\|[U-G^{-1}L]_N\|_{\rm coeff})|\xi|^N$ 控制。其余项截断误差只要 $O_m(|\xi|^m)$。由 (1) 即得。

特别地，真实峰上若 $|u_i|\gtrsim|\xi_i|^{m_0}$ 且时间尾不大于步的固定倍数，则 $u_i=f(\xi_i)+o(|u_i|)$。尚未在 $|u_i|$ 小于所有柱距幂的地方得到相对估计。(1)–(3) 也不意味着原 $F$ 收敛。
