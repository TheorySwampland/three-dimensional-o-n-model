# 连续薄化只须控制单圈线性统计的上谱

**研究推导，待复核。** 用[带停留时间的圈律](thin.md)，固定图和 $N\ge5$。$a$ 为圈强度参数，$r$ 为总时间。记
$$
      \lambda_{a,r}(d\gamma)
         =a\Lambda(d\gamma)\frac{Z_a(r-y(\gamma))}{Z_a(r)},
          \qquad L_b=\sum_{\gamma\in\eta} b(\gamma) .
$$
$\lambda_{a,r}$ 是 $\mathbb P_{a,r}$ 的一阶强度。定义
$$
    \chi(a,r)=
       \sup_b\frac{\operatorname{Var}_{a,r} L_b}
                        {\int b^2\,d\lambda_{a,r}},
$$
先对有界且只读每圈总时长大于某正数部分的实测试，分母非零。本页的数值常数允许大于一，不需任意矩阵的某个锐常数。

## 结论

若 $2\le a\le\alpha=N/2$ 时有
$$
      \chi(a,r)\le B(a)\quad(0<r_i\le1),\qquad
                     H=\int_2^\alpha B(a)\frac{da}{a}<\infty ,
$$
则对真实零场图、任一个激活四轴 $W=P\oplus Q$ 和只读 $P$ 平面平方长度的平方可积 $f$，
$$
              \boxed{\qquad
                   \operatorname{Var} f\le
                            2(1-1/\alpha)e^H\|(I-K_W)f\|_2^2 .
                     \qquad}                                       \tag{1}
