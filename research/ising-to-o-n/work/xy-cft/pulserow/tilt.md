# 单张平面上的全部倍率与一份有界熵改动

**原格定理，研究推导待复核。** 取三维最近邻自由 XY 在 $\beta_\chi$ 的零场。设 $\mu$ 为真格上真角律，可同时附上与真角独立的私有随机数。依赖[六个面上的预测比较 (1)、(2)](../../continuity/prediction.md#结论)。下文的平面是坐标平面，可选其中一个格轴为第一轴。只要满足下述支撑，读数甚至可用三维真格。本页不假定全格距唯一性 W 或磁极限已共形。

## 读数及结论

取整数 $n_1<\cdots<n_k$，每项有长度 $r_i\ge1$，可以取 $r_i=M_i\lfloor e^{n_i}\rfloor$，其中 $M_i\ge1$ 不减且 $n_i\ge0$。一般只需
$$
             r_j/r_i\ \ge\ c_* e^{n_j-n_i}\qquad(i<j).
$$
第 $i$ 份读数 $X_i\in[0,1]$ 支在
$$
         Q_{A r_i}\cap\{x_1\ge a r_i\},\qquad 0<a<A<\infty ,
$$
$Q_R=[-R,R]^3\cap\mathbb Z^3$。各处可用自己的私有随机数，彼此独立。所有读数允许依赖格距。允许支撑之间重叠，不要求各半径用同一核。共同平移和格轴交换均可作。置 $p_i=E_\mu X_i$。存在常数 $C$ 只依赖 $a,A,c_*$ 及原模型，使任意实系数满足
$$
    \boxed{\quad
        \log E_\mu\exp\!\left(\sum_i t_i(X_i-p_i)\right)
                                  \le C\sum_i t_i^2 .
    \quad}                                                          \tag{1}
$$
特别地，任意一份概率改动 $\nu$ 都有
$$
    \boxed{\quad \sum_i|E_\nu X_i-p_i|^2\le4C D(\nu\Vert\mu).\quad}  \tag{2}
$$
这里的相对熵可以只算联合读数的两份律。若只在不同尺度之间独立地分别估计，就不能在右端只付一次费用。

取每个下标至多参加 $B$ 次的任意有向配对表 $\mathcal E$，不要求区间按时间互不相交，记
$$
  V_\mu(\mathcal E)=\sum_{(i,j)\in\mathcal E}(p_i-p_j)^2 .
$$
有
$$
  V_\mu(\mathcal E)\le 2V_\nu(\mathcal E)+16CB D(\nu\Vert\mu).       \tag{3}
$$
这里 $V_\nu$ 用 $\nu$ 的均值。特别若一份共同改动使每对均值相同，原始全部配对的平方和便由此改动的熵上盖。还可在 (2) 用给定任意同一外测 $Z$ 后的律，再对 $Z$ 平均，右端改成 $4C I_\mu((X_i)_i:Z)$。若 $X_i$ 是二值且 $p_i\in[b,1-b]$，$b>0$，由二点相对熵上界有
$$
       \sum_i I_\mu(X_i:Z)\lesssim_b I_\mu((X_i)_i:Z).              \tag{4}
$$
外测可在读数以外的量子系统上作，只须保留原边缘。对经典 $X_i$ 和未测量的量子 $Z$，这里没有使用 (4)。

## 正权乘积的六面预测

先取相邻 $n$ 之差都充分大。取实函数 $w_i>0$，支在与 $X_i$ 相同的格块，暂不含私有随机数，令
$$
 b_i=\frac{\sup w_i}{\inf w_i}-1,\qquad 0\le b_i\le b_*,\qquad
 H_i=\frac{\prod_{j\le i}w_j}{E_\mu\prod_{j\le i}w_j},\qquad H_0=1 .
$$
常数可暂依赖 $b_*$。以 $\Theta_l$ 表任一坐标垂直方向上距原点 $l$ 的整面反射。对支在 $Q_{l-1}$ 的实函数置
$$
   M_F(l)=\max_{\Theta_l}
             \big(E_\mu[(F-E_\mu F)\Theta_l(F-E_\mu F)]\big)^{1/2}.
$$
六个反射半范数各有三角不等式。令 $l_i=\lceil(A+2)r_i\rceil$、$u_i=M_{H_i}(l_i)$，$u_0=0$。因
$$
                    |H_i-H_{i-1}|\le b_i H_{i-1},
$$
对**每个方向**同时有
$$
 M_{H_i-H_{i-1}}(l_i)\le b_i\sqrt{1+M_{H_{i-1}}(l_i)^2}.
$$
这里仅用反射后乘积的逐点上界、$H_{i-1}\ge0$ 和两份 $H$ 均值为一，未将一个半空间的条件期望误作联合外部的条件期望。由[逐尺度反射比较 (1)](../../continuity/prediction.md#结论)，
$$
 \begin{aligned}
       u_i&\le b_i+C_0(1+b_*)\sqrt{r_{i-1}/r_i}\,u_{i-1},\\
   \left|\log \frac{E_\mu H_{i-1}w_i}{E_\mu w_i}\right|
            &\le C_1 b_i\sqrt{r_{i-1}/r_i}\,u_{i-1}.                \tag{5}
 \end{aligned}
$$
首项没有前驱时把带 $u_{i-1}$ 项置零。第二式在第一轴正向、距原点 $\lfloor a r_i/2\rfloor$ 的整面作反射 Cauchy 不等式，先把 $H_{i-1}$ 的反射半范数从 $l_{i-1}$ 推到此面，$w_i$ 只用普通标准差。对数的分子、分母都至少为 $\inf w_i$。上述面的位置对 $i\ge2$ 满足要求，只须相邻 $n$ 之差大于一个固定数。

取 $L$ 充分大，若 $n_i-n_{i-1}\ge L$，(5) 中的递推系数至多 $1/2$。展开、求和得
$$
 \left|\log E_\mu\prod_i w_i-\sum_i\log E_\mu w_i\right|
   \le C_2\sum_{j<i} b_i b_j\,2^{-(i-j-1)}
                       \sqrt{r_{i-1}/r_i}\ \le C_3\sum_i b_i^2.      \tag{6}
$$
可将 $1/2$ 换成 $C_0(1+b_*)c_*^{-1/2}e^{-L/2}$。不要求 $k$ 有上界。

对 $|t_i|\le1$ 取 $w_i=E[\exp(t_i(X_i-p_i))\mid\text{真角}]$，则 $b_i\le e^{|t_i|}-1\le2|t_i|$。给定真角后这些私有处理独立。每个 $\log E_\mu w_i\le t_i^2/8$，因其二阶导数是区间长度一的变量在倾斜律下的方差。其余 $|t_i|>1$ 可直接付 $|t_i|\le t_i^2$。这就证明了大步长情形的 (1)。通常的整数表按 $n_i$ 模 $L$ 分组，不同组间直接用 Hölder，组内用已证的任意系数版本，只多一个固定倍数。最后用相对熵变分式，令 $t_i=(E_\nu X_i-p_i)/(2C)$，得到 (2)。(3) 用平方三角不等式按每个端点的重数求和即可。

## 稀有历史和任意次序

再取二值 $X_i$。设给定真角后概率在 $[b,1-b]$，$b>0$。选 $L=L(a,A,c_*,b)$ 充分大，下文每个 $n_i-n_{i-1}\ge L$。在任意指定的历史 $X_1=x_1,\ldots,X_{i-1}=x_{i-1}$ 上，
$$
 \boxed{\quad
   |\Pr(X_i=1\mid x_1,\ldots,x_{i-1})-p_i|
                        \le C_b\sqrt{r_{i-1}/r_i}.
 \quad}                                                            \tag{7}
$$
确实将前 $i-1$ 个 $w_j$ 取为相应结果的条件概率，它们的正底使 $u_{i-1}$ 由 (5) 一致有界。对第 $i$ 项以同一反射估计作差。若给定历史后才以事先列表中的规则选择本张片上的概率核，只须把 $p_i$ 换成所选核在原态的无条件概率，(7) 仍对每一历史成立。因为前史固定以后，条件密度依然是 (5) 的那个乘积。

以下取固定核。以 $\mathbb P$ 表这 $k$ 位联合律，$\pi$ 为任一排列，$\mathbb P^\pi$ 为在第 $i$ 位输出原第 $\pi(i)$ 位的律。记
$$
  v_\pi=\sum_i(p_{\pi(i)}-p_i)^2,\qquad
                \epsilon=\sum_{i=2}^k r_{i-1}/r_i .
$$
则
$$
 \begin{aligned}
   c v_\pi &\le D(\mathbb P^\pi\Vert\mathbb P)
                              \le C_b(v_\pi+\epsilon),\\
   e^{-C_b(v_\pi+\epsilon)}
       &\le \sum_x\sqrt{\mathbb P(x)\mathbb P^\pi(x)}
                              \le 2 e^{-c v_\pi}.                    \tag{8}
 \end{aligned}
$$
下界 (2) 对任意整数表成立，亲和度上界也不要求稀疏。后者确实只需统计量 $\sum_i(p_{\pi(i)}-p_i)X_i$，两律的均值之差为 $v_\pi$。以均值中点判别，由 (1) 各自的错误概率至多 $\exp(-c' v_\pi)$。在两侧分别用 Cauchy 即得。

为证熵上界，令 $Q=\bigotimes_i\operatorname{Bern}(p_i)$。由 (7)、链式公式和概率正底，
$$
 \begin{aligned}
 D(\mathbb P\Vert Q)&\le C_b\epsilon,\\
 D(\mathbb P^\pi\Vert Q)
   &=D(\mathbb P\Vert Q)
       +\sum_i D(\operatorname{Bern}(p_{\pi(i)})
                              \Vert\operatorname{Bern}(p_i))
                   \le C_b(\epsilon+v_\pi).
 \end{aligned}
$$
对任意 $\mathbb R$，将第 $i$ 位在 $\mathbb R$ 给定同一过去后的条件均值先与 $p_i$ 比较，再用 (7) 与 $\mathbb P$ 比较。二值相对熵的平方上下界和链式公式给
$$
            D(\mathbb R\Vert\mathbb P)
                 \le C_b[D(\mathbb R\Vert Q)+\epsilon].
$$
这就给出 (8) 首行。未使用逆序的 (7)。亲和度下界由 Jensen 得到。

## 将一组配对改到同一均值所需的最小熵

若 $\mathcal E$ 为任意互不共用下标的配对，则在带私有噪声的二值条件下，有
$$
 \boxed{\quad
 c V_\mu(\mathcal E)
   \le \inf_{\nu:\ V_\nu(\mathcal E)=0} D(\nu\Vert\mu)
   \le C_b V_\mu(\mathcal E).
 \quad}                                                            \tag{9}
$$
可在原格和私有随机数的联合空间，或仅在输出空间中取下确界，不要求稀疏。下界是 (3)。上界甚至可以保持真角的律不动。若 $p_i<p_j$，令 $m=(p_i+p_j)/2$，将 $i$ 的条件概率 $u_i$ 改为
$$
             u_i+\frac{m-p_i}{1-p_i}(1-u_i),
$$
将 $j$ 的条件概率 $u_j$ 改为 $u_j-(p_j-m)u_j/p_j$。反序同理。各处的均值变为 $m$，各条件概率只改了 $O_b(|p_i-p_j|)$，相对旧概率的条件相对熵是平方量。按原条件结果重加权即可在原私有随机数上实现。各处仍条件独立，故合计得上界。投到结果空间只会减少熵。

用于实际有序访问时，(3)、(8)、(9) 中可把所有前半段的样本同后半段的样本逐一配对。即使每一对跨越的时间区间有共同内点，(3)、(9) 也不多付任何区间重叠数。下文的[单臂检验](ballot.md)说明非唯一性为何迫使有这样的配对。此处尚未给出使这些配对均值相等的低熵改动。
