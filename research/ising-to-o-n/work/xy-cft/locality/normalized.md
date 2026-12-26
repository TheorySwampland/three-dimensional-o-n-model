# 不同镜奇板的逐板自归一

**研究推导，待复核。** 三维最近邻零场自由 XY 的整层转移。取任意不重叠、按同一法向排序的平板。每板用一份任意实读数 $B_j$，关于该板中面反射为奇，宽度、位置和读数均可不同。则
$$
        \boxed{\quad E\exp\sum_j(B_j-8 B_j^2)\le1 .\quad}           \tag{1}
$$
允许先作任意有界可测截断，再取极限。结论也适用于任一磁场标度极限中各开板的真读数。与[固定形状的数值半径](../concentration/resolvent.md)相比，(1) 在二次项放宽常数，换得每步算子范数收缩，且不付端点常数。与[上确界指数](skew.md)相比，这里的二次项是同一份样本上的实际平方。

## 单步收缩

取一板。以 $X,Y$ 为两端完整格点层，$P$ 为其转移算子，与板内读数一起反射时 $(X,Y,B)$ 和 $(Y,X,-B)$ 同律。由整层反射及平稳 Markov 结构，$0\le P\le I$。定义
$$
               T f(X)=E[e^{B-8B^2}f(Y)\mid X].
$$
断言 $\|T\|\le1$。因核非负，只需取非负实单位向量 $u,v$。记
$$
\begin{gathered}
   s=\tfrac12(u(X)v(Y)+u(Y)v(X)),\qquad
   a=\tfrac12(u(X)v(Y)-u(Y)v(X)),\\
   w=e^{-8B^2}\cosh B,\qquad z=e^{-8B^2}\sinh B,\qquad
   D=1-\langle u,Pv\rangle,\qquad L=E[s(1-w)] .
\end{gathered}
$$
$0<w\le e^{-15B^2/2}$，$|z|\le w|B|$，故 $z^2\le (2/15)(1-w)$。反射平均及 Cauchy 给
$$
       \langle u,Tv\rangle=1-D-L+E[az]
              \le1-D-L+\sqrt{(2/15)L\,E(a^2/s)}.                   \tag{2}
$$
零分母处取零。对 $p=u(X)v(Y),q=u(Y)v(X)$，有
$$
       a^2/s=\frac{(p-q)^2}{2(p+q)}
                  \le(\sqrt p-\sqrt q)^2
                  \le \big(\max\mathcal V-\min\mathcal V\big)^2,
              \qquad\mathcal V=\{u(X),u(Y),v(X),v(Y)\}.
$$
最后一项至多四数的六个差平方之和。两份同型差的期望之和
$$
    2(1-\langle u,Pu\rangle)+2(1-\langle v,Pv\rangle)\le4D
$$
用 $P\ge0$。两份交叉异层差之和为 $4D$。同层差之和为 $2\|u-v\|^2\le8D$，因为
$4\langle u,Pv\rangle\le\langle u+v,P(u+v)\rangle\le\|u+v\|^2$。
故 $E(a^2/s)\le16D$，代入 (2) 即得所需收缩。

将各板算子及空隙的转移相乘，取真空配对证明 (1)。原格只须各端取整层。极限中先用支撑严格在各板内部的有限组光滑磁窗，把反射差取作读数，按平移到最近的整层端点后传到极限。一般实可测板读数由有界连续柱函数依概率逼近，取镜奇部保持收敛。指数每因子有绝对上界，故仍得 (1)。

## 反射密度与熵

给任意增权 $Q$，以 $Q_j$ 表第 $j$ 板内的边缘，$Q_j^-$ 为该板的中面镜像，$\bar Q_j=(Q_j+Q_j^-)/2$。令
$$
       \ell_j=\frac{d(Q_j-Q_j^-)}{d(Q_j+Q_j^-)}.
$$
可取反射奇版本。由 (1) 作相对熵变分，取 $B_j=\ell_j/16$，有
$$
       \boxed{\quad
        \sum_j\int\ell_j^2\,d\bar Q_j\le32\,D(Q\Vert P_{\rm 真}).
               \quad}                                              \tag{3}
$$
这里 $P_{\rm 真}$ 表原始联合律。左边逐项与两板律的平方 Hellinger 距离相差至多固定倍数。特别，对任意一列镜奇实读数 $A_j$，
$$
       \left|\sum_j E_Q A_j\right|^2
              \le32\,D(Q\Vert P_{\rm 真})\sum_j E_Q A_j^2 .
$$
同样可以逐板乘任意确定性权，或允许一个额外的独立公开参数并先条件于该参数。若参数在 $Q$ 下依赖真场，右边第一因子用相对该独立乘积律的联合熵即可。
