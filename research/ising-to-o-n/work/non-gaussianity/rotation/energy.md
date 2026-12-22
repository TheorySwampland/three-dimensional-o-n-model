# 横向四阶比较中剩下的跳跃积分

**研究推导，待复核。** 取[球面磁链](../tensor/apply.md#结论)的正 Yukawa 混合 $G$，具有可积纪录的局部界 $G(x)\lesssim |x|^{-\rho}$，$1<\rho<3/2$。记 $L=G^{-1}$，不在逆核中乘入磁链常数 $\alpha$。取非零非负光滑紧支 $f$ 和实光滑紧支 $h$，$|h|\le C f$，记
$$
             p=G*f,\qquad q=\frac{G*h}{p},\qquad u=pq^2 .
$$
$p>0$，$|q|\le C$，两者光滑。写 $\mathcal E$ 为 $L$ 的齐次能量，$\mathcal E(u)=\mathcal E(u,u)$。将[逆核的表示](../polar/jordan.md#参考段及相互奇异)中的 $\alpha$ 因子去掉，记
$$
        \widehat L(\xi)=\kappa+a|\xi|^2+
                     \int_{(0,\infty)}\frac{|\xi|^2}{|\xi|^2+b}
                                                        \,d\sigma(b).
$$
令 $J(dz)=\int b e^{-\sqrt b |z|}(4\pi |z|)^{-1}\,dz\,d\sigma(b)$。这给
$$
 \mathcal E(u,v)=\kappa\int uv+a\int\nabla u\cdot\nabla v+
       \tfrac12\int dx\int J(dz)
               (u(x+z)-u(x))(v(x+z)-v(x)).
$$
只在相应系数为正时才要求该项有限。

## 能量恒等式

有
$$
 \boxed{\begin{aligned}
       4\int h p q^3-\int f p q^4-3\mathcal E(pq^2)
          &=\mathcal J(q),\\
       \mathcal J(q)&=\tfrac12\int dx\int J(dz)\,
                p(x+z)p(x)(q(x+z)-q(x))^4 .
 \end{aligned}}                                                       \tag{1}
$$
特别在牛顿核或单一有质量的 Yukawa 核上，右侧恒为零。这里的 $J$ 是逆协方差的跳跃项，与球面图的格点边强无关。

说明测试合法。$p,pq$ 均在能量空间，可按 Fourier 直接算 $\mathcal E(p)=\int f p$ 及 $\mathcal E(pq)=\int h p q$。对任意固定整数 $j\ge1$，映射 $(r,s)\mapsto r(s/r)^j$ 在 $r>0,\ |s|\le C r$ 有有界梯度，延拓到锥顶取零。故 $p q^j$ 的全部差分能量、局部梯度能量与杀死项也有限。为明确其属于齐次完备化并处理可能不平方可积的无质量尾部，可取
$$
      p_\epsilon=(L+\epsilon)^{-1}f,\qquad
      b_\epsilon=(L+\epsilon)^{-1}h .
$$
两者在 $L^2$ 且能量有界，$|b_\epsilon|\le C p_\epsilon$。确实用[正半群的势核](../polar/jordan.md#参考段及相互奇异)加常数杀死即可，$\epsilon\downarrow0$ 时分别趋于 $p,pq$。于是 $p_\epsilon(b_\epsilon/p_\epsilon)^j$ 在 $L^2$ 且能量有界，有零分母时取零。由能量的 Fourier 公式及 Plancherel，其能量范数就是上面三项之和。弱取聚点并在光滑紧支测试上用受控收敛，得到 $p q^j$ 所对应的能量向量。这里能量空间按 Fourier 范数完备，每个光滑紧支测试在其对偶中的范数平方为 $G(g,g)$，这些测试能区分向量。具体地 $\widehat G$ 在零点附近至多为 $C(1+|\xi|^{-2})$，在无穷远有界，所以每个能量向量给出通常的温和分布。各能量项在完备化中仍是上述差分、梯度和函数，因为它们在二阶范数收敛时的分布极限唯一。

在 (1) 左边前两项用
$$
    \mathcal E(pq,pq^3)=\int h p q^3,\qquad
    \mathcal E(p,pq^4)=\int f p q^4 .
$$
杀死项与梯度项按乘积法则相消。跳跃项用
$$
     4(ar-bs)(ar^3-bs^3)-(a-b)(ar^4-bs^4)-3(ar^2-bs^2)^2
                                =ab(r-s)^4
$$
逐对相减，直接得 (1)。这里代数恒等式中的 $a,b$ 是两个位置的 $p$ 值。

## 磁线性投影的记法

给能量向量 $u$，用 $X[ u ]$ 记在协方差 $G$ 的高斯磁空间中与势 $u$ 对应的线性读数，满足
$$
 \mathbb E X[ u ]X(g)=\int u g,\qquad
        \mathbb E X[ u ]^2=\mathcal E(u),\qquad X[G*g]=X(g).
$$
光滑紧支实窗 $g$ 给出的 $G*g$ 在能量空间稠密，因为正交于它们的能量向量作为分布为零。与格点量配对时，只用固定的光滑磁窗逼近并减去真实均值，再送逼近误差趋零。

若 $G(x)=c e^{-m|x|}/|x|$，则 $L=(-\Delta+m^2)/(4\pi c)$。在实光滑 $\theta$ 满足 $h=f\theta$ 时，
$$
             f\theta^2-L(pq^2)
                = f(\theta-q)^2+\frac{p}{2\pi c}|\nabla q|^2.      \tag{2}
$$
这是局部乘积法则。一般核下，右边梯度项换为
$$
       2a p|\nabla q|^2+
                       \int J(dz)\,p(x+z)(q(x+z)-q(x))^2 .
$$
在紧支测试下直接按对称差分展开即可。它说明在条件角流的磁投影中，源边给出的那部分与其余能量项分别非负。
