# 用许多互离小窗识别卷积的连续余项

研究推导，待复核。下述比较只以一条稀疏窗累积量界为额外输入。[稀疏多标记](mark.md)给出在 GG 深 Higgs 构造中获得它的纸面路线，须与只陈述两标记的 Lean 结论分开引用。

## 输入和结论

在[卷积模型](convolution.md)和[原 Maxwell 模型](maxwell.md)中用完全相同的标量权、体积、反项及单位，固定 $e>0$、$\delta_0>0$，$a=\delta_0 5^{-N}$，$c=e^2a/(4\pi^2)$。取边长 $L=5^N M$ 的环面，先固定 $N$ 让 $M$ 沿给定的大环面序列趋无穷。边长 $5^N$ 格步的块称为单位块，物理边长为 $\delta_0$。在卷积模型令 $Y=X-I$，在原模型将 $*F/(2\pi)$ 写作 $X^{\rm G}$。

**输入 T。** 固定正整数 $v$。对所有大 $N$ 及充分大环面，用每个至多占 $v$ 个单位块的小立方盒上的有界曲率观测 $U_i$。只取两两相距至少 $D_0(v)$ 个单位块的盒，距离 $d_{ij}$ 用周期最大范数。要求在同一原 Maxwell 概率下，对于**任意多个**这些盒，$k\ge2$ 时
$$
  |\operatorname{cum}(U_1,\ldots,U_k)|
    \le C_N^k\prod_i\|U_i\|_\infty
                \sum_{T\ {\rm tree}}\prod_{ij\in T} e^{-m d_{ij}} .
                                                                    \tag{T}
$$
$m>0$ 与 $C_N$ 均不依赖盒数和环面大小，$m$ 与 $N$ 无关，$\log C_N\le C(v)5^{6N}$，$C_N\ge1$。只需取曲率的两个指数的线性组合。若只想比较极限，以下 $5^{6N}$ 也可换成 $a^{-1}$ 的任一固定幂。仅有两点指数去关联或主定理中的时间隙时，本页不将它当作 (T)。

**结论。** 在 (T) 下，对每个紧支光滑向量窗 $H$，用 $A_a(H)$ 表示沿边积分或中点读数，有
$$
 \lim_{N\to\infty}\limsup_{M\to\infty}
 \left|E_W e^{i\langle A_a(H),Y\rangle}
             -E_{\rm G} e^{i\langle A_a(H),X^{\rm G}\rangle}\right|=0 .
                                                                    \tag{1}
