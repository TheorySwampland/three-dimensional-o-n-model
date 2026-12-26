# 从物理律到全体半径记录的 Fisher 信息

**研究推导，待复核。** 在零场单位球面铁磁图上，把自旋分成若干个正交块，每块一维或二维，取块平方半径作记录。这里先用给定记录后可选择任意系数的角作用梯度。关键是普通角配分有格条件，对有界的任意系数，只须考察两个事先确定的平移。应用时，真实提升的单平面偏移律经过任意共同正交旋转后，投到全部半径记录的 Fisher 信息每点仍是 $O(t\log^C(2/t))$。

## 记录和角作用

顶点数 $n$，分量数 $N$、度数及边强有固定上界。块数为 $m$，第 $j$ 块维数 $k_j\in\{1,2\}$，写
$$
   s_i^j=\sqrt{x_i^j}\,\omega_i^j,\qquad
   z_i^a=\log(x_i^a/x_i^m),\quad 1\le a<m .
$$
于是 $\sum_j x_i^j=1$。在零半径之外这是开单纯形的全局坐标。一维时 $\omega_i^j$ 为符号。普通 Gibbs 律为 $\mu$，记录边缘为 $\bar\mu$。置
$$
  H_j=\sum_{i<l}J_{il}\sqrt{x_i^j x_l^j}\ \omega_i^j\cdot\omega_l^j,\qquad
  F_j=\log\int e^{H_j}\,d\omega^j,\qquad
  M=\sum_j F_j+\sum_{i,j}\frac{k_j}{2}\log x_i^j .
$$
$d\omega^j$ 是独立均匀先验。相对 $dz$，$\bar\mu$ 的对数密度等于 $M$ 加常数，包含从单纯形到 $z$ 的变量代换因子。固定 $a$ 后，只在向量 $(z_i^a)_i$ 上求梯度，记为 $\partial$。

对每个 $j$，$\partial_i F_j$ 和 $\partial_i^2 F_j$ 一致有界，且
$$
     \partial_{il} F_j\ge0\quad(i\ne l),\qquad
          \partial^2 F_j\succeq-C I,\qquad
              \|\partial^2 H_j\|_{\rm op}\le C.                  \tag{1}
