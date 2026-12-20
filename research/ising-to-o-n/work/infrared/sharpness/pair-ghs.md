# 任意铁磁图上两点等强场的磁化凹性

取整数 $N=d+1\ge2$，有限零场铁磁单位球面图中指定两个不同点 $i,j$，其余图任意。置
$$
    U=(\sigma_i+\sigma_j)/2,\quad s=|U|^2,\quad
    T=e\cdot U,\quad M(r)=\frac d{dr}\log\mathbb E e^{rT},
$$
其中 $e$ 是任意固定单位向量。

**定理。** 对每个 $r>0$，
$$
                      M''(r)<0 .                                      \tag{1}
$$
导数在同一场方向上取三次。这里不要求内图有交换两个端点的自同构。另有 $-\lim_{r\downarrow0} M''(r)/r>0$。这是 GHS 型不等式的一个方向，未涵盖多个不同方向的混合导数。

## 匹配两个矩

按两端的零场有效角权，$s=(1+\sigma_i\cdot\sigma_j)/2$ 的密度正比于
$$
                 [s(1-s)]^{d/2-1}K(s),\qquad 0<s<1 .
$$
给定 $s$ 后 $U$ 在半径 $\sqrt s$ 的球面均匀分布。这里 $K$ 为正，可由正常数乘 $\prod_\nu(s+c_\nu)$，$c_\nu>0$，在复紧集上一致逼近。$N=2$ 见[圆周端角](../../longitudinal-zero/terminal.md#圆周和展开中心)，$N\ge3$ 见[实际角核的逼近](stein-angle.md#角核)。故若 $L=\log K$，则
$$
    L'\ge0,\qquad L''\le0,\qquad (sL')'\ge0,\qquad
                         (s^2L'')'\le0 .                              \tag{2}
$$
后两条分别逐项用 $s/(s+c_\nu)$ 和 $-s^2/(s+c_\nu)^2$。以下比较只用 (2) 和 $K$ 的正性、光滑性。

先固定 $r>0$。令 $A(s,r)$ 为给定 $s$ 后 $e^{rT}$ 的期望，定义
$$
             a_k(s)=\frac{\partial_r^k A(s,r)}{A(s,r)},\qquad
                                   k=0,1,2,3.
$$
这些函数就是倾斜后 $T$ 的各阶条件矩。对 $0<s_0<\cdots<s_l<1$，$l\le3$，有
$$
              \det(a_k(s_j))_{0\le j,k\le l}>0 .                      \tag{3}
$$
事实上 $A(s,r)=\sum_{n\ge0} b_n s^n r^{2n}$，$b_n>0$。对截断级数先不除 $A$，按 Cauchy–Binet 展开，$n_0<\cdots<n_l$ 的项是正因子乘 $\det(s_j^{n_i})$ 与降阶乘行列式 $\det((2n_i)^{\underline k})$。前者是正的广义 Vandermonde 行列式，后者是普通 Vandermonde 行列式。保留第一个正项再取极限即得 (3)。特别 $a_1$ 严增。

以下以 $K_*$ 代替 $K$ 时，同样乘 $A(s,r)$ 后归一化，记相应期望为 $E_*$，原来的场后期望记 $E$。将用到的比较规则如下。若两个概率密度之差与 $a_0,\ldots,a_{l-1}$ 正交，且相差非零，便至少有 $l$ 次变号。若正好有 $l$ 次变号，则与 $a_l$ 的积分符号等于最右一段的符号。确实，在 $k$ 个变号点上用 $a_0,\ldots,a_{k-1}$ 插值 $a_k$，误差由 (3) 在最右侧为正，逐段交替。乘密度差积分，对 $k<l$ 得矛盾，对 $k=l$ 得符号。零区间可在其中任取切点。

考虑两参数核
$$
                K_*(s)=s^{b/2}e^{\lambda s},\qquad b,\lambda\ge0 .
$$
存在这样的 $b,\lambda$ 使
$$
      E a_1=E_* a_1,\qquad E a_2=E_* a_2,\qquad E a_3\le E_* a_3.      \tag{4}
$$
若 $K$ 常数，直接取 $b=\lambda=0$。否则 $E a_1$ 严格介于常数核的值与 $a_1(1)$ 之间。先只用 $b$ 或只用 $\lambda$ 各自匹配 $E a_1$，这可由严格递增和极限看出。再在两者之间连续改变 $b$，解出连续的非负 $\lambda$ 保持这一匹配。

