# 对称柱上两条同端路的协方差

研究推导，待复核。取[相对角根](pencil.md)的有限零场铁磁图和两张非负表 $a,b$，$N\ge3$。两张表同时沿 $X$ 加场，另取两根空轴 $Y,Z$。各个场表已经包含强度，例如 $Y_a=\sum_i a_iY_i$。记 $\partial_A,\partial_B$ 为分别将 $a,b$ 再乘 $t,s$ 后在 $t=s=1$ 取对数强度导数。
$$
   H=\operatorname{Cov}(X_a,X_b),\qquad
   K=\langle Y_aY_b\rangle,\qquad
   R=\sum_j\lambda_j^2,\qquad
   C=\operatorname{Cov}(Y_a^2,Z_b^2).
$$
这里 $\lambda_j=(1+\cosh\omega_j)^{-1}$ 是相对角根的参数。以下恒等式分离出同轴积分里不由角根直接控制的部分。

## 穿越次数

在普通实配对中，每枚外腿带标记 $A$ 或 $B$，其权分别是所在点的 $a_i$ 或 $b_i$。把两端均为 $A$ 的开路条数记为 $l$，均为 $B$ 的记为 $r$，从 $A$ 到 $B$ 的记为 $k$。所有开路在当前同向场下颜色均为 $X$，每条闭圈权 $N$，点上半度数 $d$ 包括外腿在内，分母为 $D(d)=\prod_{j=0}^{d-1}(N+2j)$。有
$$
 \boxed{\begin{aligned}
    &K=\mathbb E k,\qquad V:=\operatorname{Var}k=K-R,
                         \qquad 2K/3\le V\le K,\\
    &C=4\operatorname{Cov}(l,r),\qquad
              H=(\partial_A+\partial_B)K+C-V .
 \end{aligned}}                                                     \tag{1}
$$
而且对任意两张表，
$$
    -2\operatorname{Cov}(l,k)=V-\partial_AK
                 \ge\tfrac12\sum_j\lambda_j^3 ,
                                                                    \tag{2}
$$
$r$ 由 $B$ 的相应式给出。

