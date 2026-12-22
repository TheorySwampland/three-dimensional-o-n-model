# 整层谱隙中的球面本征值

沿用[固定荷方向律](direction.md)的周期横截面与无限时间首态，$2\le N<\infty$，$\beta>0$。单平面取整数荷 $q\ge1$。记
$$
                 c_q=q(q+N-2)
$$
为球面上 $q$ 次谐波的正 Laplace 本征值。以下为研究证明，待复核。

## 结论

在任一固定有序点，记 $m=m_*(\beta)>0$，$\rho$ 为角刚度。对任一 $q=o(A)$，
$$
        \boxed{\quad
         \frac{1}{2\rho}\ \le\
              \liminf_{L\to\infty}\frac{A E_q}{c_q}
         \ \le\ \limsup_{L\to\infty}\frac{A E_q}{c_q}
         \ \le\ \frac{1}{2\beta m^2}.
                \quad}                                                \tag{1}
$$
尤其第一荷等于[整层反射奇隙](../../phase-diagram/mode.md#二读整层时的奇扇区)，其下界中保留了 $N-1$。使用完整层转移，未压缩到只读若干分量或平面平均的子空间。更一般地，在任两个同奇偶的固定正整数 $q,l$ 间，若 $N\ge3$，有
$$
              \limsup_{L\to\infty}\frac{E_l}{E_q}
                     \le B_{q,l}^2,\qquad
              \lim_{l\to\infty}\frac{B_{q,l}^2}{c_l}=\frac1{c_q} .   \tag{2}
$$
常数见下文。$q=1$ 时可取任意奇偶的 $l$ 及 $B_{1,l}^2=c_l/c_1$，并有直接的有限尺寸比较。

若 $m=0$ 且体增压 $g(u)=o(u^2)$，则对每一列 $q=o(A)$，
$$
                     \frac{A E_q}{c_q}\longrightarrow\infty .       \tag{3}
$$
[荷合并与零刚度](../../continuity/charge-sum.md#从首值到刚度)使 (3) 对 $N=2$ 及 $N\ge4$ 无需另设体增压条件。由此在这些维数，若从有序 $\beta_1$ 重入到无磁化 $\beta_2$，即使终点磁化率无穷，也必须有
$$
       \int_{\beta_1}^{\beta_2}
           \frac{K_0(\beta)-K_q(\beta)}{E_q(\beta)}
                             \frac{d\beta}{\beta}
                          \ \longrightarrow+\infty                  \tag{4}
$$
对**每列**次面积荷成立。$K_q$ 为每时间层的总边副本数，见[整层通量的变温公式](../../phase-diagram/flux.md#二顶部凸性与下界)。在此只须将其中的对数导数积分，与 (1)、(3) 对照。若终点可和，原文已有更精确的发散阶。尚未证明该积分具有所需的单侧上界。

## 一　有限截面自身的真空

设 $g_L(u)=A^{-1}\max_j(uj-E_j)$。由[倍增到固定区间](../../continuity/charge-ordered.md#一同时放大角偏移和单点扰动)，沿任意 $L\to\infty,\ u\to0^+$，
$$
                  \limsup 2g_L(u)/u^2\le
                             \limsup_{t\downarrow0}2g(t)/t^2 .
$$
这里取零单点扰动，倍增只用一个条件圆周，对任意磁化均成立。特别无需使 $u^2$ 大于有限截面的真空压强误差。取 $u=tq/A$，$t>0$ 固定，由 $E_q\ge u q-A g_L(u)$ 得有序时
$$
                 \liminf A E_q/q^2\ge1/(2\rho),                     \tag{5}
$$
用了[体压强二次系数](../../continuity/pressure-stiffness.md)。零系数时令 $t$ 任意大即得 (3)。若 $q\to\infty$，(5) 与[整层试探上界 (2)](../../phase-diagram/flux.md#一统一结论)已给 (1)。下文只考虑固定 $q$。

## 二　从一阶升到任意阶

仍用[球谐评价向量](direction.md#一层转移与方向的读数) $v_l$。它在单位切向量上的微分长度平方恰为 $c_l/(N-1)$，因为旋转不变且对 $|v_l|^2=1$ 作用球面 Laplace 算子给出迹 $c_l$。在整个球面还有
$$
                |v_l(n)-v_l(n')|^2
                            \le\frac{c_l}{N-1}|n-n'|^2.              \tag{6}
$$
事实上沿两点所在的大圆，$v_l$ 是正交群的一参数轨道。按整数频率分解，每个频率 $j$ 的弦长平方至多为其振幅平方乘 $4j^2\sin^2(\theta/2)$，$\theta$ 为圆心角。相加即得。

把第一级向量 $F$ 作径向齐次变换 $F\mapsto|F|v_l(F/|F|)$，在零点置零。这个变换的 Lipschitz 常数由 (6) 至多为 $\sqrt{c_l/(N-1)}$，只需把距离平方写成半径差平方加上半径之积乘球面弦长平方。对任意协变向量 $G$，若目标是 $l$ 次球谐，便有
$$
                   (1-e^{-E_l})\pi |G|^2\le\mathcal D(G).
$$
因为 $\pi(GG^{\mathsf T})$ 与 Dirichlet 型矩阵各自为标量阵，在复化中取一个第 $l$ 荷坐标即可。于是有限截面上
$$
            \boxed{\qquad 1-e^{-E_l}
                    \le \frac{c_l}{N-1}(1-e^{-E_1}).\qquad}         \tag{7}
$$
该式不要求有序，允许一般有限连通铁磁截面及正纵耦合。对 $N=2$ 第一阶就是实的两坐标表示，结论相同。

## 三　在更高的起始阶上升阶

取 $N\ge3$，写 $p_j(c)=v_j(n)\cdot v_j(n')$，$c=n\cdot n'$。对 $-1<c<1$，$|p_q(c)|<1$。例如可用一个正交于 $n$ 的平面上的非零全纯球谐，在 $n$ 处为零，在 $n'$ 处不为零。令 $l\equiv q\bmod 2$，在实锥上定义
$$
            a v_q(n)\ \longmapsto\ a v_l(n),
                           \qquad a\in\mathbb R .
$$
映射良定，Lipschitz 常数可取
$$
       B_{q,l}^2=\max\left(1,
             \sup_{\substack{-1<c<1\\ \epsilon=\pm1}}
                     \frac{1-\epsilon p_l(c)}{1-\epsilon p_q(c)}\right)
$$
的平方根。确实，半径的符号积只额外产生 $\epsilon$。由奇偶性只须看 $0\le c<1$。分母只在 $\epsilon=1$ 且 $c\uparrow1$ 时可能趋零，此时 $1-p_q(c)\sim c_q(1-c)/(N-1)$，分子用 (6)。先固定 $1-c$ 的小上限再送 $l\to\infty$，另一部分分子不超过二。结合 $c\uparrow1$ 的比值得到 (2) 的后式。

可将映射延拓至整个 $\mathcal H_q$ 保持此常数，再按正交群平均成协变映射。给出延拓细节。归一至常数一，向已有定义域增加一点 $x$，要求新像落在球心为已有像 $y_i$、半径 $|x-x_i|$ 的闭球交内。对有限子族，最小化 $\max_i(|y-y_i|^2-|x-x_i|^2)$。最小点在所有取到最大值的球心的凸包内，否则沿分离方向可减小。写成这些球心的加权平均，最大值等于各项同权平均。由加权方差的成对距离公式和 $|y_i-y_j|\le|x_i-x_j|$，此值至多为零。由紧性可同时满足所有已有点，增加可数稠密集再取连续延拓即可。群平均在原锥上不改变映射。

将此延拓作用到[起始阶的向量 (2)](direction.md#一层转移与方向的读数) $F$ 上。由[稳定子定位 (8)](direction.md#四稳定子与混合权)，新向量的二阶范数趋于一，因为在锥上变换保持长度。其能量至多为 $B_{q,l}^2(1-e^{-E_q})$。固定两阶先送 $L\to\infty$，它们的能量都为 $O(1/A)$，给 (2) 前式。再送 $l\to\infty$，由 (5) 得
$$
      \liminf A E_q\ \ge\
           \limsup_{\substack{l\to\infty\\l\equiv q\bmod2}}
                      \frac{l^2}{2\rho B_{q,l}^2}
              =\frac{c_q}{2\rho}.
$$

## 四　角方向的层差

最后给固定 $q$ 的上界。仍用平稳层链，令 $M=M(s),\ M'=M(s')$。在 $\pi$ 下 $|M|\to m$ 于均方，由[层均值](../../phase-diagram/layer.md#一层均值给上界)，对 $N=2$ 同一红外论证适用。对任一单位向量 $v$ 及有界 Lipschitz 函数 $\chi(M)\ge0$，[时间差的核分解](neutral.md#一余轴的时间差)给
$$
     \mathbb E[\chi(M)\chi(M')\cosh(t\sqrt A\,v\cdot(M-M'))]
                      \le e^{t^2/(2\beta)}\pi\chi^2.
$$
$\chi=1$ 给 $\sqrt A(M-M')$ 的一致四阶矩。故左侧的常数项与 $\pi\chi^2$ 相差 $O_\chi(1/A)$。保留下一个二次项，先送 $L\to\infty$ 再送 $t\to0$，且在二次项中把 $\chi(M')$ 换回 $\chi(M)$，可知 $(M,\sqrt A(M'-M))$ 的每个极限 $(m n,D)$ 满足
$$
                       \mathbb E[DD^{\mathsf T}\mid n]\preceq I/\beta .
$$
可先取可数稠密方向和测试，再用连续性。

取协变测试 $G(s)=v_q(M/|M|)$，在 $|M|<m/2$ 用径向光滑截断至原点附近为零，$\pi |G|^2\to1$。以一阶 Taylor 公式和一致四阶矩得
$$
           \lim A\mathcal D(G)
              =\frac{c_q}{2m^2(N-1)}
                   \mathbb E|(I-nn^{\mathsf T})D|^2
              \le \frac{c_q}{2\beta m^2}
$$
沿每条取到上述极限的子列成立。代入第二节的变分界即证 (1)。目前没有由此在固定 $q$ 确定等价常数，较大荷的[已有等价式](../../continuity/charge-ordered.md)落在 (1) 的左端。
