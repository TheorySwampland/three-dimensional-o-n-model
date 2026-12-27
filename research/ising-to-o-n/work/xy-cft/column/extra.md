# 强报告的坏路径与一组附加信号

**概率推导，待复核。** 对[坏路径的热上盖](heat.md)，可以把例外报告放在条件高斯估计中单独支付，不增矩阶。附加表可有任意有限秩。代价按给定基本表后的信号平方计算。特别，基本表读单色、附加表在 $o(m)$ 个不重叠定长格块上读任意双色时，长度 $m$ 的基本表坏路径仍有同阶指数尾。

## 通道

记基本强报告为 $X$，弱报告为 $Y$，坏事件为 $H(Y)$。取 $1<p<\infty$，假设有
$$
        \|\mathbf1_H E[f(X)\mid Y]\|_{p}
                               \le \varepsilon\|f(X)\|_{p}          \tag{1}
$$
对每个 $f$ 成立。附加信号 $S$ 可与 $X$ 任意相关。另取强报告 $U=S+N$，弱报告
$$
         V=C U+(1-C C^{\mathsf T})^{1/2}N',\qquad \|C\|\le c_0<1,
$$
两份高斯噪声为独立标准向量，独立于其余资料；给定 $X$ 后 $Y$ 的通道只读私有数。对每个固定 $a>0$，设
$$
              E[e^{a|S|^2}\mid X]\le e^{C_a n},\qquad n\ge1.       \tag{2}
