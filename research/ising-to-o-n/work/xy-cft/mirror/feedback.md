# 在磁移位之间闭合的转移分式

**格点推导，待复核。** 延续[一枚磁移位](rapidity.md)的有限横图、$T=UVU$、$A=\log U$，$0<\beta\le12/25$，$|J_{ij}|\le\beta$，最大度四。这里消去该页右端的任意量子算子，在左、右都只留真实角乘子的交换子。代价是两个范数一的谱平均与一个已知完全有界范数的 Schur 乘子。逐项取算子范数仍不足以收缩。

## 两个半层

令 $Q$ 为 $V^{1/2}U=QT^{1/2}$ 的极分解酉。定义
$$
  X_i=Q^*N_i Q,\qquad Y_i=Q^* Z_i Q,\qquad
  D_i=[N_i,A]=\tfrac i2\sum_{j\sim i}J_{ij}\sin(\theta_i-\theta_j).
$$
此页 $D_i$ 是乘子本身。取 $p>0$，将 $T$ 的本征值记为 $a,b$，记 $z=pa/b$。定义
$$
    (K_p L)_{ab}=\frac{2\sqrt z}{1+z}L_{ab},\qquad
    F_{ab}=\frac{z-1}{z+1}B_{ab},\qquad G=K_p B.
$$
$B$ 为有界输入，可带任意辅助空间。$K_p$ 的完全有界范数至多一，因为
$$
               K_p L=\int_{\mathbb R}
              p^{it} T^{it} L T^{-it}\frac{dt}{\cosh(\pi t)}.
$$
下面固定一个 $i$，要求 $B$ 不作用在 $i$ 且与每个邻角乘子交换。

记 $v_n=I_{|n|}(\beta)/I_0(\beta)$，$s_n=v_n/v_{n+1}$。按 $X_i$ 的整数谱定义 Schur 乘子 $H_i$，其非对角系数为
$$
       h_{nm}=\frac{s_n-s_m}{(n-m)\sqrt{s_ns_m}},\qquad n\ne m .
$$
对角值选法见下节。对 $\operatorname{Ad}_Z F=Z F Z^*$，有
$$
 \boxed{\begin{aligned}
       [X_i,G]&=-K_p[D_i,F],\\
       (\operatorname{Ad}_{Z_i}-I)F
         &=\tfrac12 K_p\operatorname{Ad}_{Y_i}H_i[X_i,G]  \\
         &=-\tfrac12 K_p\operatorname{Ad}_{Y_i}H_i K_p[D_i,F].
 \end{aligned}}                                                       \tag{1}
$$
在上述假设下这些是能量图域上的型等式，若右端交换子有界则得到有界算子。$F$ 不预设为有界。该 Schur 乘子可取
$$
  \boxed{\qquad
     \|H_i\|_{\rm cb}=s_0-1/s_0
             =2/\beta+I_2(\beta)/I_1(\beta)-I_1(\beta)/I_0(\beta).
   \qquad}                                                           \tag{2}
