# 普通桥顺时擦环后的无序删除

**研究推导，待复核。** 有限图零场铁磁 XY，$C_{ij}=J_{ij}/2=C_{ji}$，$C_{ii}=0$，$0\le p_i\le1$，$q_i=p_i^2$。磁腿各带一个 $p$，故核为
$$
                     F^p_{ij}=p_i p_j G^{pJp}_{ij}.
$$
给定普通开链，从第一顶点开始，每次沿当前顶点**最后一次离开**的边继续，直到终点。这是[顺时擦环](../../loop/erasure.md#擦环换尾)。以下对未定向几何不作额外平均，任意步列均按原有的行进方向擦环。用到的是[绝对时间密度](../../os/vector/suffix.md#时间密度)和[真空根闭迹的删除](../interior/damping.md)。与只给定有限箭头图后的擦环换尾不同，下面把整张真空图也积掉。

## 前缀及活动端

引入形式变量 $d_i$，置 $D=\mathrm{diag}(d_i)$。对顶点集 $S$ 写
$$
 \begin{aligned}
   \Delta_S&=\det(I-D C)_{\overline S,\overline S},\qquad
   K^S=(I-D_{\overline S}C_{\overline S,\overline S})^{-1}
                                             D_{\overline S},\\
   d_S&=\prod_{i\in S}d_i,\qquad
   \mathcal B[A](q)=\sum_n [d^n] A\,\prod_i q_i^{n_i}/n_i! .
 \end{aligned}
$$
$D_{\overline S}$ 是余集上的对角矩阵，$K^S$ 在删去的点补零，$\Delta=\Delta_\varnothing$。令 $Z(q)$ 为边强 $pJp$ 的真空配分。定义
$$
    M_q(S)=\frac1{Z(q)}\,\mathcal B\!\left[
                       d_S\frac{\Delta_S}{\Delta^2}\right](q),
 \qquad
    K_{q,S}(u,v)=
      \frac{\mathcal B[d_S\Delta_S K^S(u,v)/\Delta^2](q)}
           {Z(q) M_q(S)} .                                         \tag{1}
$$
只在 $M_q(S)>0$ 时用第二式。$\Delta_S/\Delta^2$ 系数非负，因为其对数是所有定根有向闭步的权除以长度的和，其中碰到 $S$ 的闭步算两次，其余算一次。以上函数在 $d=0$ 附近解析，所以 $\mathcal B$ 后在每个有界 $q$ 区间绝对收敛。无需 $C$ 的算子范数小于一。

设一段指定的自避前缀为 $\gamma=(x_0,\ldots,x_l=u)$，记 $S=\{x_0,\ldots,x_{l-1}\}$，$C(\gamma)=\prod_{j<l}C_{x_j x_{j+1}}$。从 $x_0$ 到 $v$ 的普通桥上，其擦环结果以这段开始的未归一质量为
$$
 \boxed{\qquad C(\gamma) M_q(S) K_{q,S}(u,v) .\qquad}                 \tag{2}
$$
特别地，以恰好 $\gamma$ 结束的质量为 $C(\gamma) M_q(S\cup\{u\})$。给任意非负终点窗 $g$，条件于这段的终点后验是
$$
                 g_v K_{q,S}(u,v) \big/ K_{q,S}(u,g).
$$
只要曾经过的擦环顶点集 $S$ 和当前位置 $u$ 相同，前段在 $S$ 内的形状、次序都无须保留。这里未条件于擦去部分的实际时间。即使同一条未擦环路由两端擦起可能不同，擦环后整段的律仍有精确反向对称，由 (2) 最后一种情形直接得到。

### 证明

有 $Z(q)=\mathcal B[\Delta^{-1}](q)$。可用独立标准复高斯 $z_i$ 在 $d$ 极小时展开
$$
   \Delta^{-1}=\mathbb E \exp\!\left(
                 \sum_{ij} C_{ij}\sqrt{d_i d_j}\,\bar z_i z_j\right).
$$
取平衡项，度数 $n_i$ 的径向矩为 $n_i!$，除去全部这些阶乘即换成单位圆角度。对指定普通步列 $\omega$，$h_i$ 为访问 $i$ 的次数，含两端在内。把 $\Delta^{-1}$ 再乘 $C(\omega)d^h$ 后作 $\mathcal B$ 再除以 $Z(q)$，恰得步列权。因为 $d_i$ 对应关于 $q_i$ 从零起的原函数，在 $h_i$ 次原函数中各次扣去一份实际时间，剩余平方半径上的真空配分就是实际时间密度中的分子。

在形式步列和里，把每次访问 $i$ 记作 $d_i$，各边记 $C_{ij}$。擦环前缀为 $\gamma$ 时，在 $x_j$ 到沿指定边离开之前有一段 $x_j\to x_j$ 的任意闭步，可用零步，避开 $S_j=\{x_0,\ldots,x_{j-1}\}$。其权和为
$$
               K^{S_j}(x_j,x_j)=d_{x_j}\Delta_{S_{j+1}}/\Delta_{S_j}.
$$
之后不许再到 $x_j$。故把这 $l$ 项、所走的边及余下的 $K^S(u,v)$ 相乘，得 $C(\gamma)d_S\Delta_S K^S(u,v)/\Delta$。再乘真空的 $\Delta^{-1}$ 即证 (2)。$v=u$ 时同一个主子式公式把最后的点也计入。逐项转回普通桥时全是非负项。

## 全部旧点用同一个随机改图

定义 $\mathcal E_i$ 为只在 $i$ 读[根闭迹](../interior/damping.md)到速率时间无穷的随机改图算子，作用在以 $q$ 为参数的函数上。半径逐点不增，几乎处处有极限，且极限的第 $i$ 个平方半径是零。后一结论也可由该页 (1) 对 $i\to i$ 的普通桥取极限得到，因起点停留时间几乎必正。给定含 $i$ 的一次普通步列时，该步列的质量在此平均下变为零；不含 $i$ 的保留原质量。于是对任意有限步列的单项式及绝对收敛的非负和，有
$$
      \mathcal E_i
       \left(\frac{\mathcal B[\Delta^{-1} A]}{Z}\right)
          =\frac{\mathcal B[\Delta^{-1} A|_{d_i=0}]}{Z}.              \tag{3}
$$
事实上任意单项式均可用若干条零步普通链指定配对得到，多次同点允许。以 $T_i$ 表示先施加 $\mathcal E_i$、再在**原**状态乘 $q_i$ 的算子，即 $(T_i f)(q)=q_i(\mathcal E_i f)(q)$。则
$$
 T_i\!\left(\frac{\mathcal B[\Delta^{-1} A]}{Z}\right)=
   \frac{\mathcal B\!\left[d_i\Delta_{\{i\}}
                    A|_{d_i=0}/\Delta^2\right]}{Z}.                 \tag{4}
$$
这是因为乘 $q_i$ 在方括号中作用为 $d_i(1+d_i\partial_{d_i})$，且 $\Delta$ 关于 $d_i$ 是一次式。递推给出
$$
  \left(\prod_{i\in S}T_i\right)
         \left(\frac{\mathcal B[\Delta^{-1} A]}{Z}\right)=
   \frac{\mathcal B[d_S\Delta_S A|_{d_S^{\rm var}=0}/\Delta^2]}{Z},
                  \qquad d_S^{\rm var}=0\ \text{指逐个令 }d_i=0
                                      \ (i\in S).                  \tag{5}
$$
每步用 (4) 时已产生的 $d_B\Delta_B/\Delta$ 非负系数性质来自对 $B$ 排序后乘各 $K^{S_j}(x_j,x_j)$。因此这些应用可直接对单项式求和。

取 $A=1$，(5) 得到 $M_q(S)$。故可按任意次序，在每个旧点 $i$ 乘当前平方半径，再在该点读无限速率时间的根闭迹。将最终的随机图按总权 $M_q(S)$ 归一。取 $A=K^\varnothing(u,v)$ 即知
$$
                  K_{q,S}(u,v)=\mathbb E_S F^{p'}_{uv},             \tag{6}
$$
$p'$ 为所得半径。此外 (5) 允许取任意一条完整普通步列，故 (6) 也可读成整条剩余路的混合，和 (2) 的证明中最后一段避开 $S$ 的普通路有同一律。若要看改图律本身与次序无关，用 $A=d^n\Delta$ 即得 $Z^{-1}\mathcal B[d^n]=q^n/(n! Z)$ 的全部积分，紧空间上足以确定测度。这里 $\Delta$ 为有限多项式，按正负分开即可。

(3) 中没有乘 $q_i$ 的算子也彼此交换。它描述从给定起点开始的普通路硬避开这些旧点。(5) 描述沿一条擦环路实际走到这些旧点后删去它们，**每步多计一个当时的平方半径**。两者在多点时通常不同。
