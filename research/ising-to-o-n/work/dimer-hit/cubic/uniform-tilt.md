# 指数角权的双通道锐方差界

## 定理

固定 $N=d+1\ge3$。设 $t\in[-1,1]$ 的概率律为
$$
           d\nu=\mathrm{const}\cdot(1-t^2)^{d/2-1} e^{Jt}\,dt ,
                         \qquad J>0 .
$$
以 $x=1+t,\ m=1+g,\ n=1-g$ 记 $g=\mathbb E_\nu t$ 及两个端点权的均值。沿用[和通道](slope.md#积分不等式)与[差通道](slope.md#差通道的拆分)的双线性型，记
$$
          M_+(f,h)=mD(f,h),\qquad
          M_-(f,h)=-n\tilde D(f,h),\qquad M=M_++M_- .
$$
对每个 $f\in L^2(\nu)$ 都有
$$
               \boxed{\quad M(f,f)\le\frac{2d}{J}
                                      \operatorname{Var}_\nu f .\quad} \tag{1}
$$
等号恰对应仿射函数。特别地，若 $f$ 光滑，右侧可再换成
$2d\int W(f')^2/J$，其中 $W$ 是[差商比较](angular-matrix.md#一个外积压缩)中的协方差积分权。最后这一步只需对双份方差中的 $f(b)-f(a)$ 在 $a,b$ 之间使用 Cauchy 不等式。

(1) 是两个通道取同一函数的估计，适用于条件均值沿同一个端点方向的读数。下面用两次常数方向的 Schur 补证明。

## 消去仿射函数

在[总导数恒等式](slope.md#总导数的恒等式)及差通道的相同计算中取 $F=J(2-x),\ \tilde F=-Jx$。两个带 $f'$ 的项相消，得到
$$
                      M(f,t)=\frac{2d}J\operatorname{Cov}_\nu(t,f).
$$
$x,t$ 相差常数，两个通道都消去常数。先在多项式上应用该恒等式，再由稠密性延伸到 $L^2$。故只需对 $f\perp1,t$ 证明 (1) 的严格版本。

以下置
$$
 \begin{gathered}
 v=\operatorname{Var}_\nu t,\quad
 B_+=m^2 n/(d+m)-v,\quad B_-=v-m n^2/(d+n),\\
       z=d/J,\qquad q=g+z,\qquad
        K=\frac{2B_+B_-}{B_++B_-}.
 \end{gathered}
$$
$B_\pm$ 均严格正，由[两个端点标量的不等式](slope.md#差通道的拆分)。按定义展开，此时 (1) 等价于
$$
             \big(\mathbb E_\nu[t^2 f]\big)^2
                      \le K\,\mathbb E_\nu[(q-t)f^2].                \tag{2}
$$
确实，$M(f,f)$ 等于
$2\mathbb E_\nu[(t-g)f^2]+(1/B_++1/B_-)(\mathbb E_\nu[t^2 f])^2$。
有 $q>1$。因为球面分部给 $v=1-g^2-g z$，且
$v\le(1-g^2)/(d+1)$，故 $z\ge d(1-g^2)/((d+1)g)>1-g$。


## 两次 Schur 补

令 $A$ 为乘以 $t$ 在常数正交补上的压缩，$A_1$ 再限制至 $\{1,t\}^\perp$。写 $\delta=t-g$，以 $b$ 代表 $t^2$ 在 $\{1,t\}^\perp$ 上的正交投影。记
$$
   R=\mathbb E_\nu\frac1{q-t},\qquad
   a=\langle\delta,(q-A)^{-1}\delta\rangle=z-\frac1R,\qquad
   c=\frac{\mathbb E_\nu t\delta^2}{v} .
$$
这里 $a$ 的第二种表示由以常数函数为第一方向分块得到。对 $q-A$ 再以 $\delta/\sqrt v$ 为第一方向分块，余块为 $q-A_1$，交叉列为 $-b/\sqrt v$。故
$$
           \langle b,(q-A_1)^{-1} b\rangle=v(q-c)-v^2/a .
$$
左侧正是 (2) 的最佳常数。

由 $g'=v$ 及 $v=1-g^2-gz$，
$$
          v'=-(2g+z)v+g z^2/d,\qquad c=g+v'/v .
$$
因此
$$
        v(q-c)-K=2qv-g z^2/d-K
                     =\frac{(d+2g^2)v^2}{g(1-g^2)} .
$$
后一等式直接代入 $B_\pm$ 化简。于是只需
$$
         a<\frac{g(1-g^2)}{d+2g^2},\qquad\text{即}\qquad
      R<R_0=\left(z-\frac{g(1-g^2)}{d+2g^2}\right)^{-1}.              \tag{3}
$$
分母由上面对 $z$ 的下界严格正。

## 预解式的标量比较

对 $1/(q-t)$ 作一次分部积分，得到
$$
 0=(1-q^2)\mathbb E_\nu\frac1{(q-t)^2}
       +\big[-(d-2)q+J(1-q^2)\big] R+d-1+J(g+q).
$$
将平方平均下界取成在 $\{1,t\}$ 上的投影模平方，得 $P(R)\ge0$，其中
$$
 P(y)=(1-q^2)\left[y^2+\frac{(zy-1)^2}{v}\right]
              +\big[-(d-2)q+J(1-q^2)\big]y+d-1+J(g+q).
$$
$P$ 在 $y\ge1/z$ 上严格递减，且由 Jensen 有 $R\ge1/z$。以下证明 $P(R_0)<0$，即得 (3)。

令 $u=v/(1-g^2)^2$。由[球面方差上界](../../infrared/sharpness/stein-angle.md#同均值的方差上界)，可写
$$
     \frac1u=(d+1)\left(1+\frac{d-3}{d+3}g^2\right)+w,\qquad w\ge0 .
$$
将 $z=(1-g^2-v)/g$ 代入。为消去分母，置
$$
 \begin{aligned}
   E&=d\,u(g^2-1)+d+2g^2u(g^2-1)+g^2,\\
   P_0&=-P(R_0)\,\frac{u(1-g^2)[1-u(1-g^2)]E^2}{g^2}.
 \end{aligned}
$$
$E=g(z-g(1-g^2)/(d+2g^2))(d+2g^2)/(1-g^2)>0$，故所需即 $P_0>0$。


写 $a=g^2=t_0/(1+t_0),\ d=2+n$。代入 $u$ 后，将 $P_0$ 乘
$$
          \big[(d+1)(d+3+(d-3)a)+(d+3)w\big]^3(1+t_0)^4
$$
得到关于 $t_0,w,n$ 的整系数多项式。三变量次数分别为 $4,3,7$，共有 $117$ 个非零系数，最小者为一。以下为整数证书。

```python
import sympy as s
d,g,u,n,t,w,z = s.symbols('d g u n t w z')
B = 1 - g**2
v = B-g*z
q = g+z
R = 1/(z-g*B/(d+2*g**2))
P = ((1-q**2)*(R**2+(z*R-1)**2/v)
     + (-(d-2)*q+d*(1-q**2)/z)*R + d-1+d*(g+q)/z)
P = s.factor(s.factor(P).subs(z,B*(1-u*B)/g))
E = d + g**2 - (d+2*g**2)*u*B
num, den = s.fraction(P)
assert s.expand(den + u*B*(1-u*B)*E**2) == 0
P0 = s.cancel(num/g**2)
a = s.symbols('a')
poly = s.Poly(P0, g)
assert all(i % 2 == 0 for (i,), c in poly.terms())
P0 = sum(c*a**(i//2) for (i,), c in poly.terms())
T = (d+1)*(d+3+(d-3)*a)+(d+3)*w
P1 = sum(c*(d+3)**i*T**(3-i) for (i,),c in s.Poly(P0,u).terms())
P2 = s.Poly(sum(c.subs(d,n+2)*t**i*(1+t)**(4-i) for (i,),c in s.Poly(P1,a).terms()),t,w,n)
print(P2.degree_list(),len(P2.terms()),min(P2.coeffs()))
assert min(P2.coeffs())>0
```

次数检查中的 $t$ 表示这里的 $t_0$。所乘因子为正，而 $t_0>0,\ n,w\ge0$。例如多项式在 $w=n=0$ 仍有严格正的 $t_0$ 项。因此 $P_0>0$，(3) 严格成立，完成 (1) 的证明。
