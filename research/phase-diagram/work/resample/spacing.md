# 两块同维时标量谱差的定量下界

研究推导，待复核。沿用[双层正锥](transfer.md)和[奇偶谱分解](walsh.md)。取 $N=2,3,4$，$P=T/\lambda_0$，记
$$
  r=\lambda_2/\lambda_0,\qquad
  s=\max\operatorname{spec}(P|_{\mathcal S\cap\psi_0^\perp}).
$$
假定非真空标量空间非零。令 $d$ 为 $P$ 在非标量偶空间删去二阶球谐首副本之后的谱顶，空空间按零。已有 $0<s<r<1,\ 0\le d<r$。取 $\psi_2$ 为该二阶首副本中关于两块分别不变的正定向单位向量，记
$$
      D_i=q_i-k/N,\qquad
             a=\max_i\langle\psi_2,D_i\psi_0\rangle>0 .
$$
$D_i$ 也表示相应乘法算子。

## 结论

当 $k=l$，即 $N=2,4$，有
$$
          \boxed{\qquad
           r-s\ge \tfrac18 a^4\,[r-\max(d,r^2)].
                  \qquad}                                           \tag{1}
$$
对 $N=3$ 右侧还须乘下文的 $b^2\in(0,1]$。本页将定量标量差转至一个单层振幅和非标量的隔离度，未给这些量在宽度趋于无穷时的一般下界。

## 保留单点乘子的核绝对值

取 $P\psi_s=s\psi_s$ 的标量单位向量。沿用[换元](transfer.md#两份层自旋的变量) $R$ 和空间 $\mathcal K$，取 $u\wedge v=(u\otimes v-v\otimes u)/\sqrt2$。令
$$
       \xi=R(\psi_s\wedge\psi_0),\qquad
       \zeta=R(\psi_2\wedge\psi_0),\qquad
                         g=|\xi| .
$$
绝对值指各实自伴 Hilbert–Schmidt 核的谱绝对值。三个向量均为单位，$\zeta$ 是正锥中的首向量，$g$ 也在锥中。对 $\mathcal P=R(P\otimes P)R^*$，由正负部分间的非负内积，
$$
                      \langle g,\mathcal P g\rangle\ge s .
                                                                    \tag{2}
$$
更重要的是
$$
        \langle g,\widetilde D_i g\rangle
             =\langle\xi,\widetilde D_i \xi\rangle=0,\qquad
        \langle\zeta,\widetilde D_i\zeta\rangle
                         =-\langle\psi_2,D_i\psi_0\rangle^2,          \tag{3}
$$
其中 $\widetilde D_i$ 是两份 $D_i$ 的乘积。确实该乘积只读无序半径，在每个分块中都是一个数；取核的谱绝对值不改平方范数。外积上的两式来自
$\langle\psi_0,D_i\psi_0\rangle=0$ 和标量向量与二阶球谐正交。更一般地，任取标量层向量 $h$ 及实数 $c$，在 $R((h+c\psi_2)\wedge\psi_0)$ 上的二次型正好是 (3) 最右项的 $c^2$ 倍。

## 两块同维

将两份中的两块同时互换。无序半径随之替换，两块的其余变量也相互交换。按[各分块的记号](transfer.md#核的正锥)，次序号全部反向，一维块的代表号交换时还要乘相应的 $\delta$，二维块的 $\gamma$ 列交换时还要反号。故每个 Walsh 与角分块在上述交换中只涉及重新编号、单列的正交换元及一个总号。总号正是[式 (4)](transfer.md#核的正锥)的左侧，等于负一。于是整个交换算子等于保持核正半定的变量交换算子的负数。

物理的两块交换保持 $\xi$，因为两向量均为标量。对各核取谱绝对值会去掉总号。因此物理交换将 $g$ 送到 $-g$。特别 $g$ 与
$$
         \mathcal A=R\big((\mathcal S\cap\psi_0^\perp)\wedge\psi_0\big)
$$
正交。在一般 $N=2,3,4$ 统一记
$$
                    b=1-\|\operatorname{proj}_{\mathcal A}g\|^2 ,
$$
刚证得 $k=l$ 时 $b=1$。三分量时仍有 $b>0$，因为 $\langle g,\zeta\rangle>0$，由[正锥严格性 (7)](transfer.md#两个非零正向量之间的严格性)即得。

## 其余谱的估计

写
$$
         g=g_{\mathcal A}+c\zeta+u,\qquad
                    u\perp\mathcal A,\quad u\perp\zeta .
$$
有 $\langle u,\mathcal P u\rangle\le\max(d,r^2)\|u\|^2$。说明其中的奇偶。$R^*g$ 在每一份都对整个截面反号为偶。二维块各自的常角转动不变性直接给出。对一维块，$\xi$ 的 $L_b$ 均为偶，且系数在将该块全体 $\delta$ 反向时不变，因为原来的任一份单独翻轴都不改变 $\xi$。取谱绝对值后仍有此性质。因此在双份偶空间中作谱分解即可。若两边均非真空，特征值至多为 $r^2$。若只有一份为真空，反对称性给出外积。除去 $\mathcal A$ 后不再有标量项。每个二维块的独立常角转动和各一维块的翻轴不变性使二阶首副本在此处至多余下 $\zeta$ 这一维；相应无迹对称矩阵必在各块上为标量。$R$ 的像外只给零。由此得上述界。

于是 (2) 给
$$
         r-s\ge [r-\max(d,r^2)]\|u\|^2 .
$$
在达到 $a$ 的点用 (3)，因 $\|\widetilde D_i\|\le1$ 得
$$
       c^2 a^2
         =|\langle g-u,\widetilde D_i(g-u)\rangle-
                            \langle g,\widetilde D_i g\rangle|
         \le2\|u\| .
$$
而 $b=c^2+\|u\|^2$，故 $b a^2\le3\|u\|$。也可直接用 $g_\mathcal A+c\zeta$ 的范数 $\sqrt{1-\|u\|^2}$，保留交叉项得到
$$
        b a^2\le 2\|u\|\sqrt{1-\|u\|^2}+2\|u\|^2
                                \le 2\sqrt2\,\|u\|.
$$
这给出 (1) 及三分量的版本。
