# 去掉一只圆盘的剪切响应

**条件定理，研究推导待复核。** 采用[相邻两层剪切的远端下界](shear.md)及其四点假设。以下把 $B>0$ 化为同一格点表中，半径等于磁点深度的一只圆盘**外部**保留多少剪切响应。不作两套深度之间的直接比较。圆盘外的相对量有严格正下界；仍未达到临界常数 $1/8$。

## 原格几何

取整数 $N,m\ge1$，两外点为 $(-m,0)$ 和 $(m+1,2N e_1)$。$J(N,m)$ 的第 $x\in\mathbb Z^2$ 项记作 $J_x$，即
$$
       J_x=\frac1{2 b_N^2}\left\langle
        s^1_{(-m,0)}s^1_{(m+1,2N e_1)}
        (s^-_x\cdot s^+_{x+N e_1}-s^-_{x+N e_1}\cdot s^+_x)
                                             \right\rangle .
$$
$-$、$+$ 分别为切口两边第零和第一层。以欧氏长度计算切口中点到两外点中点的距离，写
$$
 J_{>a}(N,m)=\sum_{|x-N e_1/2|>a m}J_x,\qquad
 R_{>a}(t)=\lim_N
         \frac{J_{>a}(N,[tN])}{N b_N^2 L(N,[tN])}
                         \qquad(a>0).
$$
这里 $L$ 为[原格真正位移](../mirror/contact.md#结论)。因[单项和式的尾](../mirror/seam.md#整面上的绝对尾)及圆周为零面积，极限存在；只需对每个固定 $t$ 取极限。与 $J(N,[tN])$ 相除得
$$
             p_a(t)=\frac{R_{>a}(t)}{R(t)}
                  =\lim_N\frac{J_{>a}(N,[tN])}{J(N,[tN])}
                             \qquad(t\gg1).
$$
这里以有号和相除，没有假设各项非负。

记 $\lambda=1+a^2$。则存在 $\eta>0$，对每个固定 $a>0$，
$$
  \boxed{\qquad
        p_a(t)=\lambda^{-3}\frac{R(\lambda t)}{R(t)}+O_a(t^{-\eta}),
        \qquad
        \lim_{t\to\infty} p_a(t)=\lambda^{-d_*}
                     \in\big(\lambda^{-(q+2)},\,\lambda^{-3}\big] .
       \qquad}                                                     \tag{1}
$$
特别地，$a=1$ 时远端保留率严格大于 $2^{-(q+2)}$。若二腿径向空间的有界能带有限维，或只要求三的右侧有正谱隙，则
$$
              B>0\quad\Longleftrightarrow\quad
                        \lim_{t\to\infty} p_1(t)\ge\frac18 .          \tag{2}
$$
不加任何谱隙时，仍有精确的单侧检验
$$
       \boxed{\qquad B>0\quad\Longleftrightarrow\quad
         \sum_{j\ge j_0}\left(\frac18-p_1(2^j)\right)_+
                           <\infty .
              \qquad}                                              \tag{3}
$$
任取足够大的 $j_0$。例如在原格的迭代极限上只要证明 $p_1(t)\ge1/8-C(\log t)^{-1-\epsilon}$，即得[四点升全阶](../mirror/scalar.md)。

## 角平均后的径向积分

沿用[过面方向导数 (4)–(5)](shear.md#先作一次方向导数)，令 $h=1/t$。将每个平面积分限于 $|y|>a$，其它步骤不变。确实对 $|\lambda'|\le1$ 的外腿切向位移，平面截断和内端的角导数、外端的位移导数均可交换。圆盘始终以两外点中点为心，外点采用相反方向各移动 $\lambda'/2$ 的写法。关于 $\lambda'$ 的奇性仍成立。于是任取 $d_*<\sigma<q+2$，高带在截断后归一化的总费用仍为 $O(t^{3-\sigma})$。

在低带中，对外端在 $\lambda'=0$ 取一次位移导数。按[正系数的计算](shear.md#低能带的正系数)，除去不依赖 $y$ 的权，恰剩
$$
        (1+|y|^2)^{-d}\left(1-\frac{2y_1^2}{1+|y|^2}\right).
$$
角平均为 $(1+|y|^2)^{-d-1}$，故
$$
      \frac{\int_a^\infty r(1+r^2)^{-d-1}\,dr}
           {\int_0^\infty r(1+r^2)^{-d-1}\,dr}=(1+a^2)^{-d}.
$$
从而
$$
 R_{>a}(t)=\int_{[3,\sigma)}
          \frac{8\pi\,2^d}{q d}\,\lambda^{-d} t^{3-d}\,dB_2(d)
                                +O_a(t^{3-\sigma})
             =\lambda^{-3}R(\lambda t)+O_a(t^{3-\sigma}).           \tag{4}
$$
取 $d_*<d'<\sigma$，则 $R(t)\gtrsim t^{3-d'}$。由[谱底和正规变化](shear.md#取谱底)，得 (1)，可取 $\eta=\sigma-d'$。在有隙时，$d_*=3$ 必有 $B_2(\{3\})>0$，这就给 (2)。

## 从逐盘比例到端点

将 (4) 中 $a=1$，置 $u_j=R(2^j)$。则
$$
          \frac{u_{j+1}}{u_j}= 8p_1(2^j)+O(2^{-\eta j}).
$$
又由[正谱和 (3)](shear.md#谱测度)，$u_{j+1}/u_j\le1+C2^{-\eta j}$，因为主项单调不增。比值的极限 $2^{3-d_*}$ 严格正，故正对数部分可和，负对数部分可和当且仅当 (3) 右侧成立。望远镜后等价于 $u_j$ 有严格正的极限。由同一个正谱和，该极限恰为 $32\pi B/(3\Delta)$，得到 (3)。
