# 普通无限单臂的两枚二荷响应与尖锐比例区间

**研究稿，待复核。** 采用[单远腿分解](tag.md)的模型、约定和子列。$G,K$ 为分离极限，$\alpha>0$ 是[普通磁链](../branch/identity.md)系数，$\beta=\lim t_R/q_R$。$Y$ 是先送到无穷的单次负磁腿。所有位置公式按分离开集上的密度理解。

## 结论

有
$$
 \boxed{\quad
  \langle Y U(x)\bar U(y)Z(u)\rangle
       =K(x-y)+2\alpha\beta\,G(x-y)G(y-u),\qquad
                       \alpha\le\beta\le 2\alpha .
 \quad}                                                              \tag{1}
$$
特别地，对从 $u$ 向无穷远的普通单臂，在 $x,y$ 处的有序时间二矩中仍可能有一个来自余图的非负项。令 $\mathcal T(dx)$ 为实际时间按 $m_R$ 归一后的空间测度的任一聚点，在互异的 $u,x,y$ 上有
$$
 \begin{aligned}
   \mathbb E_u\mathcal T(dx)/dx &=\tfrac{\beta}2 G(x-u),\\
   0\le\ \frac{\mathbb E_u\mathcal T(dx)\mathcal T(dy)}{dx\,dy}
    -\tfrac{\alpha\beta}2 G(x-y)\big[G(x-u)+G(y-u)\big]
                        &\le \tfrac12 K(x-y).                       \tag{2}
 \end{aligned}
$$
(1) 是对原始有源矩的等式。(2) 单独保留真实访问时间，在不同半径相隔充分多时，误差比主项低阶。下文不需要把 $K$ 在对角延拓为局部可积函数。

## 只依赖到负二荷的一个读数

