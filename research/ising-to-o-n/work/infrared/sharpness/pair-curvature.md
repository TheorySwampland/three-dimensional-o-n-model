# 两点场与层次模型的定量磁化凹性

取整数 $N=d+1\ge3$。采用[层次球面模型](../../dimer-hit/cubic/hierarchy.md#构造与结论)的操作。初值允许下列两种，其中每个初值取一份独立图。

* 一个指定点，带正权。
* 任意一张有限零场铁磁图，指定两个不同点，带任意正权。其余点不参与后续的场及加边。

把指定点称为可见点。初值按可见点正权得到向量窗口 $U$，允许对独立直和中的各个窗口分别作正缩放并合并，还允许反复乘 $e^{\lambda|U|^2/2}$，其中 $\lambda\ge0$。最后令 $k$ 为所有可见点的总数，取
$$
        T=e\cdot U,\quad M(r)=(\log \mathbb E e^{rT})',\quad
        y=rM,\qquad q=r^2M',\qquad B=-r^3M'',
$$
这里 $e$ 为单位向量，撇号对 $r$ 求导。

**定理。** 对任意 $r>0$，
$$
   \boxed{\quad
     q\le g_k(y):=\frac{k(d+3)y}{k(d+3)+2y},
       \qquad B\ge F_k(y):=
                 \frac{d y^2}{k d(d+3)/5+3dy/2+y^2}.
    \quad}                                                            \tag{1}
$$
特别是任意背景图上任意两个同向场都可取 $k=2$。这里 $k$ 与图中没有受场的点数无关。若取固定点数、正权与有限耦合的极限，仍可保留原来的 $k$。

## 单点与直和

对一个单位权单点，记 $n=q/y$。由 $M'=1-d M/r-M^2$，以点为 $r\partial_r$，有
$$
     \dot y=y(1+n),\qquad
     \dot n=(1-n)(d+n)-2yn,\qquad B=y[(d+2y)n-d].
$$
有
$$
  \frac{d+G(y)/y}{d+2y}\le n\le\frac{d+3}{d+3+2y},\qquad
              G(y)=\frac{dy^2}{d(d+3)/5+3dy/4+y^2}.                 \tag{2}
$$
对函数 $a(y)$ 置
$$
      S(a)=(1-a)(d+a)-2ya-y(1+a)a' .
$$
在上界 $a=(d+3)/(d+3+2y)$ 处 $S=-(1-a)^2(a+3)<0$。在下界处 $S>0$，见末节。两端 $a$ 都在 $y\downarrow0$ 时趋于一，$n$ 也趋于一。差 $n-a$ 满足的 $\log r$ 导数方程，除 $S(a)$ 外的项是 $n-a$ 乘一个趋于 $-d-1$ 的系数。用积分因子从零起积得 (2)，也得 $B\ge G\ge F_1$。

窗口缩放仅改变场强参数。直和时 $y,q,B,k$ 各自相加。因 $g_k(y)=k g_1(y/k)$ 及 $g_1$ 凹，上界在直和下保留。下界对每块以 $F_k$ 的分母作权用 Cauchy 不等式，再用 $\sum_i y_i^2\le(\sum_i y_i)^2$ 即可。

## 热流上的两个势垒

固定 $k\ge2$，给模型加 $\lambda|U|^2/2$。令
$$
      \mathcal L_j=r^2\left[
                \partial_\lambda-\tfrac12\partial_r^2
                      -\left(\frac d{2r}+M\right)\partial_r\right]
                        +j r\partial_r .
$$
配分在向量场上满足热方程，故
$\mathcal L_0 M=-dM/2$。直接对 $r$ 微分得
$$
 \begin{aligned}
   \mathcal L_j y&=(j-d)y-y^2+(j-1)q,\\
   \mathcal L_2 q&=(3-2d-2y)q+d y+q^2,\\
   \mathcal L_3 B&=3[(2-d-y+q)B+d(y-q)] .
 \end{aligned}
$$
对标量函数 $f(y)$，链式法则给
$\mathcal L_j f=f'\mathcal L_j y-\tfrac12 f''(y+q)^2$。

简记 $g=g_k,\ F=F_k$。先看 $q-g$，当 $q=g$ 时
$$
      W:=\mathcal L_2(q-g)
           =(3-2d-2y)g+d y+g^2-g'[(2-d)y-y^2+g]
                              +\tfrac12 g''(y+g)^2<0 .                \tag{3}
$$
此式也是仅含 $y,d,k$ 的有理式。于是
$\mathcal L_2(q-g)\le c_2(q-g)$，系数 $c_2$ 在紧集连续，$r\to0$ 时趋于 $2-2d<0$。用最大值原理得 $q\le g$，边界细节见下。

再看 $B-F$，有
$$
 \begin{aligned}
   \mathcal L_3(B-F)
       &=3(2-d-y+q)(B-F)+E(q),\\
   E(q)&=3[(2-d-y+q)F+d(y-q)]\\
       &\hspace{12mm}{}-F'[(3-d)y-y^2+2q]+\tfrac12 F''(y+q)^2>0
                                         \qquad(0\le q\le g).        \tag{4}
 \end{aligned}
$$
其中 $E$ 是 $q$ 的二次以下多项式，末节将检验 $E(g)>0$ 及 $E'(0),E'(g)<0$。再用最小值原理即得 $B\ge F$。

具体地，在 $\lambda$ 的任一有界时间区间内，$r\uparrow\infty$ 时 $y\to\infty,\ q\to dk/2,\ B\to dk$ 一致成立。这是[高场局部展开](../../dimer-hit/cubic/hierarchy.md#高场边界)，预先积分不可见点得到正光滑底权，不影响主项。因此右边界可固定为充分大的有限数，两式在该处均严格满足。$r=0$ 时两个比较差连续且为零。对上面两个不等式除以 $r^2$ 后零阶系数有统一上界，第二个因为 $2-d\le0$ 且 $y,q=O(r^2)$。取足够大的常数 $C$，将待证非正的差乘 $e^{-C\lambda}$，若有正最大点则必在 $r>0$ 内部且 $\lambda>0$，与微分不等式矛盾。整个比较只在 $r>0$ 处微分，不须假设零点的正规椭圆性。$k=1$ 时加边只是常数。

## 将两点初值归约为一条边

若两点间有任意背景图，用[移动长度区间](pair-unequal.md#移动长度区间)的比较。在固定 $r>0$ 时有一张正权两点单边图，满足场后 $T$ 的前两矩相等、三阶矩不小于原图。因此两图的 $y,q$ 相同，原图 $B$ 不小于单边图。单边图由两个独立点合并再加 $\lambda|U|^2/2$ 得到，故已知 (1)。比较证明任意两点初值也满足 (1)。结合直和与热流保持性，即得结论。

## 整系数核验

以下检验 (2) 中下界的 $S$，以及 (3)、(4)。令 $d=2+z,\ k=2+j$。展开每个有理式的分子、分母，所有非零系数均正，唯一例外是 $E(g)$ 分子中一起取出的
$$
                y^3 j^3(2532000-100000y+200000y^2).
$$
它非负，由二次式的判别式可见。其余部分都含一个不依赖 $z,j$ 的严格正系数项。代码中用 $p g$ 代替 $q$，对 $p$ 的导数和对 $q$ 的导数同号。

```python
import sympy as s
y,d,z,p,j=s.symbols('y d z p j')
k=2+j
G=d*y*y/(d*(d+3)/5+3*d*y/4+y*y)
a=(d+G/y)/(d+2*y)
F=d*y*y/(k*d*(d+3)/5+3*d*y/2+y*y)
g=k*(d+3)*y/(k*(d+3)+2*y)
q=p*g
W=(3-2*d-2*y)*g+d*y+g*g-s.diff(g,y)*((2-d)*y-y*y+g)+s.diff(g,y,2)*(y+g)**2/2
E=3*((2-d-y+q)*F+d*(y-q))-s.diff(F,y)*((3-d)*y-y*y+2*q)+s.diff(F,y,2)*(y+q)**2/2
def check(P,exception=False):
 a0,b0=s.fraction(s.factor(P))
 for X in (a0,b0):
  C=s.Poly(X.subs(d,2+z),y,z,j)
  if exception and X==a0:
   block=y**3*j**3*(2532000-100000*y+200000*y*y)
   C-=s.Poly(block,y,z,j)
  assert min(C.coeffs())>0
  assert any(h==i==0 for (k,h,i),c in C.terms())
check((1-a)*(d+a)-2*y*a-s.diff(a,y)*y*(1+a))
check(-W)
check(E.subs(p,1),True)
check(-s.diff(E,p).subs(p,0))
check(-s.diff(E,p).subs(p,1))
```