当 $b=0$，对数密度比 $L-\lambda s+\mathrm{const}$ 凹，因此密度差至多变号两次，有两次时为 $-,+,-$，故 $E a_2\le E_*a_2$。当 $\lambda=0$，对数密度比关于 $\log s$ 凸，由 $(sL')'\ge0$，反得 $E a_2\ge E_*a_2$。故可同时匹配前两矩。现在对数密度比 $D$ 满足
$$
                     s^2 D''=s^2 L''+b/2
$$
不增，所以 $D$ 先凸后凹。两密度若不相同，必须有三次变号，其次序为 $+,-,+,-$，因 $D'$ 先不减后不增。再用 (3) 就得 (4)。

场后 $T$ 的三阶中心矩正是 $M''(r)$。所以只须证明每个 $K_*$ 都有 (1)。对不同 $r$ 选出的核可以不同，这里比较时始终在当前参数上固定核再微分。

## 纯幂角权

先取 $\lambda=0$。令 $E$ 现为 $s^{b/2}$ 下的场后期望，以点表示 $r\partial_r$，写
$$
 \begin{aligned}
   y&=r E T,\qquad q=r^2\operatorname{Var}(T),\qquad u=d+b+y,\\
   Z&=r^2 E s,\qquad P=r^2\dot{(E s)},\qquad B=-r^3 M''(r) .
 \end{aligned}
$$
有 $y,q>0$。在给定长度的球面上分部积分得
$E(T^2\mid s)=s-d\,a_1(s)/r$，所以
$$
          Z=q+y(d+y),\qquad \dot y=y+q,\qquad \dot q=2q-B .
$$
直接微分 $Z$ 得 $\dot Z=2Z+P$，故
$$
                 B=(d+2y)q-dy-P .                                    \tag{5}
$$
另一方面，用 $s\partial_s A=(r/2)\partial_r A$，对
$s^{(d+b)/2}(1-s)^{d/2}A(s,r)$ 积分全导数，得到
$$
      P=u(r^2-Z)-dZ,\qquad
      \dot P=(2-u-d)P+(y+q)(P+dZ)/u .                                \tag{6}
$$
例如第一式中用到 $\dot{(E s)}=r(E[sT]-E s\,E T)$。第二式由第一式微分而得。

构造两个同时成立的下界。以 $y$ 为自变量，置
$$
 \begin{gathered}
  a=2(d+y)^2,\qquad v=u(u+d+1)+y(d+y),\\
  R=(d+2y)v-a y,\qquad t=d y v,\qquad l=d y^2 a,\\
                  Q=t/R,\qquad L_0=l/R .
 \end{gathered}
$$
因 $u\ge d+y$，有 $v>a$，故 $R>0$。特别
$L_0=(d+2y)Q-dy$。下列三个标量不等式在 $y>0,d\ge1,b\ge0$ 上严格成立，整系数计算见下节。撇号仅在此处表示对 $y$ 求导。
$$
 \begin{aligned}
  2Q-(y+Q)Q'&>0,\\
  (2-u-d)L_0+(y+Q)\big[(L_0+d[Q+y(d+y)])/u-L_0'\big]&>0,\\
  \mathcal B(Q)&>0,\qquad \partial_q\mathcal B(q)>0\quad(q\ge0),
 \end{aligned}                                                       \tag{7}
$$
其中置 $f=(d+2y)q-dy$，
$$
 \mathcal B(q)
  =u[2q(y+q)+d(q-y)+4yq-(2-u-d)f]
          -(y+q)[f+d(q+y(d+y))].
$$

证明
$$
                    q>Q,\qquad P>L_0 .                                \tag{8}
$$
记 $u_0=d+b$，零场下 $s$ 的前两矩为
$$
       s_1=\frac{u_0}{u_0+d},\qquad
       s_2=\frac{u_0(u_0+2)}{(u_0+d)(u_0+d+2)}.
$$
球面二阶和四阶矩给出
$$
 \begin{aligned}
    \lim_{r\downarrow0}\frac P{y^2}
       &=(d+1)(s_2/s_1^2-1)
        =\frac{2d(d+1)}{u_0(u_0+d+2)}
        >\frac{2d^2}{u_0(u_0+d+1)}
         =\lim_{r\downarrow0}\frac{L_0}{y^2},\\
    \lim_{r\downarrow0}\frac B{y^2}
       &=3\left(1-\frac{(d+1)s_2}{(d+3)s_1^2}\right)>0 .
 \end{aligned}
$$
故 $P>L_0$ 在起始区间成立。此时
$$
      \dot{(q-Q)}=(2-d-2y-Q')(q-Q)+P-L_0+2Q-(y+Q)Q'.
$$
最右两组项为正，零阶系数在 $r\downarrow0$ 时为 $1-d+O(r^2)$。用积分因子从零起积即得 $q>Q$，因为 $q-Q\to0$ 且从任意小的正起点到固定 $r$ 的零阶传播因子有界。

若 $q=Q$ 是首次接触且 $P\ge L_0$，上式仍给严格正导数。若 $P=L_0$ 是首次接触且 $q\ge Q$，则由 (6)
$$
     \dot{(P-L_0)}
        =(2-u-d)L_0+(y+q)\big[(L_0+d[q+y(d+y)])/u-L_0'\big]>0.
$$
确实，方括号在 $q=Q$ 时已严格正，由 (7) 及 $2-u-d\le0$，并且随 $q$ 递增。这排除了首次接触，证明 (8)。

最后，若 $B=0$，则 $P=f$、$\dot q=2q$。将 (5) 微分并用 (6) 得
$$
                       u\dot B=\mathcal B(q)>0
$$
由 (7)、(8) 成立。这与从正侧首次接触零矛盾。故纯幂时 $B>0$。

## 多项式验证

依次把 (7) 前两式乘 $R^3,u R^3$，将 $\mathcal B(Q)$ 乘 $R^2$，$\partial_q\mathcal B(q)$ 保持不变。在 $(d-1,y,b,q)$ 中的非零系数全正。前面三个多项式在 $b=d-1=0$ 时也都有非零项。以下是完整的整数展开。

```python
from sympy import Poly, symbols
D,Y,B,Q=symbols('d y b q')
d,y,b,q=[Poly(v,D,Y,B,Q) for v in (D,Y,B,Q)]
d=d+1
u=d+b+y
a=2*(d+y)**2
v=u*(u+d+1)+y*(d+y)
t=d*y*v
r=(d+2*y)*v-a*y
l=d*y*y*a
h=l+d*(t+y*(d+y)*r)
f=(d+2*y)*q-d*y
k=u*(2*q*(y+q)+d*(q-y)+4*y*q-(2-u-d)*f)-(y+q)*(f+d*(q+y*(d+y)))
def test(P):
 print(len(P.terms()),P.total_degree(),min(P.coeffs()),sum(P.coeffs()))
 assert min(P.coeffs())>0
 assert any(i==j==k==0 for (i,_,j,k),_ in P.terms())
test(2*t*r*r-(y*r+t)*(t.diff(Y)*r-t*r.diff(Y)))
test(u*(2-u-d)*l*r*r+(y*r+t)*(h*r-u*(l.diff(Y)*r-l*r.diff(Y))))
test(u*(2*t*(y*r+t)+d*(t-y*r)*r+4*y*t*r-(2-u-d)*l*r)-(y*r+t)*h)
test(k.diff(Q))
```

各行依次给非零项数、总次数、最小非零系数和系数和，得到
$$
  (154,10,6,713200),\ (255,12,2,3090624),\
                   (110,9,4,78496),\ (20,3,1,90).
$$

## 加上指数权

令 $\eta=2\lambda$，$z=r^2/2$，设
$$
       f(z,\eta)=M(r)/r,\quad h=-f_z,\quad
       C=3h+2z h_z=-M''(r)/r .
$$
此处 $M$ 已含权 $e^{\eta s/2}$。这些量在 $z=0$ 用解析延拓。纯幂证明给 $\eta=0$ 时 $C>0$，包括零点。由 $C=3h+2zh_z$ 积分也得 $h>0$。

用[径向热方程](../../dimer-hit/cubic/hierarchy.md#热方程)。这里可以避免另行验证纯幂时的 $-h_z$ 符号。配分关于 $\eta$ 的导数是关于向量场的 Laplace 算子的一半，因为 $s=|U|^2$。以
$\mathcal L=z\partial_z^2+(N/2+1+2zf)\partial_z$，得到
$$
 \begin{aligned}
    \partial_\eta h&=\mathcal L h+h_z+(4f-2zh)h,\\
    \partial_\eta C&=\mathcal L C+(4f-6zh)C-d h_z .
 \end{aligned}
$$
这些式子也可以对
$\partial_\eta f=\mathcal L f+f^2$ 直接微分得到。

在 $\eta$ 的任一紧区间上，一致有
$$
                 M(r)=1-\frac d r+O(r^{-2}) .
$$
余项的前两阶导数每次多降一幂。确实，底层仍可取两个均匀球面自旋，权为 $s^{b/2}e^{\eta s/2}$。强场最大点在两自旋都等于 $e$，该权在那里正且光滑。取[高场局部坐标](../../dimer-hit/cubic/hierarchy.md#高场边界)，两处场强均为 $r/2$，局部主项即给出上式。最大点邻域外权有界，积分连同任意固定次场导数均有指数小的相对误差，不用在 $s=0$ 微分该权。因此 $h,C$ 在充分大 $z$ 处均一致严格正。

先用标量最大值原理于 $h$，得 $h>0$。具体可截断至有统一正右边界的有限区间，在左端 $z=0$ 二阶项消失，一阶系数严格正，比较一个足够小的 $\epsilon e^{-c\eta}$ 严格下解即可。故 $C(0,\eta)=3h(0,\eta)>0$。若 $C$ 在内部首次达到零，则此点
$$
                    -d h_z=\frac{3d h}{2z}>0 .
$$
于是 $\partial_\eta C>0$，矛盾。故 $C>0$，这就证明了全部替代核的 (1)，再由 (4) 得原图的 (1)。

最后原图在 $r=0$ 的严格性也可独立读出。令 $x=2s-1$，$g=\mathbb E x\ge0$。由[前两次球谐比较](../../longitudinal-zero/terminal.md#任意两端图的角核与球谐次序)，
$\operatorname{Var}(x)\le(1-g^2)/N$，所以
$\mathbb E s^2/(\mathbb E s)^2\le1+1/N$。由球面四阶矩可知
$$
   -\lim_{r\downarrow0}\frac{M''(r)}r
     =\frac{3(\mathbb E s)^2}{N^2}
          \left(1-\frac{N\mathbb E s^2}{(N+2)(\mathbb E s)^2}\right)>0 .
$$