$$
此处甚至不需要对不同四轴求和。若只想控制多次重采留下的未着色信号，可用下文同一证明直接处理[无色条件期望](thin.md#未着色全表的方差)。

在体积 $n$ 的图上若 $H=o(\log n)$，(1) 的损失是 $n^{o(1)}$。特别 $H=O(\sqrt{\log n})$ 也够。用于[两个事件](star.md)时，要么需对大周期上的所读位置集有一致控制，要么需另知可用体积至多为所读点数固定次幂的周期，不能直接把整个无限体积的大小替换成所读点数。

## 保留最后一个单位参数

标记区间改为 $[0,\alpha]$，各圈独立均匀取标记。把最后区间 $(\alpha-1,\alpha]$ 中所有圈的占用和记为 $X$。则 $X$ 就是 $P$ 平面平方长度表。令 $\mathcal F_t$ 为给出标记至 $t$ 的全部圈和它们的标记，$0\le t\le\alpha-2$。记
$$
        r(t)=\mathbf1-\sum_{\rm revealed} y,\qquad
        a(t)=\alpha-t,\qquad
        M_t=E[f(X)\mid\mathcal F_t],\qquad
        V(t)=E\operatorname{Var}(f(X)\mid\mathcal F_t).
$$
给定 $\mathcal F_t$ 后，剩余是 $\mathbb P_{a(t),r(t)}$。按两段时间拆分，
$$
   M_t=F_{a(t)}(r(t)),\qquad
   F_a(r)=\int_{0<x<r} f(x)
                 \frac{Z_1(x) Z_{a-1}(r-x)}{Z_a(r)}\,dx .
                                                                    \tag{2}
$$
终时 $a=2$，$V(\alpha-2)=\|(I-K_W)f\|_2^2$，见[薄化还原](thin.md#薄化还原平方长度)。此处特意只揭示互补区间，$X$ 的定义不随已经揭示的标记改变。

## 鞅的精确耗散

先取 $f$ 在闭方盒上光滑有界。对几乎所有 $t$，有
$$
 \boxed{\quad
       -V'(t)=
          E\left[\frac1a\int
             \big(F_a(r-y)-F_a(r)\big)^2
                              \lambda_{a,r}(d\gamma)\right],
           \qquad a=a(t),\quad r=r(t).
       \quad}                                                       \tag{3}
$$
$V$ 绝对连续。说明零步圈无穷多时的论证。$r(t)$ 沿路径为纯跳有限变差函数，终时各处仍严格为正，所有正总时长的圈的标记几乎必两两不同。$F_a$ 在 $a\in[2,\alpha]$、$r_i$ 离零的紧集上联合 Lipschitz。确实在 (2) 先代入 $x_i=r_i u_i$，$Z_b(x)$ 是 $\prod_i x_i^{b-1}/\Gamma(b)$ 乘逐点幂级数，系数可按[普通圈积分](thin.md#一族连续参数的条件律)写出。$b\in[1,\alpha]$ 时，级数及其在紧区间的固定阶导数一致收敛；可由 $1/(b)_{m_i}\le1/m_i!$ 及有步圈的正 Laplace 展开逐项控制，参数微分至多增加到访总数的多项式因子。故积分中只再出现可积的 $\log u_i,\log(1-u_i)$。

因此 $M$ 也有有限变差路径，平方变差是各跳跃的平方和。沿确定分割用鞅正交性，平方增量和的期望是 $V(0)-V(t)$，并可在网格趋零时取极限。确实
$\sum(\Delta M)^2=M_t^2-M_0^2-2\sum M_{\rm left}\Delta M$，
最后一项由有界鞅的正交增量有一致二阶矩。一次跳跃的差即 (3) 被积式中的差。对所有标记圈的和取期望，给定在 $t$ 前的记录，余圈各自的标记在长度 $a(t)$ 的剩余区间均匀，圈强度为 $\lambda_{a,r}$，得 (3) 的积分式。也可先在未给总时长的标记 Poisson 过程中指定一枚圈，再把余下的总时长密度除以原密度，此时该指定圈的权为 $dt\,\Lambda(d\gamma)Z_a(r-y)/Z_a(r)$。零步圈可先仅计总时长大于某个门槛的跳跃，再单调取极限。

## 一条线性统计足够

在每个给定的 $(a,r)$ 下，把最后一单位标作平面部分，其余长 $a-1$ 的标作互补部分。对互补圈取 $L_b^-$，记 $\theta=(a-1)/a$。从这部分指定一枚圈，余下的平面总占用按 (2) 只把 $r$ 换为 $r-y$。因此
$$
 \begin{aligned}
   \operatorname{Cov}_{a,r}(f,L_b^-)
       &=\theta\int b(\gamma)\big(F_a(r-y)-F_a(r)\big)
                                              \lambda_{a,r}(d\gamma),\\
   \operatorname{Var}_{a,r} L_b^-
       &=\theta(1-\theta)\int b^2\,d\lambda_{a,r}
                                 +\theta^2\operatorname{Var}_{a,r}L_b .
 \end{aligned}
$$
第二行在无标记表给定后只用独立标号。用 Cauchy 并对 $b$ 取上确界得
$$
       \int\big(F_a(r-y)-F_a(r)\big)^2\,d\lambda_{a,r}
                 \le \big(\chi(a,r)+1/(a-1)\big)
                         \operatorname{Var}_{a,r} f .
$$
合并 (3) 并积分，再用平方可积逼近，得到 (1)，其中的常数为
$$
          e^{H+\int_2^\alpha da/[a(a-1)]}
                            =2(1-1/\alpha)e^H .
$$
测试 $b$ 只需依赖占用表 $y$，并且只需检验 $b=F_a(r-y)-F_a(r)$ 的截断和极限。

## 保留无色部分时的精确常数

对任意未标记表函数 $g$，沿同一滤过改用 $M_t=E[g\mid\mathcal F_t]$。对已揭示的表 $\eta_0$，定义
$$
       G(\eta_0;a,r)=E_{a,r}g(\eta_0\cup\eta),\qquad
       D_\gamma G=G(\eta_0\cup\{\gamma\};a,r-y)-G(\eta_0;a,r).
$$
同一跳跃计算把 (3) 的差换成 $D_\gamma G$。这次指定圈时不分互补颜色，故
$$
         \int b D_\gamma G\,d\lambda_{a,r}
                       =\operatorname{Cov}_{a,r}(g(\eta_0\cup\eta),L_b).
$$
对 $b$ 取上确界即得 $-V'(t)\le B(a)V(t)/a$。此处可先取由有限个远离零总时长的紧支连续圈测试组成的阶乘积分的有限线性组合。每个被测圈的时长有固定正下界，故在给定总时间后这些函数有界。给定过去后按有多少圈已揭示展开，余下的条件积分中只出现
$a^kZ_a(r-y_1-\cdots-y_k)/Z_a(r)$ 和 $\Lambda$ 的乘积。$a\ge2$ 时 $Z_a$ 延拓过零边界仍局部 Lipschitz，故平方变差论证同上。这些测试包括各个截断时间层上的有界柱多项式，按截断层及紧支逼近在 $L^2$ 中稠密。积分并取极限，就有
$$
        \operatorname{Var}g\le e^H E\operatorname{Var}(g\mid\mathcal F_{\alpha-2}).
                                                                    \tag{4}
$$
对平面读数 (1) 本身，上一段直接积分的系数应保留 $2(1-1/\alpha)$；(4) 去掉的是无色比较的额外因子，不能直接用于带指定标号的 $f$。
