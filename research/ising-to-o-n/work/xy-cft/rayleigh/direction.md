# 改变推进方向时的一阶响应

**固定共形聚点上的推导，待复核。** 采用[保球零次的极限 (3)](endpoint.md#从三次到零次)及[切向平移和伸缩的零频](../screening/zero.md)。在一阶变化中，三枚法向导数有一枚换成混合转动。还给出当原四形式为一枚外微分时，同一临界项具体取哪些分量。

## 极点变化

取该页的双曲模型和 $K$ 不变标量 $g$，所有输入及固定阶生成元导数满足[零频的条件 (2)](../screening/zero.md#定义和积分)。可取小帽界，或各自严格支在北半球或南半球的紧子集。令 $Q$ 为该处的对称实双线性型。$\nu\in S^2$，$p_\nu=(1,\nu)$，取推进极限
$$
       R_\nu(W)=\lim_{t\to\infty}
             \langle W,V_{k a_t}\mathcal D(g)\rangle,\qquad k e_3=\nu .
$$
由于 $\mathcal D(g)$ 为转动标量，不依赖同方向的标架。取 $\nu=e_3$ 处的单位切向 $e_i$，$i=1,2$，记 $N_i$ 为将 $e_3$ 送到 $e_i$ 的相应无穷小转动，即 $N_1=M_2,\ N_2=-M_1$。此处用[赤道平图](endpoint.md#检测常数等于一枚赤道值)的法向平移 $P=L_0+L_3$、切向平移 $T_i=B_i-N_i$、伸缩 $D_*=B_3$。物理图中的 $L_i$ 给混合转动，速度为 $\eta\partial_{z_i}-z_i\partial_\eta$。有
$$
 \boxed{\quad
   8\pi\,\partial_i R_{e_3}(W)
       = Q(P N_i W,P^2 g)
       = 3 Q(W,P^2 L_i g).
       \quad}                                                       \tag{1}
$$
$\partial_i R_{e_3}$ 指改变 $\nu$，不是作用在物理空间的微分。

第一等式是将转动移给 $W$，再用[零频式 (4)](../screening/zero.md#保球端项)。以下证明第二等式。将[端点积分](endpoint.md#把推进端移到无穷远)中的三枚导数转回输入，对每个 $x\in\mathbb H^3$ 取任一个 $h_xo=x$，则
$$
        8\pi R_\nu(W)
           =\int_{\mathbb H^3}
                       \langle W,V_{h_x} L_{\ell_\nu(x)}^3 g\rangle\,dV(x),
        \qquad
          \ell_\nu(x)=
             \frac{h_x^{-1}p_\nu}{x_0-x_{\rm sp}\cdot\nu} .
                                                                    \tag{2}
$$
$\ell_\nu$ 的时间坐标为一，空间坐标为单位向量。变换标架时三枚导数一起转动，故不影响积分。

可在 (2) 中对 $\nu$ 取一阶导数。事实上由 Lorentz 内积，单位切向的微分长度为 $(x_0-x_{\rm sp}\cdot\nu)^{-1}$。可以直接对分子和归一因子求导，分子是零长度且与其导数正交，归一后导数时间分量为零。取 $x=(\cosh r,n\sinh r)$，则该长度对 $n$ 的概率平均为 $r/\sinh r$。所以按[矩阵元 (1)](endpoint.md#约定)，导数的积分绝对值在 $r>R$ 处至多
$$
          C\int_R^\infty (1+r)e^{-(2\Delta-1)r}\,dr .
$$
上盖对 $\nu$ 一致。积分本身也有[同一类尾界](endpoint.md#把推进端移到无穷远)，先在有限半径微分再取极限即可。

现固定 $h_x=V(z,s)$ 所对应的半空间运动，$s=(x_0-x_3)^{-1}$。在 $\nu=e_3$ 有 $\ell_\nu=p_{e_3}$，且 $\partial_i\ell_\nu=s e_i$。确实该标架的逆在光锥射影中先作水平平移再缩放 $s^{-1}$。平移在无穷远的切向导数为恒等，伸缩在该点的切向导数为 $s$。因此导数下的横向算子为
$$
            s\big(L_iP^2+P L_i P+P^2L_i\big).
$$
$s\,dV(x)=s^{-2}dz\,ds$ 恰给 $Q$。因 $[L_i,P]=T_i$ 且 $P$ 与 $T_i$ 交换，三项之差在 $Q$ 下都由切向平移消去，从而得 (1)。

令 $W$ 任取上述光滑测试。如果 $R_\nu(W)$ 对 $\nu$ 恒定，则 $Q(W,P^2L_i g)=0$。特别在各阶导数有二阶矩且自身可用作测试时，有
$$
                  Q(P^2 L_i g,P^2 L_i g)=0 .
$$
此结论需方向独立性，单独[最后一步的标量调和性](../sampling/last.md#对一次余项取散度)不提供这个条件。

## 外微分的两个来源

对任意固定 $W$ 写
$$
                     [a]=Q(W,P^2 a).
$$
所有读数和导数仍要求[绝对积分 (2)](../screening/zero.md#定义和积分)。由[平移和伸缩 (3)](../screening/zero.md#正平方)有 $[T_i a]=0$、$[D_* a]=-[a]$。若 $v_i$ 按 $K$ 的标准向量变换，则
$$
             \left[\sum_i B_i v_i\right]=-3[v_3].                 \tag{3}
$$
这里和式取遍三方向。确实 $N_i v_i=-v_3$ 对 $i=1,2$ 成立，另有 $B_3=D_*$。同理对按两个标准指标变换的任意矩阵 $\beta$，
$$
      \left[\sum_i B_i\beta_{i3}\right]
                             =[\operatorname{tr}\beta-4\beta_{33}].
                                                                    \tag{4}
$$
因为 $N_i\beta_{i3}=-\beta_{33}+\beta_{ii}$ 对前两项成立。

若 $\gamma$ 是[相对四形式](cartan.md#相对四形式)，取[三次来源 (9)](endpoint.md#在原四形式上的取值)的 $f,g$，则
$$
                  [g]=[f_0+3 f_3].
$$
当 $\gamma=d\pi$ 为相对三形式的外微分时，把 $\pi(B_1,B_2,B_3)$ 记为 $u$。将 $\pi$ 的两枚推进输入取三维体积对偶，余下横向一次的协指标用 Lorentz 度量升起。用 $b_{i0},\beta_{ij}$ 表该时间分量及空间矩阵。则
$$
 \boxed{\qquad
        [g]=4[\operatorname{tr}\beta-3\beta_{33}]
                              +[(L_0-3L_3)u] .
       \qquad}                                                       \tag{5}
$$
具体地，只有 $d_H\pi_{2,1}$ 和 $d_M\pi_{3,0}$ 进入 $\gamma_{3,1}$。第一份给[三次扭曲](../screening/green.md#解最高次)的
$$
     f_0=\sum_i B_i b_{i0}+\operatorname{tr}\beta,\qquad
                       f_j=\sum_i B_i\beta_{ij}+b_{j0}.
$$
于是 $g=\operatorname{tr}\beta-\sum_{i,j}B_j B_i\beta_{ij}$。用 (3)–(4) 得 (5) 第一项。第二份把横向输入放在三个推进以后，给协指标 $-L_a u$，升起后恰有 $f_0=L_0u,\ f_j=-L_j u$。这给 (5) 第二项。

特别地，若 $\pi$ 来自伸缩路径上的内乘 $\iota_D\gamma$，则 $u=\gamma(D,B_1,B_2,B_3)=-f_0$，上式第二项一般仍须保留。在[向北点缩放](cartan.md#读数和支撑)时，$\beta_{ij}$ 的 $\sigma^{-3}$ 主项是纯迹，因为 $B_i,C_i$ 在共轭后共同的最高项为 $P_i/(2\sigma)$，三枚平移作外积只留下体积张量。这份纯迹被 (5) 第一项精确消去。$u$ 的 $\sigma^{-3}$ 项没有这一消去。因而不能仅由两份四形式相差局部外微分断言在任意真实测试上的端项相等。
