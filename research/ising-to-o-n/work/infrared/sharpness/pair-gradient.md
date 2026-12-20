# 两点任意同向场与任意测试的平方修正

设 $N=d+1\ge3$，有限零场铁磁单位球面图上指定两个不同点 $i,j$。在
$$
      U=\alpha\sigma_i+\beta\sigma_j,\qquad
                   \alpha,\beta\ge0,\quad\alpha+\beta=1
$$
上加向量场 $r e$，$e$ 为单位向量。对任意 $S=v_i\sigma_i+v_j\sigma_j$ 写
$$
       z=r^2/2,\qquad \mathbb E_r S=r e\,g_S(z),\qquad
       R_S(z)=\mathbb E_r |S|^2-|\mathbb E_r S|^2,\qquad h=-g_U' .
$$
撇号对 $z$ 求导，零点取解析延拓。

**定理。** $h>0$，且所有这样的实测试列都满足
$$
             \boxed{\qquad -R_S'\ge d\,\frac{(g_S')^2}{h}.\qquad}      \tag{1}
$$
两个权及 $r$ 全正、测试非零时不等式严格。两端之间允许任意零场铁磁背景。证明使用[迹方差矩阵](pair-trace.md)的两种长度律，以及[定量磁化凹性](pair-curvature.md)。末步为紧区间上的有理区间证书，附完整程序。