$$
有限多个窗口的任意联合矩也如此。$\hat Y=X-\operatorname{round}(X)$ 代 $Y$ 的结论相同。于是取原模型的任一已有同列聚点时，[矩分解 (8)](separation.md#实际磁通的连续读数)的余项正是这份聚点的单位磁通。此时总磁通响应分解成余弦 XY 的 Fourier 流和原 Maxwell 响应的和，两份的互混累积量消失。这里没有等同这两份响应。

## 低相对熵的两个边缘

沿用[周期高斯的分组](convolution.md#一个周期高斯给出任意角的小场混合)，令 $\pi_0$ 为权
$$
             w(k) e^{-c\|2\pi Pk\|^2/2}
$$
在整数一上链模整数梯度的商上的概率，$\pi$ 为加入 XY 相互作用后的边缘。前者对应原 Maxwell。给定 $[k]$，角分布在加入 XY 前是逐点方差 $1/(12c)$ 的独立圆周高斯的平移混合。每个因子相对 Haar 的密度在 $[1-Cu,1+Cu]$，$u=e^{-1/(24c)}$。因此加 XY 权所得的条件配分，除以通常的 XY 配分，仍在 $(1\pm Cu)^{L^3}$ 之间。归一后得
$$
       D(\pi\Vert\pi_0)\le\sup\log(d\pi/d\pi_0)\le C u L^3 .        \tag{2}
$$
此处需要熵密度小，并不要求整个环面上的总变差小。

对 $\partial B=0$ 取
$$
       Q_B(k)=\exp(-c\|B\|^2/2+2\pi c\langle B,Pk\rangle)>0 .
$$
[余项 (2)](separation.md#横向源)及[原模型 (4)](maxwell.md#定理二分出-coulomb-自能)给
$$
  E_\pi Q_B=E_W e^{i\langle B,Y\rangle},\qquad
  E_{\pi_0} Q_B=E_{\rm G} e^{i\langle B,X^{\rm G}\rangle}.
                                                                    \tag{3}
$$
两者都在 $[0,1]$，两份 $Q_B$ 的二阶矩都至多 $e^{c\|B\|^2}$，因 $Q_B^2=e^{c\|B\|^2}Q_{2B}$。

## 稀疏平移同时检验两个符号

设 $B$ 支在一个上述小盒，$c\|B\|^2\le K$。在三个坐标上每隔
$$
           D_N=\lceil C'(v)5^{6N}\rceil
$$
个单位块放一份相同平移 $B_i$，周期末端留足间距。取 $C'(v)$ 充分大，得到 $n\ge c'(M/D_N)^3$ 个互离盒，且
$$
      W_N:=\sup_i\sum_{j\ne i} e^{-m d_{ij}}
             \le C e^{-mD_N/2}\le (100 C_N)^{-2}.                  \tag{4}
$$
这里用的是每层平移数至多二次增长。两份边缘都是平移不变的，反项可以依赖体积。

取 $\sigma=\pm1$ 和小实数 $t>0$，置 $q_i=Q_{B_i}$、$P_i=1+\sigma t q_i+t^2 q_i^2$。由于 $P_i\ge3/4$，在 $y\ge0$ 有 $\log(1+\sigma y+y^2)\ge\sigma y-C y^2$，故
$$
       E_\pi\sum_i\log P_i\ge n(\sigma t E_\pi Q_B-C_K t^2).
                                                                    \tag{5}
$$
另一方面，$B_i$ 两两正交，故跨盒的 $Q$ 乘积等于相应和源的 $Q$。由 (3) 得
$$
    E_{\pi_0}\prod_i P_i=E_{\rm G}\prod_i(1+U_i),\qquad
    U_i=\sigma t e^{i\langle B_i,X^{\rm G}\rangle}
        +t^2 e^{c\|B\|^2}e^{2i\langle B_i,X^{\rm G}\rangle}.
                                                                    \tag{6}
$$
即使 $\sigma=-1$ 右边也为正实数。$a_i=E_{\rm G} U_i$ 实且 $a_i=\sigma t E_{\pi_0}Q_B+O_K(t^2)$。取 $t$ 足够小使 $\|U_i\|_\infty\le2t$、$1+a_i\ge1/2$。用矩与累积量的分拆恒等式，提取单点因子 $\prod_i(1+a_i)$。剩下的和按若干互不相交、各含至少两个指标的块展开，每块权为联合累积量除该块内的单点因子。取绝对值并舍去不交限制，得
$$
 \log E_{\pi_0}\prod_i P_i
   \le\sum_i a_i+\sum_{k=2}^n(4t C_N)^k\,
                    n\frac{k^{k-2}}{k!} W_N^{k-1}
   \le n(\sigma t E_{\pi_0}Q_B+C_K t^2).                            \tag{7}
$$
第一步用了 (T)。$k$ 点树上先定根有 $n$ 选，随后从叶向根逐个求和，均只付 $W_N$，标号树 $k^{k-2}$ 个，最后除去 $k!$。末步由 (4) 和 $k^{k-2}/k!\le e^k$ 得到。隔得足够远是为了从 $k=2$ 开始就吸收很大的 $C_N^k$。

用相对熵变分式 $E_\pi f\le D(\pi\Vert\pi_0)+\log E_{\pi_0}e^f$，把 $f=\sum_i\log P_i$ 代入，由 (2)、(5)、(7) 及两个符号得
$$
   |E_\pi Q_B-E_{\pi_0}Q_B|
       \le C_K t+C u(5^N D_N)^3/t .
$$
先送 $M\to\infty$，再送 $N\to\infty$ 和 $t\downarrow0$。也可取 $t=(u(5^N D_N)^3)^{1/2}$，在这些横向窗口上有指数小误差。

## 回到一般源

若 $H=\operatorname{curl} U$，取原格边中点处的 $U$ 值作表 $u$，$B=Ru$ 精确满足 $\partial B=0$，又逐边等于 $a H$ 的中点值加 $O_U(a^3)$。其支撑只占固定数目的单位块。用两份[高斯矩界](convolution.md#精确分解)及[原格界 (5)](maxwell.md#定理二分出-coulomb-自能)，舍去差的费用趋零。若 $H$ 为紧支光滑函数的梯度，原 Maxwell 读数在精确差分上完全消失；卷积余项在同样源上的方差趋零，见[余项 (7)](separation.md#实际磁通的连续读数)。两类之和也满足 (1)，因加入梯度时的特征函数差由梯度读数的二阶矩根控制。

这两类之和在 $L^2(\mathbb R^3;\mathbb R^3)$ 稠密，因同时正交的向量场有分布散度和旋度均零，各分量是平方可积的调和函数。由二阶矩界，两个特征函数差相对于测试差的上极限至多为 $e/\pi$ 倍 $L^2$ 距离。故固定光滑窗皆有 (1)。任意有限组窗都具有一致指数矩，按线性组合、紧性和矩的一致可积性得所有固定阶矩的结论。舍入误差按[单面指数尾](convolution.md#精确分解)和固定格距的格点求和控制。

这个论证要在**同一个**反项下把原模型的任意稀疏多窗串联。不能把任意族的时间隙与另一个构造选出的四点见证拼接。即使识别成功，若想从卷积模型回到未改动的 Maxwell 模型，仍需控制去掉 Bessel 因子的效果。
