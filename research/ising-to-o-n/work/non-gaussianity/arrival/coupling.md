# 插入角电荷时的逐点单调性和可逆输运

**研究推导，待复核。** 在[逐点角电荷的抽样](fourier.md)中，再加一枚正电荷，所有格点上的磁端条件均数都不减。将这枚电荷的位置与增加量配成一张正表，移走旧电荷的转移就可以精确反读。在高斯反设下，**固定任意磁端数**，正表的均值都是未增边的普通二点，只有一个固定倍率。其第一边缘在磁端数趋于无穷时集中，[两张表的极限](transport.md)进一步给出联合表的集中。

## 固定一张表

沿用[有限图的系数](fourier.md#有限图的系数)，记
$$
             C_n=[w^n]\exp\left(L+\sum_{i,j}
                                   P_{ij}r_ir_j w_i w_j^{-1}\right),
         \qquad L=\sum_i b_i w_i,\quad b_i=\sqrt{\tau/2}\,\ell_i r_i .
$$
当 $m=\sum_i n_i\ge0$ 时，$C_n=c_m(n)/\sqrt{m!}$，是 $b$ 的 $m$ 次齐次多项式，$m<0$ 时恒为零。在 $C_n>0$ 的表上设
$$
    u_j(n)=\frac{b_j C_{n-e_j}}{C_n},\qquad
    v_i(n)=\frac{b_i C_{n+e_i}}{C_n},\qquad
    A_{ij}(n)=b_i b_j\frac{C_n C_{n+e_i-e_j}-C_{n+e_i} C_{n-e_j}}{C_n^2}.
$$
$u_j$ 即磁端数 $k_j$ 的条件均值，$\sum_j u_j=m$。下文只在 $b_i>0$ 的点插入。表中若有 $b_i=0$ 则其行列均置零。

有
$$
 \boxed{\qquad
    A_{ij}= b_j\partial_{b_j}v_i-\mathbf1_{i=j}v_i
       =v_i(n)[u_j(n+e_i)-u_j(n)]\ge0,\qquad
                         \sum_j A_{ij}=v_i .
        \qquad}                                                      \tag{1}
$$
这给出逐点单调性，因 $C_{n+e_i}>0$，固定编号位置可以加回。

证明只需 $\partial_{b_j} C_n=C_{n-e_j}$、齐次性及 $C_{n+e_i}$ 的 Rayleigh 不等式。具体地，每个 $C_l$ 关于 $b$ 是实稳定多项式或恒为零。将指数里的每项各取 $(1+\text{该项}/M)^M$ 逼近。所有 $w_i,b_i$ 都在开右半平面时，$w_i/w_j$ 和 $b_i w_i$ 都不是负实数。用 $w$ 的单项式乘回分母后仍在该域无零。对每个 $w$ 取系数由求导并置零实现，按一元 Gauss–Lucas 及 Hurwitz 保持无零或成为零式。固定图取 $M$ 到无穷，系数在 $b$ 的紧集上收敛，因可在各 $|w_i|=1$ 的积圈上计算。所得齐次式可由共同旋转转到上半平面稳定。于是用[多仿截断和 Rayleigh](../slow/array.md#实稳定多项式的一项微分界)，允许重复方向，得
$$
           C_n C_{n+e_i-e_j}\ \ge\ C_{n+e_i} C_{n-e_j} .
$$
这在 $C_n=0$ 的表上也成立，因未除以 $C_n$。

## 两种转移

在固定 $y,m$ 时，按 $C_n^2$ 抽 $n$。从 $n$ 以速率 $A_{ij}(n)$ 转到 $n'=n+e_i-e_j$ 是可逆转移。确实
$$
                        C_n^2 A_{ij}(n)=C_{n'}^2 A_{ji}(n')         \tag{2}
$$
由定义直接成立，$C_{n'}=0$ 处转移质量为零。矩阵的对角读数也保留，虽不改变 $n$。一切转移率的均值有限，见下节。也可以只把 (2) 当作两个方向的有限测度相等使用。

另一种转移每步删一枚。假定各条边两个方向都有正权，图连通，所有 $r_i>0$ 且至少一枚 $\ell_i>0$。这时 $\sum n_i\ge0$ 的每份 $C_n$ 都为正，将 $m$ 个编号放在一个允许点，再沿有向路移动整数电荷至指定表即可。若 $m\ge1$，
$$
           A_{ij}(n)=u_j(n)[v_i(n-e_j)-v_i(n)] .
$$
以 $u_j(n)/m$ 选 $j$，转到 $n-e_j$。于是删去一枚后的 $u$ 条件均值为 $(m-1)u/m$，由磁端编号的交换性即可。也可以固定 $j$ 直接按 $C$ 的导数计算。再对上式求和，用 (1) 得
$$
          \sum_j\frac{u_j(n)}m\,m v_i(n-e_j)=(m+1)v_i(n).
                                                                    \tag{3}
$$
故逐次删到零枚，$(m+1)v_i$ 是非负鞅，$m$ 表示当前的编号数。此处每一步都保持 $y$ 不动。

## 固定磁端数的矩

任意定向，记 $\mathbb E_m$ 为[原抽样 (1)](fourier.md#有限图的系数)给定磁端数 $m$ 的期望，包含对 $y$ 的平均，与按下降阶乘加权的 $\mathbb P_j$ 不同。设 $h,k$ 为实格点表，写
$$
          L_h=\sum_i h_i b_i w_i,\quad
          U_h=\sum_i h_i u_i,\quad V_h=\sum_i h_i v_i,\quad
          A(h,k)=\sum_{i,j}h_i k_j A_{ij}.
$$
记 $\langle\ \rangle_m$ 为在原图 $J$ 乘
$$
              \exp\left(\frac\tau2\left|\sum_i\ell_i y_i\right|^2\right)
                                    |L|^{2m}
$$
后归一的自旋均值。按[逐表平方的求和](fourier.md#有限图的系数)有
$$
 \begin{aligned}
       \mathbb E_m V_h
           &=\frac{\langle L_h\bar L\rangle_m}{m+1},
              &\quad
       \mathbb E_m V_h^2
           &\le\frac{\langle |L_h|^2 |L|^2\rangle_m}{(m+1)^2},\\
       \mathbb E_m(V_h U_k)
           &=\frac m{m+1}
                      \left\langle L_h L_k \frac{\bar L}{L}\right\rangle_m ,
              &\quad
       \mathbb E_m A(h,k)
           &=\langle\bar L_h L_k\rangle_m-\mathbb E_m(V_h U_k).
 \end{aligned}                                                      \tag{4}
$$
$m=0$ 的含 $m$ 因子项直接取零，$L=0$ 的比值置零。

确实将 $C_n$ 分别乘 $V_h,U_k$，恰给下列两式的第 $n$ 个 Fourier 系数，省略共同的有向边指数，
$$
              \bar L_h L^{m+1}/(m+1)!,\qquad
                         L_k L^{m-1}/(m-1)! .
$$
将 $C_n$ 乘 $A(h,k)+V_h U_k$ 则给 $\bar L_h L_k L^m/m!$ 的相应系数。每份公式乘上另一份系数后取和，最后对 $y$ 积分并除以共同质量，便得 (4)。全部自旋均值在整体共轭下不变。$C_n=0$ 时每一枚非零 $b_j$ 对应的 $C_{n-e_j}$ 必为零。因此前面的乘积求和只有 $V_h^2$ 一项可能漏掉一些平方，给出所写方向的不等式。上节双向可达时就有等号。

## 高斯反设的后果

沿用[磁极点](polemode.md#固定增边参数)在三维最近邻、固定有限 $N\ge3$、周期磁化率端点的 W 及可积二荷纪录。取非负光滑紧支磁窗 $f$，$G(f,f)=1$。$\ell$ 仍用原页的精确单轴标准差归一。令 $h,k$ 来自任意两份实光滑函数在 $i/R$ 的取值。用 $G(a,b)$ 表极限磁核的双线性式，记
$$
           a_h=G(fh,f),\qquad G_{hk}=G(fh,fk).
$$
先送热力学体积和格距，每个固定 $0<\tau<1$、$m\ge0$ 均有
$$
 \boxed{\begin{aligned}
           \mathbb E_m A(h,k)&\longrightarrow \tau G_{hk},\\
           \mathbb E_m V_h&\longrightarrow\tau a_h,\qquad
           \limsup\operatorname{Var}_m V_h
                              \le\frac{\tau^2}{m+1}G_{hh}.
 \end{aligned}}                                                      \tag{5}
$$
方差在双向可达时有等号。只须在 (4) 取高斯矩。在未加 $|L|^{2m}$ 的图中，极限的 $L$ 为复高斯，$\mathbb E|L|^2=\tau$。各 $L_h$ 可写成 $a_hL+R_h$，其中 $R_h$ 与 $L$ 独立，$\mathbb E R_h R_k=0$，$\mathbb E \bar R_h R_k=\tau(G_{hk}-a_h a_k)$。平面以外的坐标在高斯极限独立，所加的指数不改变这些矩，且可用[实磁窗指数支配](polemode.md#固定增边参数)取限。乘 $|L|^{2m}$ 后，$|L|^2/\tau$ 的分布为形状 $m+1$、率一的 Gamma。于是 (4) 的第二行两项分别用
$$
      \mathbb E_m(V_h U_k)\to m\tau a_h a_k,\qquad
      \langle\bar L_h L_k\rangle_m\to\tau(G_{hk}+m a_h a_k).
$$
其差给出 (5) 首行。第一行两式分别给出 $V_h$ 的均值及方差结论。

若不固定 $m$，在 $\mathbb P$ 下，格距极限后 $m$ 有概率 $(1-\tau)\tau^m$，因未加权的 $|L|^2/\tau$ 为率一指数变量。于是仍有 $\mathbb E A(h,k)\to\tau G_{hk}$，且随后送 $\tau\uparrow1$ 有
$$
                           V_h\longrightarrow a_h
                                    \quad\text{于二阶均方}.
$$
这里可先截断 $m$。非负 $A$ 的总和为 $V_1$，只需控制 $V_h^2$。对固定 $\tau<\tau'<1$，(4) 第一行的平方上界乘回 $m$ 的质量，对 $m$ 的尾和可由 $(\tau/\tau')^m$ 的尾部上确界，乘上 $\tau'$ 增边的磁四阶未归一矩来控制。所用一致界仍来自实磁窗指数支配。去掉截断后，再用 (5) 中 $1/(m+1)$ 对该几何分布的均值趋到零即可。
