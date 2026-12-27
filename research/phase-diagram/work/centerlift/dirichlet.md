# 单圈熵的不等式可先消去停留时间

**研究推导，待复核。** 将[给定普通圈形状的方差比较](../manyaxis/sieve.md)改成任意正参数的 Dirichlet 熵比较。由此在[自由盒的一次正交更新](channel.md)中，对停留时间的全部随机性可用常数二，余下只需在普通圈的形状表上算指数矩。一般图的剩余形状不等式还未证明。

## 任意正参数的单纯形

取形状 $d_j>0$ 的有限 Dirichlet 向量 $x$，各分量之和为一，概率记为 $\pi$。对于任意非负可测函数 $g_j$，
$$
                \boxed{\qquad
            \pi\prod_j g_j(x_j)\le
                        \prod_j\big(\pi g_j(x_j)^2\big)^{1/2}.
                      \qquad}                                      \tag{1}
$$
特别小参数不损失常数。一个分量时直接成立；以下至少两项。置 $D=\sum_jd_j$，对多项式使用对称的扩散
$$
         L=\sum_{j,l}x_j(\mathbf1_{j=l}-x_l)\partial_{jl}
                          +\sum_j(d_j-Dx_j)\partial_j .
$$
它在单纯形上不读延拓方式，$\pi Lh=0$ 由 Dirichlet 单项式矩直接验证，也可分部积分。其作用在第 $j$ 个分量上是
$$
                L_j=x(1-x)\partial_{xx}+(d_j-Dx)\partial_x .
$$
对严格正多项式 $u_j$，令 $u_j(t)=e^{t L_j}u_j$，这是有限维多项式演化。由一维最大值原理，上下界保持，端点漂移向内。高次项的对角元是 $-l(l-1+D)$，故极限为 $\pi u_j$。

取 $F=\prod_j u_j(t,x_j)^{1/2}$，$b_j=\partial_{x_j}\log u_j$。由 $\pi LF=0$ 和链式，
$$
        \frac d{dt}\pi F
          =\frac14\pi\!\left[F\left(
              2\sum_j x_j(1-x_j)b_j^2
                        -\sum_{j<l}x_jx_l(b_j-b_l)^2\right)\right]\ge0 .
$$
此处光滑函数的积分恒等式可由一阶、二阶导数一致的多项式逼近得到。取 $t=0,\infty$，再逼近 $u_j=g_j^2$ 即得 (1)，从连续函数到可测函数可先有界截断、再沿各边缘几乎处处收敛的连续逼近。把 (1) 逐点使用即可张量化。若不同点有不同的分量表，可以补确定性零分量。因此任一 $g_j$ 可同时读取第 $j$ 组在全部点的时间，常数不随点数增加。

## 给定形状后的指数矩