由[单远腿分解 (1)](tag.md#结论)，先取 $n=1$。记 $g=G(x-y),\ d=K(x-y)$，$q=(Gf)(y)$。由[磁源的两插入计算](../branch/rankone.md#二荷号与三标记)和 $H=G$，
$$
             P_I=\alpha^2 p^2 q^2+4\alpha^2 g p q +d .
$$
取任意有限族非负的正磁窗，做实线性组合 $f_*$，要求 $(Gf_*)(y)=0$。在每个窗的参数实部均正处做 $f\mapsto f+\mathrm i s f_*$，$s$ 为任意实数。分母不变，$\ell(f)$ 一项的实部不变。故 $\Re(\mathrm i C_{xy}(f_*)/P_I)=0$。取 $q$ 正实，任意改变右半平面中的 $p$，分母并非总为实数，因而 $C_{xy}(f_*)=0$。这给出
$$
                         C_{xy}(f)=c(x,y)q .                         \tag{3}
$$
$c$ 可由一个非负窗作比读出，故可测，且在分离紧集上局部有界。用可数窗再稠密逼近，所取满测集与普通窗无关。

## 双荷数任意多时的两个极点

现在取任意 $n$，置 $g_j=G(x-y_j),\ d_j=K(x-y_j)$。由[多插入的公式 (3)](../branch/identity.md#加腿前后的两份多项式)，允许半径不同，直接把各项的边长分别代入，得到
$$
 \frac{P_I}{\prod_j \alpha q_j^2}
    =\alpha\left[
         \left(p+2\sum_j g_j/q_j\right)^2
                   -\sum_j(4g_j^2-d_j/\alpha^2)/q_j^2
                    \right].                                       \tag{4}
$$
确实含两枚不同负双荷的交叉项为 $8\alpha g_i g_j/(q_i q_j)$。由[磁链的二荷界](../branch/identity.md#磁读数的全部后果)，$0\le d_j\le4\alpha^2 g_j^2$。

$p,q_j$ 可独立取开右半平面值，同时令 $\ell(f)\to0$。在各自中心的邻近位置放一枚反号光滑概率窗，将系数除以自身的 $G$ 响应。该响应随靠近而趋于无穷，其它中心的贡献趋零。每次使用固定分离窗，然后取靠近极限。取 $q_j=g_j r$。置
$$
     D=\sum_j(4-d_j/(\alpha^2g_j^2)),\qquad
     A=\sum_j c(x,y_j)/(\alpha g_j),\qquad 0\le D\le4n .
$$
由 (3)、(4) 和[正实部的比](tag.md#逐项传递稳定性)，
$$
                \Re\frac{\beta p+A/r}
                              {(p+2n/r)^2-D/r^2}\ge0
                         \qquad(\Re p,\Re r>0) .
$$
令 $r$ 从右半平面趋向 $\mathrm i$。极限分母的两根是 $\mathrm i(2n\pm\sqrt D)$。若 $D>0$，取 $p=\mathrm i(2n\pm\sqrt D)+\epsilon$，乘 $\epsilon$ 再趋零，两个留数均须非负。若 $D=0$，二阶极点的首系数须为零，因沿右半平面内侧的射线逼近时二阶项的实部会变号。因此总有
$$
     \left|\sum_j\left(\frac{c(x,y_j)}{\alpha\beta g_j}-2\right)\right|
                                     \le\sqrt D\le2\sqrt n .         \tag{5}
$$
每个 $n$ 的结论在几乎处处的互异位置同时有效。固定满测集中的 $x$，若括号内大于某个正数的 $y$ 成正测度，则可在其中取任意大的 $n$ 违反 (5)。小于某个负数也相同。得 $c(x,y)=2\alpha\beta G(x-y)$，即 (1) 中的响应等式。以此得到连续代表，不需要先知道一根无穷远外腿下的分离解析性。

## 真实单臂和两壳的误差

在 $w\to\infty$ 之前，用[有序切口 (2)](../branch/cumulant.md#带符号的格点恒等式)读从 $u$ 至 $w$ 的一条链。当两枚切口都在这条链上时，负二荷 $y$ 在先、正二荷 $x$ 在后，因子为四。其余情形只能是两枚都在删链后的真空。最后这一项非负且至多为原图 $K$，对换 $x,y$ 后不变。故 (1) 的右侧扣去这个余图项，除以四再加上交换的一项，得到 (2) 的第二式。第一式用[单臂形状 (2)](flat.md#结论)及一访时间等于访问概率的一半。先对 $u,x,y$ 三处都取窗口。若固定根 $u=0$，把其它两处先按相对位置取测试，再共同平移一个格点窗平均；平移不变性给出同一结论。任意固定根用相同平移即可。

在有界区域取时间测度聚点时，[时间的高阶矩界](tag.md#一条远链和任意条近链)给出矩的一致可积。因而对每个固定、彼此分离的两个时间窗，(2) 直接适用。下面只在同一个窗的平方上另用格点的高阶界。

## 单臂比例的上界

选取一列二进 $s\downarrow0$，使得 $sR$ 最终都二荷合格于同一个 $\rho'<3$，合格常数也一致。这可以照[小尺度最大化](../branch/range.md#将荷二上界从内侧传回原点)，固定 $\rho<\rho'<3$，在 $r\le t$ 的二进值中最大化 $r^{\rho'}\sqrt{K(re_1)}$，再使 $t\downarrow0$。原 $R$ 的合格性去掉小 $r$ 尾，对每个固定 $s$ 在原列充分远处给出常数二。于是由[合格壳比较 (3)](../../embedding/association/residence-power.md#结论)，$G(z)\asymp G(se_1)$ 于 $s\le |z|_2\le2s$，常数与 $s$ 无关。并有 $\sqrt{K(se_1)}\lesssim G(se_1)$。

取非负非零光滑函数 $\phi$ 支撑于 $1<|z|_2<2$，$\phi_s(z)=s^{-3}\phi(z/s)$，写
$$
                    W_s=\frac{\int\phi_s\,d\mathcal T}
                                     {\int \phi_s(z)G(z)\,dz}
$$
于根 $u=0$ 的单臂。沿所选 $s$ 有 $\mathbb E W_s=\beta/2$，$\mathbb E W_s^2\lesssim1$。后一项由上述一致合格性和[单臂驻留 (2)](../../embedding/association/residence-power.md#结论)在 $sR$ 上直接得到。固定其中一个 $t$，由 (2) 有
$$
                       \lim_{s\downarrow0}\mathbb E W_s W_t
                                              =\alpha\beta/2 .
$$
确实 $x$ 在内壳、$y$ 在固定外壳时，$G(x-y)\to G(y)$ 一致。含 $G(y)$ 的另一主项及 $K(x-y)$ 的误差项都被趋于无穷的内壳归一消去。

对任意 $N$ 先依次选出 $N$ 个尺度，使每个交叉矩离 $\alpha\beta/2$ 至多 $1/N$。对 $W_s$ 的算术平均用均方下界，得
$$
                        \beta^2/4\le \alpha\beta/2+O(1/N).
$$
令 $N\to\infty$，得 $\beta\le2\alpha$。反向 $\beta\ge\alpha$ 已在[同号三角比较](flat.md#单臂的逐点极限)中得到。当 $\beta=2\alpha$ 时，这个多壳试验还有均方集中。尚未仅由该比较证明必然取到上端。
