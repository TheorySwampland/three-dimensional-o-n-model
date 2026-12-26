# 任意三个时间割面的净荷累积量

取有限自由横截面的铁磁 XY 柱，正纵场 $h>0$ 与实时间化学势 $v$，先令轴向长度趋于无穷。[时间键中点](../../large-charge/growth.md#两个传递位置)的归一化算子记为 $P$，$m>0$ 为完整次能隙，$q_i$ 为整数流在第 $i$ 个时间割面的净荷。写
$$
   J=\mathbb E q_0=\partial_v W,\quad C_n=\operatorname{Cov}(q_0,q_n)
       =\int e^{-nE}\,d\nu(E)\quad(n\ge0),\quad
   V=C_0,\quad J'=C_0+2\sum_{n\ge1} C_n .
$$
$W$ 是每步对数增压，$\nu$ 已计入全截面点数，其支撑在 $[m,\infty)$。撇表示对全柱共同的 $v$ 微分。下文的有限截面结论不取临界输入。

## 三切口与全柱导数

对 $i\le j\le k$，
$$
  \boxed{\qquad
  |\kappa(q_i,q_j,q_k)|
      \le 3\sqrt{C_{k-i}\min(C_{j-i},C_{k-j})}.
   \qquad}                                                          \tag{1}
$$
因而有绝对常数 $C$ 使
$$
 \boxed{\begin{aligned}
    |C_n'|&\le C e^{-mn/2} J',\
    |J''|&\le C\sum_{n\ge0}(n+1)C_n\le \frac{C J'}{1-e^{-m}} .
 \end{aligned}}                                                       \tag{2}
$$
还可以将第一式的右端改成 $C\sum_{k\ge \lfloor n/2\rfloor} C_k$。特别将 $C_n$ 看成平均荷 $J$ 的函数时，斜率至多为 $C e^{-mn/2}$，所有时间差可共用同一个常数。

## 稳定多项式的三个方向

先取齐次、实稳定、系数非负的非零多项式 $P_*$。将待测的正实点各坐标吸入多项式的变量，故可在 $\mathbf1$ 读导数。写
$$
       H=-D^2\log P_*,\qquad B=D^3\log P_*.
$$
对任意 $a\ge0$，$B(a,\cdot,\cdot)$ 是半正定形式。并且对 $0\le u\le\mathbf1$，
$$
        0\le B(a,u,u)\le 2 H(a,u).                                   \tag{3}
$$

为证明，任取实向量 $u$，考察
$$
       f(z)=(D_a\log P_*)(z\mathbf1+u).
$$
这是实有理函数，所有极点实且虚部在上半平面不正。事实上固定 $z$ 在上半平面时，关于 $w$ 的多项式 $P_*(z\mathbf1+u+w a)$ 在 $\operatorname{Im}w\ge0$ 无零点，在零点的对数导数虚部非正。$f(z)=O(1/z)$，故
$$
                 f(z)=\sum_l\frac{c_l}{z+\lambda_l},\quad c_l\ge0 .
$$
实极点不能有二阶或更高阶，否则虚部会在上半圆内变号。依齐次性，
$$
   (D_a\log P_*)(\mathbf1+t u)=\sum_l\frac{c_l}{1+t\lambda_l}.
$$
于是 $B(a,u,u)=2\sum c_l\lambda_l^2\ge0$。若 $u\in[0,1]^N$，原多项式在所有分量同为正或同为负处都非零，故 $0\le\lambda_l\le1$，而 $H(a,u)=\sum c_l\lambda_l$。得 (3)。从半正定性取 Cauchy，有
$$
        |B(a,u,w)|\le 2\sqrt{H(a,u)H(a,w)}
                        \qquad(0\le u,w\le\mathbf1).                \tag{4}
$$

## 源组的次序

在有限自由时间柱，按[实根割面多项式](../../large-charge/crossing.md#割面净荷的实根怎样随另一层偏移移动)，每个割面读其左侧源变量组的次数和减去固定整数。化学势先吸收进正系数。令 $A\subset B_0\subset C_*$ 是三个割面对应的组，指示函数为 $a,b,c$，$d=\mathbf1-c$。总次数确定，第三个净荷也等于末组 $d$ 的负次数和加常数。组嵌套给出
$$
     H(a,d)=\operatorname{Cov}(q_i,q_k),\qquad
     H(b,d)=\operatorname{Cov}(q_j,q_k).
$$
这两式直接对互不相交的两组作对数变量微分。再求一次中间割面的导数，因 $ab=a$、$bd=ad=0$，得
$$
            \kappa(q_i,q_j,q_k)=H(a,d)-B(d,a,b).
$$
由 (4) 右侧模至多
$$
       H(a,d)+2\sqrt{H(a,d)H(b,d)}.
$$
同理将第二个和第三个净荷都用右侧的负次数表示，$H(b,d)$ 可改成 $H(a,\mathbf1-b)$。这里的所有计算均允许两个或三个面重合。

去掉多项式截断，送两时间端趋远，固定三个割面的一切定阶联合矩收敛。理由同[相邻两割面](../../large-charge/grid.md#两个相邻割面)，有限个额外实偏移给时间卷积的 Fourier 权各乘指数，全部由阶乘尾控制。平稳后 $C_n$ 非负且递减，便得 (1)。

## 导数与尾和

有
$$
      C_n'=\sum_{k\in\mathbb Z}\kappa(q_0,q_n,q_k) .                   \tag{5}
$$
给出交换极限的理由。在轴向长度 $N$ 的周期柱上先作共同偏移微分，右边是 $N$ 个割面的和。固定横截面时首值单重且有谱隙，$W$ 和固定插入矩在小复邻域内由首投影给出，有限周期的值及一阶导数收敛。对固定 $n$，在 $[0,n]$ 外插入的中心化 $q_k$，在两边的空段用 $P^l=|b_v\rangle\langle b_v|+O(e^{-ml})$。两段同时取首项为零，其他项至多为 $C_{B,v,h,n}(e^{-m(k-n)}+e^{-m(N-k)})$，可在插入旁保留一步使 $Q P$ 有界并控制迹范数。有限周期与极限的中心化之差为指数小量。故可取极限得 (5)。对 $J'=C_0+2\sum C_n$ 再微分，固定截面同样可在小复邻域用非首谱的几何界逐项进行。

取 $0\le k\le n$。由 (1) 及 $C_n\le e^{-mn/2} C_{\lfloor n/2\rfloor}$，各项至多
$3e^{-mn/4} C_{\lfloor n/2\rfloor}$。要保留第一行的 $1/2$ 指数，可直接用
$$
  \sqrt{C_n C_{\max(k,n-k)}}
    \le e^{-mn/2}
         \sqrt{C_{\lfloor n/2\rfloor}
                      C_{\lfloor |k-n/2|\rfloor}} .
$$
这是分别在两个时间距离上移去 $n/2$，余数向下取整。按 $k$ 求和用 Cauchy 及 $(n+1)C_{\lfloor n/2\rfloor}\le C J'$。$k=n+l$ 或 $k=-l$、$l\ge1$ 时，(1) 给上界 $3\sqrt{C_{n+l}C_l}\le 3e^{-mn/2} C_l$。故得 (2) 首式。

对于不含指数的尾和版本，内部项直接以 $3 C_{\max(k,n-k)}$ 控制。两个外部尾项由 (1) 各至多 $3 C_{\max(n,l)}$，当 $l<n$ 时的和至多 $3n C_n$，可由从 $\lfloor n/2\rfloor$ 开始的尾和控制。再按 $n$ 求和即得 (2) 次式的第一步，最后一步在 $\nu$ 的每个谱分量求几何级数即可。
