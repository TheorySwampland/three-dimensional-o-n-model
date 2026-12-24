# 只检验自由端向量的预解式

**研究推导，待复核。** 对[半步采样](../../../ising-to-o-n/work/ising-ii/prism/sampling.md)，可把靠近每个样本的实时间控制都移到同一个自由端上，不需要构造转移算子对数的局部分解。得到的检验是一个关于实函数的带正核范数，或单侧点态界。尚未给出检验所需的上界。

## 一个实参数

在横截面 $B$ 的自由柱上，沿用[自由端的记号](../../../ising-to-o-n/work/ising-ii/center.md)，$T=U C_B U$，$b=U\mathbf1$。取
$$
        P=T/\|T\|,\qquad Z=\langle b,P^{2L}b\rangle,\qquad
        v_t=P(P+tI)^{-1}b\quad (t>0).
$$
这里 $P$ 是正自伴单射，积分核逐点为正。把实函数的负部记为 $v^-=\max(-v,0)$，设
$$
           R_L=\sup_{t>0}\frac{\|P^L v_t^-\|_2}{\sqrt Z}.
$$
横边长度都与 $L$ 同阶。给定固定 $C$ 使[短区间采样的式 (1)](../../../ising-to-o-n/work/ising-ii/prism/comb.md#半整数样本附近的短区间)成立，其中指数率记作 $M_L\ge1$，可取 $C\log^2(2L)$。在无磁化时也可用[自由端的较小指数](charge.md#结论)取 $M_L=C_\nu[1+\log^{2-\nu}(2L)]$，取适用范围内的 $\nu>0$。若
$$
    \boxed{\qquad
         \log(1+R_L)=o(L\log L/M_L),
     \qquad}                                                         \tag{1}
$$
则普通自由柱的每个固定中心聚点沿柱方向平移不变。三方向都满足时，在零磁化点得普通居中自由盒全列局部收敛。

例如只须对全部 $t$ 有
$$
       v_t\ge -L^{C_1} b,\quad\text{或对全部 }t\text{ 有 }
       v_t\le L^{C_1} b
$$
之一，$C_1$ 任意固定。也可逐 $t$ 选择方向。事实上 $\|P^L v_t\|_2\le\sqrt Z$，故已知正部时用 $v_t^-=v_t^+-v_t$ 即可。点态界中多项式可换成对数满足 (1) 的因子。

## 从端向量到全部样本

按实核作用，$P^j$ 对 $j$ 为非负整数时保持函数逐点非负。于是
$$
      \|P^L |v_t|\|_2\le (1+2R_L)\sqrt Z .
$$
记 $A=|B|$，有
$$
    \int_0^\infty
       \big\|P^L\big|v_t-b/(1+t)\big|\big\|_2\ \frac{dt}t
                  \le C(1+A)(1+R_L)\sqrt Z .                        \tag{2}
$$
确实在 $e^{-c(1+A)}\le t\le e^{c(1+A)}$ 上直接用前一项的三角不等式。$P^{-1}b=\|T\| C_0^{-1}U^{-1}\mathbf1$，其中 $C_0$ 是 $C_B$ 在常值向量上的本征值，故 $\|P^{-1}b\|_2+\|b\|_2\le e^{C(1+A)}$。同样 $\sqrt Z\ge e^{-C(1+A)}$，只需取首态投影并用正首向量的最大最小比至多 $e^{C A}$。在小端
$\|v_t-b\|_2\le t\|P^{-1}b\|_2$，大端 $\|v_t\|_2\le\|b\|_2/t$。故 $c$ 取充分大便得到 (2)。

对 $0<\Re z<1$，通常的 Beta 积分给
$$
       P^z b-b=\frac{\sin\pi z}{\pi}\int_0^\infty
          t^{z}\left(v_t-\frac{b}{1+t}\right)\frac{dt}t .
$$
按刚才的两端二范数界，可在 $\Re z=0$ 使用同一式子。积分先截断后用三角不等式，最后二范数取极限。对 $|y|\le1$ 得
$$
          \|P^L|P^{\mathrm i y}b|\|_2
             \le \big[1+C |y|(1+A)(1+R_L)\big]\sqrt Z.              \tag{3}
$$
绝对值是逐点的复数模。

[一步插入](../../../ising-to-o-n/work/ising-ii/prism/layer.md#一步插入)所用的有界两层测试 $D$，在半整数位置 $a$ 加虚部 $\mathrm i y$ 后，恰把两端的 $b$ 换成带纯虚幂的向量。具体地，写 $P_D$ 为该步插入后仍除以同一 $\|T\|$ 的算子，令 $l=L+a-1/2,\ r=L-a-1/2$，有
$$
       f_L(a+\mathrm i y)=
        Z^{-1}\langle P^l P^{-\mathrm i y}b,
                         P_D P^r P^{-\mathrm i y} b\rangle .
$$
这一步两边的幂号相同，内积对第一变量共轭线性。由逐点核界 $|P_D|\le\|D\|_\infty P$ 及 $l+1+r=2L$，得到
$$
  |f_L(a+\mathrm i y)|\le
         \|D\|_\infty\,\frac{\|P^L|P^{-\mathrm i y}b|\|_2^2}Z .
$$
故取 $\delta_L=[8(1+A)(1+R_L)]^{-1}$，便在所需全部短线段上有固定上界。由 (1)，$M_L\log(1/\delta_L)=o(L\log L)$。应用[短线段与再次采样](../../../ising-to-o-n/work/ising-ii/prism/comb.md#再用半步采样)即得结论。

## 一份只读层内作用的变分问题

写 $W=U^2$、$k=t\|T\|$、$C=C_B$，则有
$$
    h_k=v_t/b=C(C+kW^{-1})^{-1}\mathbf1 .
$$
这里 $W^{-1}$ 是乘子。$h_k$ 恰是如下严格凸泛函的唯一极小元，
$$
    \|C^{-1/2}h\|_2^2
                    +k^{-1}\int W(x)|h(x)-1|^2\,dx .
$$
定义域为 $C^{1/2}$ 的像，$dx$ 为截面上的乘积先验。将 $h_k=Cg$ 代入，即有 $k g=W(\mathbf1-h_k)$，满足一阶条件。这个极小问题只用层内真实球面铁磁作用和各点的球面卷积张量积。它的粗略估计 $\|C^{-1/2}h_k\|_2\le\|C^{-1/2}\mathbf1\|_2$ 对其中一个点值可丢掉面积阶的指数因子。即使只需单侧控制，也不能直接从 $C$ 的核逐点正推出 $(C+kW^{-1})^{-1}\mathbf1$ 逐点非负。

## 保留有限阶，而不在预解式积分内取模

取
$$
       p_L=\left\lceil 20 M_L^2/\log L\right\rceil+1,\qquad
       B_j=(\log P)^j b,\qquad
       R_{L,j}=\frac{\|P^L |B_j|\|_2}{\sqrt Z}.
$$
可将 (1) 换成
$$
        \boxed{\qquad
          \max_{1\le j<p_L}\frac1j\log(1+R_{L,j})
                     =o(L\log L/M_L).
          \qquad}                                                    \tag{4}
$$
这里 $P^{-1}b$ 存在，所有 $B_j$ 都在二范数空间中。事实上对上一节的短线段在 $y=0$ 处求导，核支配及 Cauchy 给
$$
         |f_L^{(j)}(a)|\le
                   \|D\|_\infty\sum_{k=0}^j\binom jk R_{L,k}R_{L,j-k}.
$$
其中 $R_{L,0}=1$。故 (4) 给出[短线段的有限阶条件 (7)](../../../ising-to-o-n/work/ising-ii/prism/comb.md#有限阶的版本)，取多一阶不影响使用。也可以把 $B_j$ 中的 $\log P$ 换成 $\log P+cI$，$c$ 可随柱改变，因为两端的相同相位在实时间内积中抵消。

## 一个积例子

有些张量积截面满足 (4)，但不满足 (1)。以下只用于比较检验，不是三维原格柱的反例。取一根横截面只有两个点的固定小柱，两点之间有严格正层内耦合，两根竖线上各用同一严格正作用。用 $P_0,b_0$ 表示归一转移和自由端，$\Omega$ 为单位正首向量，$a=\langle\Omega,b_0\rangle>0$。$b_0$ 不是首向量，因为若是，$C_B U^2\mathbf1$ 为常数，而 $C_B$ 单射且保持常数空间，$U^2$ 又不恒为常数。

有某个 $0<y\le1$ 使
$$
                  a'=\langle\Omega,|P_0^{\mathrm i y}b_0|\rangle>a .
$$
事实上不等号改成大于等于总成立。若处处取等，由 $\Omega$ 严格正及 $\langle\Omega,P_0^{\mathrm i y}b_0\rangle=a$ 得 $P_0^{\mathrm i y}b_0$ 几乎处处为非负实数。对一列趋于零的 $y$ 取虚部除以 $y$，得 $(\log P_0)b_0=0$，矛盾。

取 $k=L^2$ 份不相交的相同小柱，$P=P_0^{\otimes k},\ b=b_0^{\otimes k}$。则
$$
  \frac{\|P^L |P^{\mathrm i y} b|\|_2}{\sqrt Z}
     \ge \left(\frac{a'}{\|P_0^L b_0\|_2}\right)^k
     \ge e^{c k}
$$
对充分大的 $L$ 成立。代入 (3)，或其对实参数 $y$ 的同一证明，得 $\log(1+R_L)\ge c' k$。该例中 $A=2k$，(2) 的首态及两端估计仍然一致。不可能依靠 (1) 中的正负部控制来消除此损失。

反之，取 $B^0_j=(\log P_0)^j b_0$，有 $\|B_j^0\|_2\le j!\|P_0^{-1}b_0\|_2$，因为 $|\log x|^j\le j!/x$ 对 $0<x\le1$ 成立。$j\ge1$ 时
$$
       \frac{\|P_0^L |B_j^0|\|_2}{\|P_0^L b_0\|_2}\le C j! .
$$
把张量积对数展开成 $k$ 个对易项的和，按各项出现数 $j_1+\cdots+j_k=j$ 用三角不等式，$j_i=0$ 取精确的比值一，得到
$$
       R_{L,j}\le j! C^j\binom{k+j-1}j\le [C(k+j)]^j .
$$
所以即使按 $M_L=C\log^2(2L)$ 也满足 (4)。这说明以有限阶条件继续时，要保留积分中的抵消或对数在张量积上的可加性。