确实，相对角余弦改作 $c$ 后配分比为 $\mathbb E c^k=\prod_j(1-\lambda_j+c\lambda_j)$，给出第一行前两个等式。由[给定角以后的二次下界](../../../ising-to-o-n/work/center-plane/tilt-cost.md#一端向量的代价)有 $\log\mathbb E(\cosh u)^k\ge u^2K/2$，只须将所有实场腿接到一个外角，在 $B$ 的场腿放偏移。四次项为 $(K-3R)u^4/24$，故 $R\le K/3$。

在原场上另加 $vY_a+wZ_b$，每条同端路的两端向量内积分别变成 $1+v^2,1+w^2$，穿越路仍给一。对
$$
       \log\langle e^{vY_a+wZ_b}\rangle
             =\log\mathbb E(1+v^2)^l(1+w^2)^r
$$
读出 $v^2w^2$ 系数，利用 $\langle Y_aZ_b\rangle=0$ 即得 $C$。改变原场强度使权乘 $t^{2l+k}s^{2r+k}$，故 $H=\operatorname{Cov}(2l+k,2r+k)$，$\partial_AK=\operatorname{Cov}(2l+k,k)$，同理有 $\partial_BK$ 的表达式。相减即得 (1) 末式。(2) 是[同一端的反应](pencil.md#同一端的反应)在 $c=1$ 的结论。由同一穿越路计数另有
$$
      \langle Y_aY_b Z_aZ_b\rangle
                 =\mathbb E k(k-1)=K^2-R .
$$
因此若能对 $z=Y+\mathrm iZ$ 证明带精确常数的
$\operatorname{Cov}(|z_a|^2,|z_b|^2)\le |\langle z_a\bar z_b\rangle|^2$，就会有 $C\le R$。以下判据只要求较弱的控制。

## 一次强度积分

取 $N\ge5$，三维最近邻，$m_*(\beta)=0$。按[同强场的判据 (2)](../../../ising-to-o-n/work/longitudinal-zero/symmetric.md#两个判据)用截面 $[-n,n]^2$、两端相距 $j\in[\lceil n/2\rceil,n]$ 的两张对称柱。两端同为自由，或同接无限长自由延伸。取 $a=t\mathbf1_A,b=t\mathbf1_B$，横线表示在这些 $j$ 上求和除以 $n$。由[柱端曲率](../../../ising-to-o-n/work/center-plane/tilt-cost.md#结论)，$K=o(n)$ 对强度、长度和延伸一致。故
$$
   \boxed{\qquad
        \int_{1/n}^1 \overline H(t)\,\frac{dt}t
          =\int_{1/n}^1 \big[\overline C(t)-\overline V(t)\big]\,
                                        \frac{dt}t +o(n) .
          \qquad}                                                   \tag{3}
$$
只用了 $t\frac d{dt}K=(\partial_A+\partial_B)K$。无限延伸先在相同的有限延伸上使用此式。固定 $n$ 后由正首向量极限，原始有限端面读数在 $1/n\le t\le1$ 上收敛有界。$R$ 可由上节最后一个四腿等式读取，故也可送极限。

所以若两种柱各自满足
$$
       \int_{1/n}^1 \overline{(C-V)_+}(t)\,\frac{dt}t=o(n),
                                                                    \tag{4}
$$
则普通自由居中立方盒的固定中心收敛到唯一平移不变 Gibbs 态。此处先用所引同强场判据得到平移不变性，再按[固定中心的识别](../centerstep/center.md#比较各平面)使用 [Barez 定理 1](https://hexagonmath.org/pdf/2612.07648v1#page=1) 的零磁化结论。反过来，若有中心异常，则沿子列至少一类柱在 (3) 右侧去掉 $o(n)$ 后有 $c n$ 下界。保留 $V$ 使这一必要条件比单独要求同端路协方差大更强。

## 两份配对上的符号

在任意有限图上取两份独立配对，赋副本号 $+,-$。合并编号边和编号外腿，保留配对。每个开路或闭圈称为一条轨迹，副本号沿整条轨迹相同。在点 $i$，把两支半边的一次配对称为一枚槽。总槽数 $d_i$，正槽数 $p_i$。按[局部反色匹配 (2)](../thermal/urn.md#无符号的匹配权)的等式
$$
     \frac1{D(p_i)D(d_i-p_i)}
       =\frac1{D(d_i)}\sum_{M_i}
               \frac{2^{|M_i|}}{D(|M_i|)}
           \prod_{uv\in M_i}\mathbf1_{\sigma_u\ne\sigma_v}
$$
另取槽间的部分匹配 $M_i$，$\sigma_u$ 是槽的副本号。此等式只看槽数，外腿出现并不改变它。合并时对边、两种外腿分别用指数展开的阶乘，即可回到各副本原律。

把每条轨迹看作顶点，各匹配对作为边，所得图在正权下必为二分图。擦去副本号后，每个连通分量 $U$ 的两种着色独立等概率。任选一种，记 $l_U,r_U,k_U$ 为三类开路在此分量中的**正数目减负数目**，闭圈不计入。则
$$
    C=2\,\mathbb E\sum_U l_U r_U,\qquad
    V=\tfrac12\mathbb E\sum_U k_U^2,\qquad
    V-\partial_A K=-\mathbb E\sum_U l_U k_U .                       \tag{5}
$$
这是 $2\operatorname{Cov}(f,g)=\mathbb E[(f-f')(g-g')]$ 后按每个分量独立反号。尤其
$$
   C-V=\tfrac12\mathbb E\sum_U (4l_Ur_U-k_U^2).
$$
在正项的分量里，必存在一条 $AA$ 路和一条 $BB$ 路在匹配图中相隔正偶数步。只有两条同端路直接反色接触时，给的是负项。闭圈也能传递反色，故不能将正项径直限制到两条同端路在格点图相碰的事件。尚未把这些分量的总正贡献控制到 (4)。