用[普通圈表 $\mathcal G$](../manyaxis/sieve.md#结论)。$k_{\gamma i}$ 是圈 $\gamma$ 在点 $i$ 的来访数，$m_i$ 为全部普通圈的来访数，$a\ge2$，$0<r_i\le1$ 为给定总时间。先取读单圈占用表 $y$ 的有界实函数 $g$，在总时间小于某个正数时为零。写 $L_g$ 为所有圈的 $g$ 值之和，包含零步圈。

给定 $\mathcal G$，记 $D_i=a+m_i$。对每枚普通圈取
$$
         c_\gamma(g)=\log E\exp g((r_i B_i)_i),\qquad
               B_i\ \text{独立，服从}\,
                   {\rm Beta}(k_{\gamma i},D_i-k_{\gamma i}).
$$
第一参数为零时取恒零。不同普通圈的这个积分可以分别做，并未断言它们的真实时间相互独立。再记
$$
 \begin{aligned}
       c_0(g)&=\sum_i a\int_0^1
              (e^{g(vr_i e_i)}-1)(1-v)^{D_i-1}\frac{dv}{v},\\
       C_{\mathcal G}(g)&=\sum_{\gamma\in\mathcal G} c_\gamma(g)+c_0(g).
 \end{aligned}
$$
则有
$$
       \boxed{\quad
          \log E[\exp(L_g/2)\mid\mathcal G]
                               \le C_{\mathcal G}(g)/2 .
                  \quad}                                           \tag{2}
$$
这是条件于普通圈形状的式子。证明时在每个点将零步部分给 $M$ 个独立均匀标号。各个标号的零步时长和与普通圈时间组共同服从参数为 $a/M$ 和 $k_{\gamma i}$ 的 Dirichlet 律。每个点的每个零步标号自成一组，普通圈则每圈一组。按 (1) 取指数。零步组给出每点
$$
            M\log E e^{g(vr_i e_i)},\qquad
                  v\sim{\rm Beta}(a/M,D_i-a/M).
$$
由 Beta 密度和 $g$ 离零条件，极限为 $c_0(g)$ 的对应项。左侧沿二进细化标号到全部零步圈，可先对连续 $g$ 直接使用[无穷个小组的极限](../manyaxis/sieve.md#零步圈)。任一时刻总时间离开零的组数都有固定有限上界，故指数也可取极限。一般 $g$ 按固定 $\mathcal G$ 的条件单圈强度作有界逼近即可。最后按 $\mathcal G$ 取平均时可先给 $\xi>0$，要求总时间 $<\xi$ 时不测试。所有误差按总时间 $\sum_i r_i$ 有界。

特别地，若给定 $\mathcal G$ 后再任意改变时间律，其条件一阶强度为 $\lambda'$，原条件强度为 $\lambda$，那么
$$
       \int\Psi(d\lambda'/d\lambda)\,d\lambda
                              \le 2 D(\nu_{\rm time}\Vert\mu_{\rm time}),
                    \qquad \Psi(b)=b\log b-b+1 .
                                                                    \tag{3}
$$
确实用 $\log x\le x-1$ 只放大普通圈项，$C_{\mathcal G}(g)$ 至多为 $\int(e^g-1)d\lambda$；在 (2) 左侧作熵变分后再对 $g$ 优化。可以在 $g$ 中保留每枚普通圈的身份，取 (1) 时只需给每组使用不同函数，零步圈用相应位置的函数。这里不要求控制普通圈形状受倾斜后的熵。

## 只剩普通形状的一份检验

若存在 $K\ge2$ 满足
$$
   \boxed{\quad
       K\log E_{\mathcal G}
             \exp\left(\frac12 C_{\mathcal G}(2g/K)\right)
                        \le \int(e^g-1)\,d\lambda_{a,r},
             \quad}                                                 \tag{4}
$$
则由 (2) 立即得到[单圈熵条件 (5)](channel.md#线性单圈统计的一个充分条件)。整数 $K$ 并非必要，且在那条应用里可只检查占用函数。具体地，用该页 $b=b_{a,r}$ 和 $\theta=(a-p)/a$，只须取
$$
            g=K\log(1-\theta+\theta e^{h/K}),
$$
其中 $h$ 是 $\log b$ 的有界截断并去掉总时长不足 $\xi$ 的部分。因 $h$ 只依赖占用表，(4) 完全不要求对标记或路径顺序的任意测试。若只在 (4) 右端多加 $E(a,r)$，则[单圈检验 (4)](channel.md#单圈的相对熵)可用
$$
     B(t)=K/(a-p),\qquad
             D(t)=E_Q[M_t E(a,r)]/(a-p) .
$$
因此不必对普通形状表作任意函数的对数 Sobolev 估计。在 $K=2$ 时，不能把 (4) 中的 $c_\gamma$ 全改成对应指数的期望减一再仅用 Jensen；那样所得条件把有波动的随机变量之对数矩母函数从上压到均值，会丢掉所需余量。

## 每个单点的强度比都先由一根平方模决定

还有一个只读角表边缘的消去。给定当前余表 $(a,r)$，在末段 $X$ 上按 $f/F_a(r)$ 倾斜，记新期望为 $E_*$，未改时为 $E$。对任意只读某个单点时间 $y_i$ 的有界测试 $\varphi$，在零附近为零，
$$
  \frac{a-p}{a}\int\varphi(y_i)b(\gamma)\,d\lambda_{a,r}(\gamma)
   =(a-p) E_*\int_0^{r_i-X_i}
              \varphi(v)\left(1-\frac{v}{r_i-X_i}\right)^{a-p-1}
                                                \frac{dv}{v}.
                                                                    \tag{5}
$$
左边由在互补标记区间指定一枚圈得到。右边则是在给定 $X$ 的**总占用**后，互补部分服从 $\mathbb P_{a-p,r-X}$，用[单点分割](../manyaxis/palm.md#一点的全部碎片)即可。该单点公式的证明按 Gamma 过程总量积分，对任意正参数都成立。

特别在起始时刻取 $a=\alpha,r=\mathbf1$，因真实 $P,Q$ 在每个位置都有同一个球面单点边缘，$X_i$ 在 $E_*$ 和 $E$ 下同分布。故对每个 $i$ 有
$$
        \int\varphi(y_i)(b(\gamma)-1)\,d\lambda_{\alpha,\mathbf1}=0 .
$$
这里测试的是在该点有正占用的全部圈，不能只计该点的零步圈。对任一后续时刻，单点模式是否仍消去，按 (5) 只须检查一根平方模的单点边缘，尚未在条件余表下一致控制它。