$$
这也是[转移和式](temperature.md#固定温度的矛盾)的零电流项。注意 (1) 右端 $D_i$ 只含 $Z_i Z_j^*$ 及其伴随。若只用 (2) 与乘积差的三角不等式，每个最近邻给出至多 $\beta\|H_i\|_{\rm cb}/4$ 乘本点及该邻点的磁交换子范数之和，四邻相加的总系数仍接近四。

## 从有界输入到型等式

先在 $T$ 的两个固定本征向量间计算。$B+F$ 与 $B-F$ 分别是
$$
       \sqrt p\, T^{1/2}G T^{-1/2},
            \qquad p^{-1/2}T^{-1/2}G T^{1/2}.                         \tag{3}
$$
在第一式上交换 $N_i-D_i=U N_i U^{-1}$，在第二式上交换 $N_i+D_i=U^{-1}N_i U$。两算子都与 $B$ 交换。经过相应的半层后两者都变成 $X_i$，故
$$
    [N_i-D_i,F]_{ab}=\sqrt z [X_i,G]_{ab},\qquad
   -[N_i+D_i,F]_{ab}=z^{-1/2}[X_i,G]_{ab}.
$$
相加给 (1) 的首式。

再在 (3) 两式上作用 $\operatorname{Ad}_{Z_i}-I$。左侧分别为 $(\operatorname{Ad}_{Z_i}-I)F$ 与其负值，经过半层的右侧共轭由下式计算
$$
   T^{-1/2} Z_i T^{1/2}=Y_i s_{X_i}^{1/2},
              \qquad T^{1/2} Z_i T^{-1/2}=Y_i s_{X_i}^{-1/2}.
$$
这是极分解与单点 Fourier 移位。两式在谱块 $a,b$ 上分别除以 $\sqrt z$ 与 $z^{-1/2}$，然后相减。所得右边为
$$
     Y_i\left(s_{X_i}^{1/2} G s_{X_i}^{-1/2}
             -s_{X_i}^{-1/2} G s_{X_i}^{1/2}\right)Y_i^*
                       =\operatorname{Ad}_{Y_i} H_i[X_i,G],
$$
给 (1) 第二式。

说明域的细节。$T$ 的非零本征向量光滑，$N_i\pm D_i$ 与 $Z_i^{\pm1}$ 作用后在 $T^{-1}$ 的域内。事实上将本征向量写为 $a^{-1}T w_a$，$T^{-1}$ 移过这些算子只需 $V^{-1} Z_j^{\pm1} V$，它们是 Fourier 位移乘至多线性增长的系数。对有限多个角移位的乘积同理。因此 (3) 在所需配对中可按谱截断取极限。

具体取图域 $\mathcal G=\operatorname{Dom}\log T$。$F$ 与其伴随都是由 $\mathcal G$ 至 Hilbert 空间的连续算子。确实在 $\log T$ 的任一宽度一的输入谱带，把 $r(pa/b)$ 按 $\log b$ 在带中心展开。函数在中心半径二的盘上对全部 $a,p$ 一致有界，故展开成单侧乘子之积的范数和有统一上界。对各单位带用 Cauchy–Schwarz，得所需图域界，左侧同样。于是 $[D_i,F]$ 是连续型。$K_p$ 保持这类连续型。

映到 $Q$ 一侧后，$QTQ^*=V^{1/2}U^2 V^{1/2}$ 夹在 $e^{\pm 2\|A\|}V$ 之间。取对数得到 $\log(QTQ^*)-\log V$ 为有界型差，从而两算子域一致、图范数等价。这里的界可依赖有限体积。交换子的 $X_i$、$s_{X_i}^{\pm1/2}$ 均从 $\mathcal G$ 连续映到 Hilbert 空间，$Y_i$ 和伴随保持 $\mathcal G$。下节的 Schur 分解在 $\log V$ 的图域上也有界，因为分解只用角动量乘子。因此 (1) 右侧可在该图域计算。左端的 $Z_i^*$ 也保持 $\mathcal G$，说明如下。对任意 $w$，写 $\nu_T(s,w)=\|\mathbf1_{T\le e^{-s}} w\|$，则
$$
  \nu_T(s,U w)\le \|U\|\nu_V(s/2,w)+\|U^{-1}\|e^{-s/4}\|w\|.
$$
这是先按 $V$ 截断，余下用 $\|T^{-1/2}UV^{1/2}\|=1$。右侧第二项的系数也可直接取一，因 $\|U^{-1}\|\ge1$。把 $U$ 换为 $U^{-1}$ 且互换 $T,V$ 有反向式。积分 $s\,ds$ 的平方尾即得 $\mathcal G=U\operatorname{Dom}\log V$，而 $Z_i^*$ 与 $U$ 交换且保持 $\operatorname{Dom}\log V$。故左端亦为连续型。上述各式从有限谱核心延拓即可。

## Schur 范数的精确值

把下标分为 $n\ge0$ 与其镜像 $-n-1$。因 $s_{-n-1}=1/s_n$，矩阵写成
$$
           h=\begin{pmatrix}A&C\\ C&A\end{pmatrix},
     \qquad C_{nm}=\frac{\sqrt{s_n s_m}-1/\sqrt{s_n s_m}}{n+m+1},
                         \quad n,m\ge0 .
$$
本节 $A$ 表示同侧的系数块。将证明可补它的对角使 $C\pm A\ge0$，这里指每个有限主子阵。于是交换 $h$ 的两块行就得到正定核。若所得核的 Gram 向量为 $g_n$，则 $h_{nm}=\langle g_{-n-1},g_m\rangle$。按 $X_i$ 的谱投影在另一因子接上这些向量，即得完全有界范数至多 $\sup_n C_{nn}$。下界由单一矩阵元取得。

记 $b=\beta/2\le .24$，$u_n=1/s_n$。将 $A,C$ 同时按两侧各乘 $\sqrt{u_n}$ 缩放为 $A',C'$，则
$$
 C'_{nm}=\frac{1-u_nu_m}{n+m+1},\qquad
 A'_{nm}=\frac1b\sum_{j\ge0}(-1)^j
           \prod_{l=0}^j u_{n+l}u_{m+l}.
                                                                    \tag{4}
$$
后式在 $n\ne m$ 由 $s_n=(n+1)/b+u_{n+1}$ 迭代，余项趋零因 $u_n\le b/(n+1)$，对角也按该式定义。

在 $L^2([0,1],dx)$ 的单项式 $x^n$ 上记 $U_l$ 的乘子为 $u_{n+l}$，$J_l$ 的乘子为 $1/(n+l+1)$。有
$$
  J_l f(x)=\int_0^1 t^l f(tx)\,dt,\quad
  \|J_l\|\le1/(l+1/2),\qquad
  \|U_0\|\le.54,\quad \|U_l\|\le.2\quad(l\ge1).
$$
后两个界从有限连分式的末端取零开始，按
$U_l=b J_l (I+b J_l U_{l+1})^{-1}$ 向前推。$l\ge1$ 时 $b\|J_l\|\le.16$，$l=0$ 时至多 $.48$，所写常数在这两步下均有余量。对每个单项式，标量迭代从远端取零收敛到 Bessel 比，因为每步在非负参数上 Lipschitz 常数至多 $b^2$。再用多项式稠密性。

若 $f(x)=\sum c_n x^n$ 为任意多项式，则
$$
       \left|\sum c_n u_n\right|
          =b\left|\int_0^1(I-U_0U_1)f(x)\,dx\right|
                            \le1.108 b\|f\|_2 .
$$
对 (4) 第 $j$ 项用此界，将 $f$ 换为 $U_1\cdots U_j f$。故
$$
   |c^*A'c|\le\frac{1.108^2 b}{1-.2^2}\|f\|_2^2
                 < .31\|f\|_2^2\quad(f\ne0),
     \qquad c^*C'c\ge(1-.54^2)\|f\|_2^2 .
$$
这证明所需正性。最后对 $n\ge1$，
$$
      C_{nn}=\frac{s_n-u_n}{2n+1}
           \le\frac{n+1}{b(2n+1)}\le\frac2{3b}<1/b-b\le C_{00},
$$
使用 $u_{n+1}\le u_n$。因此上确界就是 $C_{00}$，而它正是原矩阵下标 $0,-1$ 的非对角元，证明 (2)。
