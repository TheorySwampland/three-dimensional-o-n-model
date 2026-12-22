# 两根任意磁腿的指数矩及弱端插入

**研究推导，待复核。** 任意有限零场球面铁磁图，取整数 $N\ge2$，单位实自旋 $s_i$，允许预先将确定的非负半径并入窗。用[Gram 读数](gram.md#结论)的记号
$$
     V_u=\sum_i u_i s_i,\quad g(u,v)=\mathbb E V_u\cdot V_v,\quad
      \sigma(u)=\sqrt{g(|u|,|u|)},\quad
      D(u,v)=\sqrt N(V_u\cdot V_v-g(u,v)).
$$
以下 $\sigma$ 是图本身的磁范数。可在由[格点核](radial.md#单行的任意固定次矩)控制时换成该页的上界范数。对任意有限实窗，有绝对常数 $c,C>0$ 使
$$
       \boxed{\qquad
           \mathbb E\exp\left(c\,\frac{|D(u,v)|}{\sigma(u)\sigma(v)}
                     \right)\le C .
                  \qquad}                                         \tag{1}
$$
零分母时分式取零。特别地，[多枚点窗的累积量](appell.md#带标号的测试)中为了兼容一枚线性测试而用的截断对数均可省略。下文也给出只要求一根任意弱外腿的估计。

## 用一个纯虚场控制长度下尾

先取 $u\ge0,\ \sigma(u)=1$。置
$$
   A=|V_u|^2,\quad X=\sqrt N V_u^1,\quad
   d=1-\mathbb E X^4/3,\qquad
      M(z)=\mathbb E e^{\sqrt{2z}X}.
$$
由[单轴零点乘积](../spur/field.md#一侧荷源)及[长度方差恒等式 (2)](gram.md#结论)，
$$
        M(z)=e^{a z}\prod_j(1+\lambda_j z),\quad
        a,\lambda_j\ge0,\quad a+\sum_j\lambda_j=1,\quad
                       \sum_j\lambda_j^2=d\le\frac2{N+2}.          \tag{2}
$$
有限图也可直接用偶磁配分的稳定逼近。压到变量 $z$ 后每个逼近的根为实负数，归一到常数项为一。对数一次和二次系数分别给出两份幂和。将 $\lambda_j$ 从大到小排列，对尾部用一次和有界，平方和一致趋零，因此取限时至多多出线性指数。对任意弱极限态中的固定有限窗也一样。

$M(t)\le e^t$ 于 $t\ge0$，$|M(-t)|\le1$。此外
$$
              0<M(-t)\le e^{-t}\qquad
                           (0\le t\le 1/(2\sqrt d)).
$$
$d=0$ 时上限为无穷。令 $B=\chi_N^2/N$ 与原图独立。由独立高斯向量的实或纯虚线性积分，结合整体内转动，
$$
                   \mathbb E e^{t A}=\mathbb E M(tB)
                                      \qquad(t\in\mathbb R).
$$
取 $s=c\sqrt N$，$c$ 充分小使 $2s\sqrt d\le1/2$。则
$$
 \begin{aligned}
   \mathbb E e^{s(A-1)}&\le \mathbb E e^{s(B-1)},\\
   \mathbb E e^{-s(A-1)}
          &\le \mathbb E e^{-s(B-1)}+e^s\Pr(B>2).
 \end{aligned}
$$
两行均有绝对常数界，直接用 $\mathbb E e^{zB}=(1-2z/N)^{-N/2}$。这给出同一非负窗的 (1)。对一般窗先各自归一，再分正负部分。各部分的 $\sigma$ 至多为一，每两部分之和的 $\sigma$ 至多为二。用平方极化及 Hölder 即得 (1)。

## 外端投到一个实色

取两点 $x,a$，$m=g(x,a)>0$。设有 $k$ 份窗对 $(u_j,v_j)$，各窗磁范数至多一。令
$$
        H=\max_{w=u_j,v_j}\frac{g(a,|w|)}{m},\qquad
                  L=1+\log(N/m).
$$
则
$$
    \boxed{\quad
       \left|\frac{\mathbb E[(s_a\cdot s_x)\prod_{j=1}^k D(u_j,v_j)]}{m}\right|
                      \le C_k L^k(1+H/\sqrt N).
       \quad}                                                       \tag{3}
$$
这里 $H$ 对带号窗也按绝对值计。若所有窗均支在 $g(a,i)\le C m$ 的区域内且一次范数至多 $\sqrt N$，则只付 $C'_k L^k$。同一估计适用于在 $s_a\cdot s_x$ 与这些 $D$ 上取联合累积量，因为每份普通矩已由 (1) 控制，只有一个块含远端。

写 $X=s^1$ 为**未放大**的一轴，$V_u^\perp$ 为其余 $N-1$ 轴组成的向量。由旋转，左边分子可将 $s_a\cdot s_x$ 换为 $N X_a X_x$。逐因子展开
$$
      D(u,v)=D^\perp(u,v)+\sqrt N X_u X_v,\qquad
      D^\perp(u,v)=\sqrt N(V_u^\perp\cdot V_v^\perp-g(u,v)).
$$
由 (1) 及同轴矩界，$D^\perp$ 也有绝对常数小指数矩。确实 $\|\sqrt N X_u\|_p\le C\sqrt p$，可由非负窗同轴偶矩和拆正负部分得到。

给定全图其它轴，$X$ 的符号为零场铁磁 Ising 系。$D^\perp$ 已确定，所有符号乘积期望非负。故对选出 $j$ 份 $X_u X_v$ 的一项，对 $2j$ 个窗换成绝对值以后，下述密度非负，
$$
   W=\frac{N^{1+j/2}}m\,
           \mathbb E[X_a X_x X_{w_1}\cdots X_{w_{2j}}
                                      \mid\text{全图其它轴}] .
$$
原项按绝对值至多为 $\mathbb E[W\prod |D^\perp|]$，乘积只过未选部分。若 $j=0$，$\mathbb E W=1$。若 $j\ge1$，有
$$
                     \mathbb E W\le C_k N^{-j/2}(1+H).              \tag{4}
$$
这可用[同一平面的带重数积和式 (1)](../discovery/charge.md#带重数的两端)。将每个 $X$ 写成平面正负荷之和的一半，平衡项的每一条配对边代价为 $2g/N$。其中 $a$ 所在边至多付 $2m(1+H)/N$，其余用磁范数 Cauchy。把 $N^{1+j/2}/m$ 乘回即得 (4)。

还有 $\|W\|_2\le C_k N^{-j/2}/m$，直接对全部 $X$ 用同轴矩。取 $p=\max(2,L)$，对 $W$ 在一次与二次范数间插值得
$$
         \|W\|_{p/(p-1)}
              \le (\mathbb E W)^{1-2/p}\,\|W\|_2^{2/p}
                          \le C_k(1+H/\sqrt N).
$$
$p=2$ 时直接用 $m^{-1}\le e^2$。最后对 $D^\perp$ 的乘积用 $p$ 阶范数，合并有限项即得 (3)。证明中没有把有号的 $s_a\cdot s_x$ 本身当成概率密度。