$$
事实上 $\partial_i\log x_i^j=\mathbf1_{a=j}-x_i^a$ 对各个点同号，且前两阶导数有界。真作用的各阶局部导数只读相接边，给最后一个界。条件求均值加协方差给其余上界和半凸性。异点项的符号来自普通角图的边能量非负协方差，一维用 Ising Griffiths，二维用[圆周 Ginibre 格条件](../center/exchange.md#两个不同平面的倾斜)。

## 任意小熵律下的条件平均

设 $\nu$ 是任意真实自旋律，边缘为 $\bar\nu$，$D_{\rm KL}(\nu\Vert\mu)\le n d$，$0<d\le1$。则
$$
 \boxed{\quad
   n^{-1}\mathbb E_{\bar\nu}\sum_i
       \left|\mathbb E_\nu[\partial_i H_j\mid z]-\partial_i F_j\right|
                       \le C\sqrt d .
     \quad}                                                        \tag{2}
$$
因各个读数有界，改成绝对值的平方也成立。

取 $0<s\le1$，仅将第 $a$ 个向量整体加或减 $s$。把 $\bar\nu$ 作这两次平移，所得律相对 $\bar\mu$ 的两个熵都非负。于是
$$
       \mathbb E_{\bar\nu}[M(z+s)+M(z-s)-2M(z)]\le2nd .
$$
由 (1) 及先验项的二阶下界，左侧换成任一 $F_j$ 时上界为 $Cn(d+s^2)$。再取任意可读全部 $z$ 的实表 $|c_i|\le1$。逐表有
$$
 \begin{aligned}
    F_j(z+sc)-F_j(z)-s c\cdot\partial F_j(z)
       \le F_j(z+s)+F_j(z-s)-2F_j(z)+Cns^2 .
 \end{aligned}                                                       \tag{3}
$$
确实，加上 $C |z^a|^2/2$ 后，每个一阶导数对所有该向量的坐标不减。沿 $r c$ 从零积分至 $s c$，每处的增量斜率乘 $c_i$ 后至多为在 $z+r$ 与 $z-r$ 的偏导差，相加积分即可。

在固定 $z$ 的普通角律下，$\partial H_j$ 的均值为 $\partial F_j$。由 $H_j$ 的二阶界，$s c\cdot(\partial H_j-\partial F_j)$ 的条件对数矩母函数在参数一处至多为 (3) 左侧加 $Cns^2$。按 $\bar\nu$ 平均后仍为 $Cn(d+s^2)$。取 $c_i$ 为 (2) 内差的符号，用条件熵变分，最后取 $s=\sqrt d$ 即得 (2)。

对光滑严格正密度 $f=d\nu/d\mu$，设
$$
      I(\nu\mid\mu)=\mathbb E_\nu\sum_i|\nabla_{s_i}\log f|^2,
           \qquad
      I_z(\bar\nu\mid\bar\mu)=
               \mathbb E_{\bar\nu}|\nabla_z\log(d\bar\nu/d\bar\mu)|^2 .
$$
前者用球面梯度，后者用全部 $z$ 的欧氏梯度。则
$$
 \boxed{\quad
           I_z(\bar\nu\mid\bar\mu)
                   \le C I(\nu\mid\mu)+C n\sqrt d .
        \quad}                                                       \tag{4}
$$
确实记录对数似然比的偏导等于 $\mathbb E_\nu[\partial_i\log f\mid z]$ 加上 (2) 的各块差之和。固定角度时 $\partial_i$ 在点 $i$ 的真实球面上是长度至多一的切向量，故条件 Jensen 及 (2) 即得。

## 小偏移的真实提升

图取偶周期，固定一张真实平面。只在本节记 $w_i$ 为该平面实际平方半径，$a_t(w)$ 为固定半径后的角增压。取
$$
        d\nu_0=e^{a_t(w)-n g_n(t)}d\mu .
$$
这在选定的平面上给偏移后的半径律，角仍用普通角律。由[逐表角增压](../center/exchange.md#半径平方的单纯形)，$0\le a_t(w)\le Cnt^2$，$a_t$ 随每个半径不减，$0<t\le1/2$。有
$$
     \boxed{\qquad I(\nu_0\mid\mu)\le Cn t\log^C(2/t). \qquad}         \tag{5}
$$
因实际自旋律及球面度量保持共同正交旋转，对于 $\nu_0$ 的任意整体旋转 $\nu_\theta$，(5) 不变。由 (4) 得
$$
               I_z(\bar\nu_\theta\mid\bar\mu)
                              \le Cn t\log^C(2/t).                    \tag{6}
$$
不要求旋转后的指定平面与记录中的块相容。

先令 $v_i=\log(w_i/(1-w_i))$。固定每点该平面及补空间内的单位方向，$v$ 的普通对数密度同样是两块真实作用加对数先验，故在 $v$ 上的 Hessian 一致有界。这里补空间不必只有一维或二维，因这一步不积分角。将 $\nu_0$ 按 $v\mapsto v-t\mathbf1$ 推前。它相对于 $\mu$ 的熵非负，展开参考对数密度的平移项，在 $\nu_0$ 下按 $v$ 分部，得
$$
       \mathbb E_{\nu_0}\sum_i w_i(1-w_i)\partial_{w_i} a_t
           \le D_{\rm KL}(\nu_0\Vert\mu)/t+C n t\le Cnt.           \tag{7}
$$
固定图下两端先验在对数几率坐标中指数衰减，角配分及其半径平方导数有界，故分部无端项。

为把 (7) 用于平方，固定其它各点半径，简写 $w_i=w$。零偏移条件密度 $\rho(w)$ 与 $(1-w)^{(N-4)/2}$ 一致双向可比，偏移后为 $\rho(w)R(w)$，其中
$$
                    R(w)=\frac{\sum_{k\ge0}b_k w^k}{D(w)},\qquad
        b_k\ge0,\qquad R'\ge0 .
$$
$D(w)$ 是普通角配分除以删点角配分。它有固定正下界及固定上界，且 $D'$ 在 $[0,1]$ 有界，由删点后的圆周单点积分可见。$b_k$ 来自偏移到访数，归一因子已并入分子。由 $\int \rho R=1$ 和 $R$ 不减，$R(3/4)\le C$，故 $b_k\le C(4/3)^k$。有
$$
    \int_0^1(1-w)R'(w)\rho(w)\,dw
       \le C\log^C(2/t)
           \left[t^2+\int_0^1 w(1-w)R'(w)\rho(w)\,dw\right].        \tag{8}
$$
只须考虑 $[0,1/2]$。$D(w)^2 R'(w)$ 非负，用分子和 $D$ 的幂级数各截到 $K=C_1\log(2/t)$，有次数至多 $2K$ 的多项式一致逼近，误差至多 $t^2$。此处对分子用所给几何系数界及 $\sum k(2/3)^k<\infty$，对 $D$ 用单点积分的阶乘尾。若多项式上确界范数超过 $4t^2$，由 Markov 多项式导数界，在某个长度至少 $c/K^2$ 的区间上 $R'$ 至少为该范数的固定倍。因 $\rho$ 在此半段有正下界，右侧带 $w$ 的积分至少为该范数乘 $c/K^4$。否则误差本身已足够。另半段直接用 $w\ge1/2$。

令 $k$ 现在表示偏移角图在 $i$ 的随机到访数，$\bar k$ 表示给定全表 $w$ 的均值。$0\le w\partial_w a_t\le\bar k$，所以
$$
       w(1-w)(\partial_w a_t)^2
            \le K(1-w)\partial_w a_t
                +\frac{1-w}{w}
                          \mathbb E[k^2\mathbf1_{\{k>K\}}\mid w].
                                                                    \tag{9}
$$
确实 $(w\partial_w a_t-K)_+\le\mathbb E[(k-K)_+\mid w]$，将 $w\partial_w a_t$ 乘此式时用 $\bar k$ 及单变量同序性。第一项由 (7)、(8) 控制。

第二项不需要对高到访数的原始平方矩作熵估计。在联合偏移表与箭头律，按平面外的条件角配分展开其余 $N-2$ 轴的实配对，记该点余下轴的配对数为 $l$。给定计数后 $w$ 在本点服从
$\operatorname{Beta}(1+k,(N-2)/2+l)$。所以 $k\ge1$ 时有
$$
        \mathbb E[k^2(1-w)/w\mid\text{计数}]
                                      =k((N-2)/2+l).
$$
给定全部半径时余下图与偏移箭头条件独立，且普通图的到访均值有固定上界。这由对相接边每份副本加固定正指数得到，上界用有界实作用。因而 (9) 第二项的均值至多为 $C\mathbb E[k\mathbf1_{\{k>K\}}]$。按[到访尾的熵试验](../centerstep/transfer.md#例外位置与费用)和 $a_{2t}\le Cnt^2$，取 $C_1$ 充分大，全部点加总至多 $Cnt^2$。最后球面上 $|\nabla w_i|^2=4w_i(1-w_i)$，即证 (5)。