$$
只需依赖 $p,c_0$ 的一个足够大的 $a$。则
$$
    \boxed{\quad
     \|\mathbf1_H E[g(X,U)\mid Y,V]\|_p
                           \le e^{C' n}\varepsilon\|g(X,U)\|_p .
       \quad}                                                       \tag{3}
$$
不要求 $Y$ 与 $V$ 独立。若有共同设计，对每个设计用统一常数即可；$C$ 也可由 $Y$ 中独立的公开标记指定，只须在下面取向量范数以前能够固定这一标记。以下先证固定 $C$ 的情形。

## 先留一个高斯空间

写 $\gamma$ 为相应维数的标准高斯律，$L_X$ 是 $U$ 给定 $X$ 后相对于 $\gamma$ 的密度。由 Jensen 及 (2)，对每个所需的有限阶 $k\ge1$，
$$
             \int L_X^k\,d\gamma
          \le E\big[e^{k(k-1)|S|^2/2}\mid X\big]\le e^{C_k n}.
                                                                    \tag{4}
$$
固定 $1<r<p<q<\infty$ 使 $(q-1)c_0^2\le r-1$。用 $T$ 表在参考输入 $U\sim\gamma$ 时给定 $V$ 对 $U$ 取条件平均的算子。此时 $V\sim\gamma$。高斯超收缩给 $\|T\|_{r\to q}\le1$，因为先用参数 $c_0$ 的标准高斯半群，再经 $C/c_0$ 的收缩加独立噪声即可。参数为零的情况直接取均值。于是
$$
 \begin{aligned}
        M(X,v)&=T\big[g(X,\cdot)L_X(\cdot)\big]\,(v),\\
       F(X)&=\|M(X,\cdot)\|_{L^q(\gamma)}
                     \le \|g(X,\cdot)L_X(\cdot)\|_{L^r(\gamma)}
                     \le e^{C n}\big(E[|g(X,U)|^p\mid X]\big)^{1/p}.
 \end{aligned}                                                       \tag{5}
$$
最后一次 Hölder 在 $|g|^p L_X$ 上取幂 $r/p$，(4) 只需 $k=r(p-1)/(p-r)$。

令 $D(Y,v)$ 为给定 $Y$ 后 $V$ 的真实相对密度。由 (2) 有 $E[|S|^2\mid Y]\le C n$，所以
$$
 D(Y,v)\ge\exp\big(v\cdot C E[S\mid Y]-\tfrac12 E[|C S|^2\mid Y]\big)
$$
且对固定 $k>0$ 有 $\int D(Y,v)^{-k} d\gamma(v)\le e^{C_k n}$。由条件平均次序，
$$
        D(Y,v) E[g(X,U)\mid Y,V=v]=E[M(X,v)\mid Y].
$$
用 Hölder 处理分母，再将高斯向量范数放入条件平均，得到
$$
 \begin{aligned}
   E\big[|E[g\mid Y,V]|^p\mid Y\big]
        &=\int D(Y,v)^{1-p}|E[M(X,v)\mid Y]|^p\,d\gamma(v)\\
        &\le e^{C n}\|E[M(X,\cdot)\mid Y]\|_{L^q(\gamma)}^p
                   \le e^{C n}(E[F(X)\mid Y])^p .
 \end{aligned}                                                       \tag{6}
$$
因 (5) 的右端不依赖 $C$，即使 $Y$ 后才指定 $C$，仍可将 $F$ 直接换成 (5) 的末项。两边乘 $\mathbf1_H$，对最后一项用 (1)，即证 (3)。这里任意阶的密度估计都只为处理附加通道，不要求 $g$ 本身有高于 $p$ 的矩。

高斯半群所用形式可直接由分部积分得到。记 $P_t$ 为相关系数 $e^{-t}$ 的高斯半群。对光滑严格正、上下有界的 $f$，先对 $\int P_t f\log P_t f\,d\gamma$ 求导并积分至无穷，得
$$
 \operatorname{Ent}_\gamma(f)=
 \int_0^\infty\!\int\frac{|\nabla P_t f|^2}{P_t f}\,d\gamma\,dt
                   \le\tfrac12\int\frac{|\nabla f|^2}{f}\,d\gamma ,
$$
其中 $\nabla P_t=e^{-t}P_t\nabla$，再用带权 Cauchy。取 $u=P_t f$ 及 $q_t=1+(r-1)e^{2t}$，则
$$
 q_t^2\!\int u^{q_t}d\gamma\ \partial_t\log\|u\|_{q_t}
    = 2(q_t-1)\operatorname{Ent}_\gamma(u^{q_t})
                     -q_t^2(q_t-1)\!\int u^{q_t-2}|\nabla u|^2d\gamma
    \le0.
$$
正核支配及截断逼近即给所用的任意 $L^r$ 函数版本。

## 不同颜色的附加格块

原格临界自由 XY 中，令 $X$ 只读固定一色的单位窗。将一批有界物理边长的例外立方体分出，基本强报告的支撑不进这些盒。每个盒内另读一张任意颜色的高斯表。单盒模板上确界的平方和有统一上界，报告支撑可贴块界。取 $n$ 为盒数加一；不交的等大平铺胞可按固定种颜色分成扩大距离充分的子族。

对每个子族，给定这些盒外的全部真角后，内部彼此独立，且 $X$ 只用外部及私有噪声。单盒内所有信号 $S_i$ 由[条件平方指数矩](../aperture/resample.md#原格磁窗的验证)有 $E[e^{a|S_i|^2}\mid\text{外角}]\le C_a$。对盒相乘、平均回 $X$，再对各子族作固定阶条件 Hölder，便有 (2)。这些盒内的新增报告若本身还带一批本色低层报告，可以一并算入附加表。

若例外报告碰到的所有候选块都直接作坏点，且每个例外盒至多碰固定个块，$n=o(m)$ 时把其它块的坏点比例门槛取原来的一半即可。其余坏标记只读基本表时，由[单色报告](heat.md#单色报告)的 (4) 有 $\varepsilon\le C_p N_0^{1/p}e^{-c_p m}$，故 (3) 仍给指数尾。更一般地，只要附加表的 (2) 能以 $n\le c m$ 达成、$c$ 充分小，且基本表坏事件已满足 (1)，便有同样结论。这里不允许在密的双色整网中直接忽略线性或体积级的 $n$ 费用。