于是[层次构造的两点初值](pair-unequal.md#层次构造的两点初值)可在不等强时也允许两点内任意实测试。取直和及径向热流时仍由该处说明保留 (1)。从而[层次块的并联估计](hierarchy-test.md)对这样扩展的初值、任意两臂和所有可见点的任意有符号测试成立。此处没有测试独立内图中其它不可见点。

## 矩阵与标量条件

先设 $r,\alpha,\beta$ 都正。保留[两种长度律](pair-trace.md#两种长度律)的记号。为便于代入，列出具体量。令
$$
 \begin{gathered}
  V=\alpha\sigma_i-\beta\sigma_j,\quad
  \rho=\alpha-\beta,\quad c=\rho^2,\quad t=r^2|U|^2,\quad
                    t_-=r^2c,\quad t_+=r^2,\\
  D(t)=\sqrt t/M_N(\sqrt t),\quad
  A=E_\mu D,\quad u=E_\mu t,\quad S_2=\operatorname{Var}_\mu t,\\
  y=rM,\qquad M=e\cdot\mathbb E_r U,\qquad
       n=r^2(\partial_r M)/y,\qquad B=-r^3\partial_r^2 M,\\
  l=A-d-y,\quad w=A S_2/u^2,\quad
  b=y\,\operatorname{Cov}_\mu(t,D)/S_2,\qquad m=\rho r^2/u .
 \end{gathered}
$$
$M_N$ 为单点曲线，$\mu$ 为零场长度律乘 $N+2$ 维单点配分再归一化。已知
$$
 \begin{gathered}
  u=Ay,\qquad 0<b<1,\quad 0<w\le1-m^2,\qquad n=l+wb,\\
  0<l\le n_*\le n<1,\quad b\ge b_*=(1-n_*)/2,\qquad b\le y/(A+1).
                                                                    \tag{2}
 \end{gathered}
$$
这里 $n_*$ 为[单点斜率 (8)](pair-trace.md#两个斜率估计)处的量。$l\le n_*$ 用该处的 $u\le t_*$，因为 $A=u/y$。末式用 $t-D(D-d)$ 不减，得 $D$ 在 $u,t$ 间的差商不超过
$1/(D(u)+D(t)-d)\le1/(A+1)$。由 $n<1$ 得 $h=y(1-n)/r^4>0$。

记 $F=F_2(y)$ 为[定量下界](pair-curvature.md#两点场与层次模型的定量磁化凹性)，则
$$
 B\ge F=\frac{d y^2}{2d(d+3)/5+3dy/2+y^2},\qquad
 n\le n_{\max}:=\min\left(\frac{d+3}{d+3+y},\frac d y\right).           \tag{3}
$$
第二个上界可由[同 $y$ 的独立等权比较](pair-trace.md#差窗口的磁化)读出。因 $t/D(t)$ 严增且凹，$t$ 是它的凸函数，故按该处的 $-,+,-$ 变号，实际场后 $E_\nu t$ 不大于替代值。于是 $yn=E_\nu t-dy-y^2$ 也至多为替代值。单点的 $q=r^2\partial_r M_N$ 不超过 $d/2$，因为 $r\partial_r q=dy-(d-2+2y)q$，这里 $y=rM_N(r)$。故两个独立点合计至多 $d$。

对给定 $r$，在基底 $(U,V-mU)$ 上计算 (1) 左减右的矩阵，乘以 $r^4$。测试系数在求导时固定。由[未修正矩阵](pair-trace.md#矩阵)以及
$$
              -r^4 g_U'=y(1-n),\qquad
              -r^4 g_V'=my(1-l)
$$
得到
$$
 \begin{pmatrix}
        B & m y w [y-(d+2y)b]\\
        m y w [y-(d+2y)b]&
               (1-m^2)y^2 w(1-b)-d m^2 y w^2 b^2/(1-n)
 \end{pmatrix}.
$$
置 $\gamma=w/(1-m^2)\in(0,1]$。由 $B\ge F>0$，考察 Schur 补，只需证明
$$
      1-b>(\gamma-w)
                \left[\frac{d b^2}{y(1-n)}
                           +\frac{[y-(d+2y)b]^2}{F}\right].            \tag{4}
$$

## 斜率较小时

由[单点斜率上界 (2)](pair-curvature.md#单点与直和)，
$b_*\ge y/(d+3+2y)$。于是 $b\le y/(d+1+y)\le 2b_*=1-n_*$。由 (2)
$$
            1-n\ge(1-w)(1-n_*).
$$
本节考虑 $b\le y/(d+2y)$。用 $\gamma\le1$，只须证
$$
    F\left[1-b-\frac{d b^2}{2 y b_*}\right]
                          > [y-(d+2y)b]^2 .                          \tag{5}
$$
左减右凹，故只看两端 $b_*$ 与 $\min(y/(d+2y), y/(d+1+y))$。

在上端取 $b_*\ge y/(d+3+2y)$。当 $y\ge1$，方括号至少是
$1/2-3d/[2(d+2y)^2]>0$，而右侧为零。当 $y\le1$，代入 $b=y/(d+1+y)$，乘清正分母，约去 $y^2$，要证
$$
 5d^3+d^2(1+8y-4y^2)
   +d(19y+18y^2-15y^3-2)-10y^2(1-y)^2>0 .
$$
由 $0\le y\le1$ 和 $d\ge2$ 直接成立。

在下端置 $J=y-(d+2y)b_*=[(d+2y)n_*-d]/2\ge0$。单点有
$$
              J\le \min\left(\frac{3y}{d+3+5y/2},\frac d{2y}\right).
                                                                         \tag{6}
$$
说明这一步。设 $j$ 为右侧任一候选上界，$a=(d+2j)/(d+2y)$。在[单点微分方程](pair-curvature.md#单点与直和)中须检验
$$
              S(a)=(1-a)(d+a)-2ya-y(1+a)a'\le0 .
$$
第一候选代入，$-S(a)(d+2y)^3(2d+5y+6)^3/(2y^2)$ 等于
$$
 \begin{aligned}
 &52d^4+468d^3y+96d^3+1557d^2y^2+792d^2y-180d^2\\
 &\qquad{}+2260dy^3+2052dy^2-576dy+1200y^4+1680y^3-432y^2>0 .
 \end{aligned}
$$
第二候选给
$-S(a)=d(d-2)(d^2+6dy+d+6y^2)/(y(d+2y)^3)\ge0$。
第一候选按该处积分因子比较，第二候选在小 $y$ 时已严格高于 $n_*$，同样比较即可。

现在 (5) 即 $F(1+J/y)/2>J^2$。左减右关于 $J$ 凹，在零点严格正。对 (6) 第一候选只需
$$
     20d^3+100d^2y+36d^2+125dy^2-90dy-72d-360y^2>0 .
$$
$d\ge3$ 时逐项合并即可。$d=2,\ y\le2$ 时化为 $16+22y-11y^2>0$。余下 $d=2,\ y\ge2$ 用第二候选，仅需 $y^4-3y-4>0$。证明了 (5)。

## 斜率较大时的两个矩约束

以下设 $b>y/(d+2y)$，由 $b\le y/(d+1+y)$ 可知 $y>1$。记
$$
   H_-=(u-t_-)/\sqrt{S_2},\qquad
   K_3=\begin{cases}211/100,& H_-\le4,\\221/100,&H_->4.\end{cases}
$$
沿用[单边三阶矩比较](pair-trace.md#两个斜率估计)，有
$$
                 E_\mu (u-t)_+^3\le K_3 S_2^{3/2}.
$$
事实上 $6/\exp(1)<221/100$。当 $H_-\le4$，以变量 $v=(u-t)/\sqrt{S_2}$，把 $v_+^3$ 在 $v>2$ 处换为
$8+12(v-2)+8(v-2)^2$。所得函数在 $v\le4$ 上支配原函数，因差为 $(v-2)^2(4-v)$ 于 $2\le v\le4$。其三阶差商仍非负，因二阶导数不减。故同样可用平移指数律上界期望。该期望为 $6/\exp(1)-2/\exp(3)<211/100$，两处数值比较均可用 $2.718<\exp(1)<2.719$。

令 $U_0=D(u)$。用 $t-D(D-d)$ 不减，
$$
 \begin{aligned}
 S_2 &\ge (2U_0-d)\operatorname{Cov}_\mu(t,D)
                  +E_\mu[(t-u)(D(t)-U_0)^2],\\
 (2U_0-d)b&\le y+\frac{K_3 y\sqrt{S_2}}{(U_0+D(t_-)-d)^2}.
                                                                    \tag{7}
 \end{aligned}
$$
第二式舍去 $t\ge u$ 的正贡献，再用 $D$ 的差商界。还可强化单点下界为
$$
                 D(t)\ge d/2+\sqrt{t+d(d+2)/4}.                       \tag{8}
$$
确实单点记 $Y=t/D$、$n_*=D-d-Y$，由单点磁化凹性 $(d+2Y)n_*\ge d$。所以
$D(D-d)-t=D n_*\ge d/2$。

第二个约束联立方差、均值与支撑位置。记
$$
    j=\frac{(u-t_-)(t_+-u)}{S_2},\quad
    \delta=\frac{u-t_-}{u},\qquad
    A_0=d+y,\qquad j_0=1+\frac{d(A_0/\gamma-1)}{A_0-1}.
$$
由[方差估计 (6) 的证明](pair-trace.md#一个方差和一个偏度界)，
$$
     \frac{u^2-t_-t_+}{S_2}=\frac A\gamma
              \ge1+\frac{A-1}{d}(j-1).
$$
所以 $N\le j\le 1+d(A/\gamma-1)/(A-1)\le j_0$，其中 $A\ge A_0$。且
$$
              (2u-t_--t_+)/u=(A/\gamma-j)w/A\ge0.
$$
由[同均值的较强角方差界 (2)](stein-angle.md#同均值的方差上界)，换元
$x=(2t-t_--t_+)/(t_+-t_-)$，有
$$
       \frac{(A/\gamma-j)^2 w}{A}
         =\frac{(2u-t_--t_+)^2}{S_2}
                    \le \frac{2(d+3)}{N d}\,j(j-N).                  \tag{9}
$$
这里该文的证明只用角权对数凹及角均值非负。具体地若 $\bar x=E_\mu x$，则 $j=(1-\bar x^2)/\operatorname{Var}_\mu x$，代入即得。因 $A_0>N$，有 $j_0<A_0/\gamma$。故 (9) 中可以将 $A,j$ 换为 $A_0,j_0$ 而得到较弱的必要条件。又 $\delta$ 为
$$
      \delta^2-(1-\gamma j/A)(w/\gamma)\delta
                                          -(\gamma j/A)(w/\gamma)=0
$$
的正根。根随 $\gamma j/A$ 与 $w/\gamma$ 都不减，因根不超过一。故同样可以代入 $A_0,j_0$ 得 $\delta$ 的上界。

## 无量纲区间

以下标量参数只用于验证 (4)。置
$$
   p=1/d,\quad x=d/A_0,\quad r_0=1-x,\quad
   a=x p=1/A_0,\quad Z=w/x,\quad
            v=\frac{(d+2y)b-y}{r_0\sqrt d}>0 .
$$
于是 $r_0=y/A_0>a$，$0< p\le1/2$，
$$
        b=\frac{r_0(1+x\sqrt p\,v)}{1+r_0},\qquad
        \frac{n_{\max}}x
          =M_0:=\min\left(\frac1{r_0},\frac{1+3p}{1+3xp}\right).
$$
由 $w\le\gamma\le1$ 及 $n\ge wb$ 得
$$
   Z\le\min(\gamma/x,M_0(1+r_0)/r_0)
        \le\min(1/x,(1+r_0)/r_0^2)<4 .                               \tag{10}
$$
记
$$
   \zeta=\frac{\gamma j_0}{d}=p\gamma+\frac{1-a\gamma}{1-a},\quad
               t_0=x\zeta,\qquad Q=x Z/\gamma.
$$
由 (9) 和支撑位置上界得
$$
 \begin{aligned}
     Z&\le\frac{2(1+3p)}{1+p}
                  \frac{\zeta(1-\gamma)}{(1-a)(1-t_0)^2},\\
     \delta&\le\delta_0:=
          \frac{(1-t_0)Q+\sqrt{(1-t_0)^2Q^2+4t_0 Q}}2 .
                                                                   \tag{11}
 \end{aligned}
$$
若 $\delta_0^2(1+a)\le16 w a$，可取 $K_3=211/100$，因为
$H_-^2=A\delta^2/w$、$A=A_0+l\le A_0+1$。否则取 $221/100$ 也可上界。

令
$$
 \begin{aligned}
  \eta&=\sqrt{r_0+x^2(1+2p)/4},\qquad f=\eta+x/2,\\
  L&=\max\left(x(1/2+p),
                 \sqrt{r_0(1-\delta_0)+x^2(1+2p)/4}\right).
 \end{aligned}
$$
由 (8)，$U_0\ge f A_0$，$D(t_-)-d/2\ge L A_0$。又 $A\le U_0$，$\sqrt{S_2}=y\sqrt{Aw}$。把 (7) 右侧的 $\sqrt A$ 换成 $\sqrt{U_0}$，再用 $z\mapsto\sqrt z/(z+L A_0-d/2)^2$ 在 $z\ge f A_0$ 上递减，就可把 $U_0$ 在两边均换为 $f A_0$。由 $2\eta\ge1+r_0$，化简给
$$
 v\le \frac{K_3 r_0\sqrt{f Z}}{(\eta+L)^2}
                          -\frac{x\sqrt p}{\eta(2\eta+1+r_0)} .       \tag{12}
$$
这里第一项还舍掉了乘子 $(1+r_0)/(2\eta)\le1$。

用 $n\le n_{\max}$，为了 (4) 只须证明
$$
 1-b>(\gamma-w)
       \left[q_0(b/r_0)^2+T v^2\right],                             \tag{13}
$$
其中
$$
  q_0=\frac{x r_0}{1-n_{\max}},\qquad
  T=2x^2(1+3p)/5+3xr_0/2+r_0^2\le1-xr_0/2.
$$
故 $q_0\le x(1+3a)$，若 $x<1/2$ 还可用 $q_0\le x r_0^2/(r_0-x)$。

## 端区间和有理证书

先看 $0<r_0\le1/16$。由 $a<r_0$ 及
$f=1+x^2p/(2\eta+1+r_0)$，有 $f\le17/16,\ \eta\le9/16,\ \eta+L\ge1$。于是 (12) 给
$$
       0<v\le (23/10) r_0\sqrt Z-(3/4)\sqrt p,\qquad
                       \sqrt p\le(16/5) r_0\sqrt Z .
$$
置 $z_0=r_0^2 w\le1/256$。得到 $a\le11z_0,\ x\sqrt p\,v\le8z_0,\ v^2\le6z_0$，末式用 $x\ge15/16$。因 $(1+33z_0)(1+8z_0)^2\le1+52z_0$，(13) 左减右至少为
$$
  1-\frac{r_0}{1+r_0}-(1-w)\frac{x}{(1+r_0)^2}-59z_0
              =\frac{2r_0+w x}{(1+r_0)^2}-59z_0>0 .
$$

余下 $0\le x\le15/16$。以下给出 (10)–(13) 的有理子盒证明。输入盒为 $x,p,\gamma,Z$ 依次上下界，代码对同一参数用大写作下界、小写作上界，只有 $Z$ 使用 $U,Z$。函数中 $r,R$ 是 $r_0$ 的下、上界。所有算术用有理数，平方根由整数平方根给下、上界。说明各步取界的方向。

* $W,A$ 是 $w,a$ 的下界。$\zeta$ 随 $p,x$ 均不减，关于 $\gamma$ 仿射，故用两端点最大值。$t$ 是 $t_0$ 的上界。以 (10)、(11) 减小 $Z$ 上界。$M_0$ 关于 $p$ 不减，第二候选关于 $x$ 不增。正根随两个输入不减，故可用 $Q,t$ 的上界。
* $\eta^2=(1+r_0)^2/4+x^2p/2$ 随 $x$ 不增、随 $p$ 不减，$h,H$ 分别为其平方根下、上界。$f$ 的上界用有理化公式，$L$ 用下界。按 (11) 之后的充分条件选 $K_3$ 上界。由 (12) 得 $v$ 上界，若为负就排除当前盒。
* $B,b$ 给 $b/r_0,b$ 的上界。$q,T$ 给 $q_0,T$ 的上界，其中 $r_0^2/(r_0-x)$ 随 $x$ 在 $[0,1/2)$ 不减。最后一行按 (13) 的严格号逐盒判定。未通过的盒沿加权宽度最大的坐标二分，不丢弃边界。

三个初始盒分别覆盖 $d=2,\ d=3,\ d\ge4$。循环检查的总盒数按这三种情形依次为 $37621,7439,21979$，已包含被二分的盒。

```python
from fractions import Fraction as F
from math import isqrt
scale=1<<28
def root(a,upper=False):
    assert a>=0
    m=isqrt((a.numerator*scale*scale)//a.denominator)
    return F(m+int(upper),scale)

def ok(X,x,P,p,G,g,U,Z):
    r,R=1-x,1-X
    a,A=x*p,X*P
    W=X*U
    if A>=R or W>g:
        return True
    z=max(p*j+(1-a*j)/(1-a) for j in (G,g))
    t=min(F(1),x*z)
    if t<1:
        Z=min(Z,2*(1+3*p)/(1+p)*z*(1-G)/(1-a)/(1-t)**2)
    M=min(1/r,(1+3*p)/(1+3*X*p))
    Z=min(Z,g/X if X else F(4),M*(1+r)/r)
    if Z<U:
        return True
    Q=min(F(1),x*Z/G) if G else F(1)
    u=(1-t)*Q
    delta=min(F(1),(u+root(u*u+4*t*Q,True))/2)
    h=root((1+r)**2/4+x*x*P/2)
    H=root((1+R)**2/4+X*X*p/2,True)
    f=1+x*x*p/(2*h+1+r)
    L=max(X*(F(1,2)+P),root(r*(1-delta)+X*X*(1+2*P)/4))
    K=F(211,100) if delta*delta*(1+a)<=16*W*A else F(221,100)
    v=K*R*root(f*Z,True)/(h+L)**2-X*root(P)/(H*(2*H+1+R))
    if v<0:
        return True
    C=1+x*root(p,True)*v
    B,b=C/(1+r),C*R/(1+R)
    q=x*min(1+3*a,r*r/(r-x) if x<r else F(4))
    T=1-X*r/2
    return 1-b>(g-W)*(q*B*B+T*v*v)

def run(P,p):
    stack=[tuple(map(F,(0,F(15,16),P,p,0,1,0,4)))]
    n=0
    while stack:
        v=stack.pop()
        n+=1
        if ok(*v):
            continue
        size=[(v[i+1]-v[i])*a for a,i in zip((8,4,4,1),range(0,8,2))]
        assert max(size)>F(1,10**6)
        i=2*size.index(max(size))
        m=(v[i]+v[i+1])/2
        stack.append((*v[:i+1],m,*v[i+2:]))
        stack.append((*v[:i],m,*v[i+1:]))
    print(n)

run(F(1,2),F(1,2))
run(F(1,3),F(1,3))
run(0,F(1,4))
```

由此得到 (13)，连同斜率较小的分支，证明 (4) 和 (1)。若 $\alpha\beta=0$，单点场仍有 $h>0$。在 $r=0$ 时同样由[零场四阶矩](pair-unequal.md#一个边的比较)得 $h>0$。故取连续极限即得其余非严格结论。
