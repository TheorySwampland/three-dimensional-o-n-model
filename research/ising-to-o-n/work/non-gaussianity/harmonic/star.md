# 星形图上同时加任意多处剂量

**研究推导，待复核。** [先给叶再给根的微分式](ray.md)即使在很弱的等强星上也会失败。下面在同一种图上证明从无剂量核直接比较的整体矩阵序。各边可以不同，叶数没有上界。用到[物理树上的计数](../nullcone/prune.md)以及一次单球根分解。

## 结论

取零场铁磁单位球面模型，固定整数 $N\ge3$，$\alpha=N/2$。图为一颗星，根 $o$，每条边的强度 $J_i\le N/3$。记
$$
     V_{ij}=\alpha^{-1}\mathbb E(s_i\cdot s_j),\qquad
     V_t(i,j)=\int e^{-\sum_l t_l T_l^\gamma}\,d\mu_{ij}(\gamma)
$$
为[实际时间](../traceaxis/active.md#普通链的绝对时间)衰减前后的单桥核。则
$$
                \boxed{\qquad
       V_t\succeq(V^{-1}+\operatorname{diag}t)^{-1}
                              \qquad(t_i\ge0).
                         \qquad}                                    \tag{1}
$$
任意部分剂量可送至无穷。边强范围包含[三维临界点的单边值](../../ising-ii/random.md#三维磁化起点在严格收缩区内)，这里的图仍只有一层叶，未处理三维格中的其它边。

## 传到根以后再配方

先为一条正边略去叶标，置 $a=J_i/2\le\alpha/3$。用
$$
 F_\gamma(z)=\sum_{l\ge0}\frac{z^l}{l!(\gamma)_l},\quad
 b_j=\frac{a F_{\alpha+j+1}(a^2)}
                {(\alpha+j) F_{\alpha+j}(a^2)},\quad
 b=b_0,\quad h=b/a,\quad r=(1-b^2)/\alpha .
$$
叶上剂量写作 $t$。先抽 $n\sim\operatorname{Poisson}(t)$，再由[单边传递 (2)](../nullcone/prune.md#递推)抽 $0\le k\le n$，写 $j=n+k$。令
$$
 \begin{aligned}
 W(u)&=(1-u)^{\alpha-1}
             F_\alpha(a^2(1-u))/F_\alpha(a^2),\\
 g_n&=\int_0^1 W(u)(1-u)^n\,du,\qquad
 g=g(t)=\mathbb E g_n=\int_0^1 W(u)e^{-tu}\,du,\\
 \epsilon&=\mathbb E\frac{b_j(b_j-b_{j+1})}{\alpha+k}.
 \end{aligned}
$$
所引稿 (6) 给 $\mathbb E b_j=a g,\ \mathbb E k=a^2(h-g)$，$g(0)=h$。

在各叶独立使用这份传递，根另抽 $n_o\sim\operatorname{Poisson}(t_o)$，令 $L=\alpha+n_o+\sum_i k_i$。对实列 $f$，所引稿 (3)–(4) 给
$$
   V_t(f,f)=\sum_i g_i f_i^2+
       \mathbb E\frac{(f_o+\sum_i b_{j_i}^{(i)} f_i)^2
           -\sum_i b_{j_i}^{(i)}(b_{j_i}^{(i)}-b_{j_i+1}^{(i)}) f_i^2}{L}.
$$
此处 $i$ 遍历所有叶，$g_i$ 表按各叶参数计算的 $g(t_i)$，不是 $g_n$。用 $L\ge\alpha+k_i$ 支付负项，正项对任意确定 $x\in\mathbb R$ 配方，得到
$$
 V_t(f,f)\ge 2x f_o-(\alpha+t_o)x^2+
      \sum_i\big[(g-\epsilon)f_i^2+2a g f_i x-a^2(h-g)x^2\big]_i .
                                                                    \tag{2}
$$

按树上的二点乘积，$V$ 对应根上方差 $1/\alpha$、逐边回归系数 $b$、各叶独立残差方差 $r$ 的实高斯树。在
$\sup_{z}\{2 f^\top z-z^\top (V^{-1}+\operatorname{diag}t)z\}$ 中，先固定 $z_o=x$ 再极大化各叶坐标，右侧恰为 (2) 右侧把各叶中括号换为
$$
                \frac{r f_i^2+2b f_i x-b^2t x^2}{1+r t}.
$$
因此只需逐边证明
$$
 \begin{pmatrix}
       g-r/(1+rt) & a g-b/(1+rt)\\
       a g-b/(1+rt) & b^2 t/(1+rt)-a^2(h-g)
 \end{pmatrix}\succeq
                   \begin{pmatrix}\epsilon&0\\0&0\end{pmatrix}.      \tag{3}
$$

置
$$
       p=1-b_1/b,\qquad
       \Delta=h-r=\frac{b^2p}\alpha>0,\qquad
       j(t)=t+1/h-1/g(t).
$$
第二式用 $1=b b_1+\alpha b/a$。$t=0$ 时 (3) 两侧相等。对 $t>0$，下文证明
$$
 \boxed{\qquad
       j(t)\ge\frac{p t}{1+3t/(\alpha+2)},\qquad
       \epsilon\le\frac{\Delta}
                 {1+(b^2/\alpha)t+(3b^2/(\alpha(\alpha+2)))t^2}.
         \qquad}                                                    \tag{4}
$$
这就足够。确实 $j(t)>0$ 使 $g>h/(1+ht)$，故 (3) 左边的右下元严格正。左边行列式为
$a^2\Delta((1+ht)g-h)/(1+rt)$，除以右下元得到
$$
         \frac{\Delta}{1-\Delta t+\Delta t^2/j(t)}\ge\epsilon
$$
由 (4)，即得 (3)。

## 单边停留积分的余量

写 $L(u)=-(\log W)'(u)$，此处 $L$ 只表这个函数。由[邻场根的单球情形](lattice.md#单点场的根)，
$$
 L(u)=\frac{\alpha-1}{1-u}+\sum_j\frac{\theta_j}{1-\theta_j u},
               \qquad 0\le\theta_j<1,\quad \sum_j\theta_j<\infty .
$$
在 $W(u)e^{-t u}$ 归一的测度下用 $\mathbb E_t$。因 $W(1)=0$，分部后
$$
   \mathbb E_t L=1/g(t)-t,\qquad
   j(t)=\mathbb E_0 L-\mathbb E_t L,\qquad
                    j'(0)=\operatorname{Cov}_0(u,L)=p .
$$
最后一步也可直接用 $-g'(0)=h-g_1=h^2 b_1/b$，见[单边传递的三个数](../nullcone/prune.md#边上的三个数)。

在 $0<v<u<1$ 上置概率
$$
 d\nu=\frac1{p h^2}
      (u-v)(L(u)-L(v))W(u)W(v)\,du\,dv .
$$
用两份变量作差，
$$
  \frac{j(t)}{p t}
       =\frac h{g(t)}
           \mathbb E_\nu\left[e^{-t v}
                  \frac{1-e^{-t(u-v)}}{t(u-v)}\right].              \tag{5}
$$
给定 $v$，$w=u-v$ 的条件密度是
$w^2(1-v-w)^{\alpha-2}$ 乘 $w$ 的非负不增函数。事实上除掉 $w^2$ 后，按 $L$ 的各项写
$$
 \frac{L(u)-L(v)}{u-v} W(u)=
 \frac{\alpha-1}{1-v}(1-u)^{\alpha-2}\prod_j(1-\theta_j u)
    +(1-u)^{\alpha-1}\sum_j\frac{\theta_j^2}{1-\theta_j v}
                                         \prod_{l\ne j}(1-\theta_l u).
$$
故 $\mathbb E_\nu[w\mid v]\le 3(1-v)/(\alpha+2)$，用的是缩放后的 $\operatorname{Beta}(3,\alpha-1)$ 均值。由 $(1-e^{-s})/s\ge1/(1+s)$ 和 Jensen，(5) 中后一因子的条件均值至少为 $1/(1+3t/(\alpha+2))$。而 $v$ 相对 $\mathbb E_0$ 的密度正比于
$$
                  \int_v^1(u-v)(L(u)-L(v))W(u)\,du ,
$$
它随 $v$ 不增，所以 $\mathbb E_\nu e^{-t v}\ge g(t)/h$。代入 (5) 即得 (4) 第一式。

## 计数留下的二次项

置 $\delta_j=b_j-b_{j+1}$，$c=a/\alpha\le1/3$。由[单球递推](../nullcone/prune.md#二次项的非负分解)，$b_j$ 严格递减，且
$$
    b_j\le a/(\alpha+j)\le c,\qquad
    \frac1{b_{j+1}}-\frac1{b_j}
        =\frac{\delta_j}{b_j b_{j+1}}
        =1/a-\delta_{j+1},\qquad a\delta_j\le c^2 .                \tag{6}
$$
还要用 $\delta_j/b_j$ 随 $j$ 不增。先由 (6) 及
$1/b_j=(\alpha+j)/a+b_{j+1}$ 得
$$
       \delta_j=\frac{a}{(\alpha+j)(\alpha+j+1)}
                                      +O_a((\alpha+j)^{-4}).
$$
所以在尾部 $\delta_j$ 递减。向下归纳，若 $\delta_{j+1},\delta_{j+2},\ldots$ 递减，则
$$
    \frac{\delta_{j+2}}{\delta_{j+1}}
          \ge\frac{b_{j+3}}{b_{j+1}},\qquad
    \delta_{j+1}-\delta_{j+2}\le\frac{2\delta_{j+1}^2}{b_{j+1}}.
$$
用 (6) 得
$$
 \frac{\delta_j}{b_j}-\frac{\delta_{j+1}}{b_{j+1}}
     =\delta_{j+1}(1/a-\delta_{j+1})
             -b_{j+2}(\delta_{j+1}-\delta_{j+2})
     \ge\delta_{j+1}(1/a-3\delta_{j+1})>0 ,
$$
也给 $\delta_j\ge\delta_{j+1}$，证毕。

由 $b/a=(1-b b_1)/\alpha$ 和 (6)，取 $\kappa=64/81,\ \eta=\kappa/\alpha$ 得
$$
 \frac{b_{n+k}\delta_{n+k}}{b\delta_0}
         \le (b_n/b)^2
         \le\frac1{(1+(1-c^2)^2 n/\alpha)^2}
         \le\frac1{(1+\eta n)^2}.
$$
因此 $\epsilon\le\Delta\,\mathbb E(1+\eta n)^{-2}$。最后，若
$$
      0\le A\le\frac{2\eta}{(1+\eta)^2},\qquad
      0\le B\le\frac{\eta^2}{(1+2\eta)^2},
$$
则对 $n\sim\operatorname{Poisson}(t)$，
$$
        (1+A t+B t^2)\mathbb E(1+\eta n)^{-2}\le1 .
$$
乘 $e^t$ 后逐项比较。次数 $n$ 的系数乘 $n!$ 至多为
$$
 \frac1{(1+\eta n)^2}
  +\frac{A n}{(1+\eta(n-1))^2}
  +\frac{B n(n-1)}{(1+\eta(n-2))^2}
       \le \frac{1+2\eta n+\eta^2 n(n-1)}{(1+\eta n)^2}\le1,
$$
不存在的次数项直接略去。可取 $A=b^2/\alpha,\ B=3b^2/[\alpha(\alpha+2)]$，因为 $b^2\le1/9$ 且在 $\alpha\ge3/2$ 有
$$
       (\alpha+\kappa)^2\le18\kappa\alpha^2,\qquad
       (\alpha+2\kappa)^2\le 3\kappa^2\alpha(\alpha+2).
$$
这两式在 $3/2$ 直接代入成立，右减左此后递增。得到 (4) 第二式并完成证明。零边取连续极限。

这里使用了每个叶的初始 Poisson 分布。若已经经过其它边的传递，计数和传来的测试会相关，(3) 的逐边应用在这种情况下尚无证明。
