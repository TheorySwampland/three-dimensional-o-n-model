# 在一条驻定弧的终点另接形式控制

**研究推导，待复核。** 采用[逐弧首项](order.md)的全部输入。记 $Z_0=Z(P)$，$x(Z_0)=x_*$，$r=\dim E$。为把倍率放入矩阵，以下记
$$
                 B(Z)=-(\log b)\, M(Z) .
$$
本页中的 $B(Z)$ 与消元的整数倍率无关。对 $a\in t\mathbb k[[t]]^r$，$\mathbb k=\mathbb R$ 或 $\mathbb C$，记
$$
         \Theta(a)=Z_a,\qquad
         G(a)(t)=\int_0^t B(Z_a)\dot a\,dt,\qquad
                         \dot Z_a=W(Z_a)\dot a .
$$
即 $G(a)$ 与 $F(a)$ 恒有相同的首项，零也彼此等价。$\Theta,G$ 由全纯场及逐项积分定义。$F$ 暂只是一份形式方程。

## 终点检验

设 $a$ 为任一形式驻定弧。取新控制
$$
        A(t,s)=a(t)+\sum_{j\ge1}s^j u_j(t),\qquad
                                    u_j(t)\in\mathbb k[[t]]^r .
$$
允许 $u_j(0)\ne0$。从原磁表弧的每一个形式点出发，在第二变量解
$$
     Y(t,0)=Z_a(t),\qquad
     \partial_sY=W(Y)\partial_s A .
$$
这里 $Z_a$ 的每个正次系数均可在任意充分小的正参数表空间读，按 $(s,t)$ 总阶逐次求解即可。则
$$
   \boxed{\qquad B(Y)\,\partial_s A=0
                            \quad\Longrightarrow\quad F(A)=0 .
          \qquad}                                                  \tag{1}
$$
无需先知 $\partial_tY=W(Y)\partial_t A$。也不要求 $s$ 参数的解在某个实邻域有正性。

## 高幂代入的极限

令 $D_N=t\partial_t+Ns\partial_s$，$N$ 为正整数。解
$$
 \begin{gathered}
     D_N Y_N=W(Y_N)D_N A,\qquad D_N H_N=B(Y_N)D_N A,\\
      Y_N(0,0)=Z_0,\qquad H_N(0,0)=0 .
 \end{gathered}                                                      \tag{2}
$$
右端每一项的控制导数至少有一次总次数，故求正次系数只用已经获得的系数，在 $s^j t^i$ 上除以 $i+Nj$。当 $s=0$ 时，$Y_N=Z_a$，$H_N=G(a)=0$。对 $j>0$ 看每个系数，右边在选中一枚 $s^l t^k$ 控制时只多出
$$
                          (k+Nl)/(i+Nj)\le1 .
$$
因此每个系数是 $N$ 的有界有理函数，指有限个实有理函数乘以固定表向量或标量的和。在任一预定的弱表空间中也如此。令 $N\to\infty$ 时该比值趋于 $l/j$，逐次归纳即得
$$
        Y_N\longrightarrow Y,\qquad
        H_N\longrightarrow\int_0^s B(Y(t,v))\partial_v A(t,v)\,dv
                                                                    \tag{3}
$$
逐系数成立。没有放大任何级数的收敛半径。

对任意常数 $c$ 代入 $s=c t^N$ 后，(2) 变成一元方程，故 $Y_N,H_N$ 分别变为 $\Theta(A(t,c t^N)),G(A(t,c t^N))$。若 $F(A)\ne0$，设按先比 $s$ 次数再比 $t$ 次数的次序，首项为 $w s^j t^i$。因 $F(a)=0$，$j>0$。对每个 $N>i$ 及 $c\ne0$，一元首项是 $w c^j t^{Nj+i}$。

按[一元首项 (2)](order.md#判据)，$H_N(t,c t^N)$ 也有这个首项。取 $t^{Nj+i}$ 的系数，关于 $c$ 是有限多项式，比较 $c^j$ 得
$$
                       [s^j t^i]H_N=w .
$$
若 $B(Y)\partial_s A=0$，这与 (3) 矛盾，证明 (1)。同样的比较还给出，只要 $F(A)$ 非零，(3) 右端的积分就与它有相同的双重首项。只须对任何在此首项以前的固定一项先充分增大 $N$ 即可。若 $F(A)=0$，所有代入的 $H_N$ 全零，按 $c$ 比较再取极限即给相反方向。

## 对已满足驻定条件的二元弧

若 $F(A)=0$，还有
$$
                          \partial_tY=W(Y)\partial_t A .
                                                                    \tag{4}
$$
在每个有限代数 $\mathbb k[[t,s]]/(t,s)^{n+1}$ 先作[共同驻定代数上的标记](sheet.md#单点的等价判据)。对 $h$ 和任一分离 $b$ 进有理磁矩，其代数值代入 $s=c t^N$ 就是 $Y_N(t,c t^N)$ 的该读数，取足够高的截断即可。比较 $c^j$ 可知 $Y_N$ 的这些读数其实与 $N$ 无关。对任意实分离位置也成立，因为对固定 $N,i,j$，其读数系数可由有限个 $c$ 的一元驻定系数插值，故连续。每份带链图按[切口公式](../analytic/network.md#壁和腿)和同一插值论证亦与 $N$ 无关。于是 $Y_N=Y$，在 (2) 中选两个不同的 $N$ 再消去 $s\partial_s$，得 (4)。本节只在 (1) 之后使用。
