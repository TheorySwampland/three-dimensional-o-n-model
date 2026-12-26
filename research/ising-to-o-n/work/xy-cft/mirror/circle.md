# 任意实场下一个圆自旋的弦长输运

**格点推导，待复核。** 记 $\mu_h(ds)\propto e^{h\cdot s}d\theta$，$s=(\cos\theta,\sin\theta)$，$h\in\mathbb R^2$。以单位圆上的欧氏弦长作代价。则
$$
                \boxed{\quad W_1(\mu_h,\mu_{h'})\le .518 |h-h'| .\quad}       \tag{1}
$$
常数可与[温度上界](temperature.md)相乘，在度四时仍严格收缩。下文最后给出一层的直接推论。

## 反射一次，再沿半圆输运

由 Lipschitz 对偶，只须对每个实弦长 $1$-Lipschitz 函数 $f$ 和单位方向 $e$ 上界 $\operatorname{Cov}_{\mu_h}(e\cdot s,f)$。取 $e$ 为第一轴，写 $h=(a,b)$，可用反射和变号取 $a,b\ge0$。用半圆的均匀平均 $\langle\cdot\rangle=\pi^{-1}\int_{-\pi/2}^{\pi/2}\cdot\,dt$。记
$$
 x=\cos t,\quad y=\sin t,\quad z=I_0(|h|),\quad
 m=\mu_h(s_1),\quad v=(x+m)e^{-a x+b y}/z,\quad
 w=(x-m)e^{a x+b y}/z.
$$
$B=(w-v)/2$ 的积分为零。置 $f_\pm=f(\pm x,y)$，则
$$
 \operatorname{Cov}_{\mu_h}(s_1,f)
   =\big\langle v(f_+-f_-)/2+B f_+\big\rangle
   \le \langle v x\rangle+\langle |C|\rangle,\qquad
          C(t)=\int_{-\pi/2}^t B(u)\,du .
$$
第一项因 $m\ge0$ 可按水平弦长估计，第二项分部积分，使用 $|f_+'|\le1$。$C$ 两端为零。对 $B$ 用 Neumann 展开，常数项为零，第一项为 $2\langle B y\rangle y$，其余频率至少二。对原函数应用 Parseval 等式得
$$
    \operatorname{Cov}_{\mu_h}(s_1,f)
      \le A+\sqrt{B_2/4+3 B_1^2/2},
   \qquad A=\langle v x\rangle,\quad B_1=\langle B y\rangle,
                           \quad B_2=\langle B^2\rangle .             \tag{2}
$$

## 参数的覆盖

任意单位投影的方差至多 $1/2$。事实上沿场及垂场的方差分别为 $m_0'(r)$ 和 $m_0(r)/r$，其中 $r=|h|$，$m_0=I_1/I_0$。而 $m_0(r)/r$ 从 $1/2$ 下降，用 Bessel 正级数看，它是权 $(r/2)^{2j}/(j!)^2$ 下 $1/(2j+2)$ 的平均。由两份独立样本的差平方，
$$
                     \operatorname{Var}_{\mu_h}f\le1-m_0(r)^2 .
$$
若 $r\ge2$，$m_0(r)\ge m_0(2)>.69$，末式用前五项及几何尾即可。因此 Cauchy–Schwarz 给所求协方差小于 $.512$。

对 $r\le2$，在 $[0,2]^2$ 内取步长 $1/10$ 的方格，只用 $r\le2.2$ 的节点。插值的是每个固定 $f$ 的真实协方差。沿任一参数的二阶导数绝对值至多四。该导数为 $s_1,f,s_j,s_j$ 的四阶累积量，四个中心化变量的乘积期望绝对值至多 $4/\sqrt2$，三项配对之和绝对值至多 $3/(2\sqrt2)$。故按两个方向作线性插值，误差至多 $2\cdot4\cdot .1^2/8=.01$。以下说明 (2) 在所用节点严格小于 $.508$。

## 有理数证书

记
$$
      J_{ij}(a,b)=\langle x^i y^j e^{a x+b y}\rangle .
$$
在半圆平均里奇次 $y$ 消失。偶次时用
$$
  M_{ij}=\langle x^i y^j\rangle,\qquad
  M_{i+2,j}=\frac{i+1}{i+j+2}M_{ij},\qquad
  M_{i,j+2}=\frac{j+1}{i+j+2}M_{ij},
           \qquad M_{00}=1,\quad M_{10}=2/\pi ,
$$
由分部积分得到。$J_{ij}$ 中将指数展开至总次数 $32$，$\pi$ 取 $3141592653589793/10^{15}$。对下列全部调用，每个 $J$ 的误差小于 $10^{-11}$。事实上指数绝对参数至多 $4.4$，Taylor 余项至多 $e^{4.4}4.4^{33}/33!$，换 $\pi$ 引起的误差至多 $10^{-15}e^{6.3}$。下面只需 Python 标准库。

```python
from math import factorial as fac, lcm
from functools import cache
from fractions import Fraction as Q
@cache
def M(i,j):
    if j%2:return Q(0)
    if j:return M(i,j-2)*(j-1)/(i+j)
    if i>=2:return M(i-2,j)*(i-1)/i
    return Q(1) if i==0 else Q(2*10**15,3141592653589793)
q=10
C={(i,j):[(u,v,M(i+u,j+v)/(fac(u)*fac(v)*q**(u+v)))
     for u in range(33) for v in range(33-u) if (v+j)%2==0]
     for i,j in [(0,0),(1,0),(2,0),(0,1),(1,1)]}
D=lcm(*(w.denominator for L in C.values() for u,v,w in L))
W={k:[(u,v,int(w*D)) for u,v,w in L] for k,L in C.items()}
@cache
def J(i,j,a,b):
    return Q(sum(w*a**u*b**v for u,v,w in W[i,j]),D)
for a in range(2*q+1):
    for b in range(2*q+1):
        if a*a+b*b>(2*q+2)**2:continue
        def P(i,j,s=1,t=1):
            return J(i,j,t*a,t*b)+s*J(i,j,-t*a,t*b)
        z=P(0,0)/2
        m=P(1,0,-1)/(2*z)
        A=(J(2,0,-a,b)+m*J(1,0,-a,b))/z
        B1=(P(1,1,-1)-m*P(0,1))/(2*z)
        B2=(P(2,0,1,2)-2*J(2,0,0,2*b)-2*m*P(1,0,-1,2)
           +m*m*(P(0,0,1,2)+2*J(0,0,0,2*b)))/(4*z*z)
        assert z>Q(99,100) and A<Q(507,1000)
        assert (Q(507,1000)-A)**2 > B2/4+Q(3,2)*B1*B1
```

其中 `P` 的第三个参数是反射项前的符号，第四个参数把两个场坐标同时放大。程序给截断量 $A+\sqrt{B_2/4+3B_1^2/2}<.507$ 所需的平方比较。说明余量。$z\ge1$，$|m|\le1$，$|J_{ij}|<82$，故由 $10^{-11}$ 的误差，$m$ 的误差至多 $3\cdot10^{-11}$。代回最后三式，$A,B_1,B_2$ 的各误差均小于 $10^{-7}$，且 $|B_1|=|\operatorname{Cov}_{\mu_h}(s_1,s_2)|\le 1/2$。故根号内真实量至多比截断量多 $2\cdot10^{-7}$，取根后即给 $.508$ 的界。结合插值与大场估计，沿连接 $h,h'$ 的直线积分，证明 (1)。

## 一层的推论

在最大度四的有限图上取 $|J_{ij}|\le12/25$，允许每个点有任意实向量场。定义 $C_{ij}=.518|J_{ij}|$，非邻边置零，$\sigma=4\cdot.518\cdot12/25=.99456$。对两份外场 $h,h'$ 下的 Gibbs 律，有一个耦合使
$$
       \mathbb E|s_i-s'_i|\le
          .518\sum_j [(I-C)^{-1}]_{ij}|h_j-h'_j|.                    \tag{3}
$$
确实同步随机刷新同一个点，用 (1) 对单点条件律取最优耦合，平均弦长向量 $d$ 每步至多变为
$d+(Cd-d+.518|h-h'|)/|\Lambda|$。两边缘从各自 Gibbs 律开始并保持不变，迭代后取弱聚点即可。逐点的耦合也可用有限网格取任意精度的可测近似。由 $(I-C)^{-1}=\sum_{k\ge0}C^k$，离 $i$ 图距至少 $R$ 的整行尾小于等于 $\sigma^R/(1-\sigma)$。对仅外部边界取值不同的情形，把接边作用计入外场，则 (3) 也给无限图局部极限唯一及对边界的一致指数衰减。

取三维自由 XY 的一个整层，固定上下邻层 $s,t$，条件律在该层正是 (3) 的模型，场为 $h_i=\beta(s_i+t_i)$。特别地，设 $\mathcal Z(h)$ 是层内配分函数。有限横层的两步转移**积分核**满足
$$
     \log T^2(s,t)=A(s)+A(t)+\log\mathcal Z(h)+\text{常数},
     \qquad A(s)=\tfrac12\sum_{ij}J_{ij}s_i\cdot s_j .
$$
$\log\mathcal Z(h)-\log\mathcal Z(0)$ 是逐点有界项之和，每项都可由半径 $R$ 的两层角近似到 $O(\sigma^R)$，常数与横层无关。任取次序逐点开启 $h_i$，增量为 $h_i$ 与本点均值的配对沿参数从零到一积分，每项至多 $2\beta$。将距本点 $R$ 外的场换为零即由 (3) 得到误差。这里取核值的普通对数，不能由此直接推断 $-\log T$ 的算子局域性。
