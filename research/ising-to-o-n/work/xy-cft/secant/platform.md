# 同时把两根尖射线截成平台

**原格定理，研究推导待复核。** 取三维自由 XY 的 $\beta_\chi$，采用[共同角胞平均](../modular/mean.md)。本页用[双侧竖直投影](vertical.md)和[两端的斜率](../modular/complement.md)把两个尖折点的相互作用换成两根有限斜段。没有使用条件互信息对第三组条件的单调性。

## 只读水平段

取 $R>0,\ 0<b\le1/16$，令 $t=\tan b$。给 $L,S\in(0,\infty]$，取图形 $J$ 为 $y<g(x)$，
$$
  g(x)=-t\min((-x)_+,L)+t\min((x-R)_+,S).
$$
左、右斜段的水平长分别为 $L,S$。中间的直段为 $[0,R]$。把 $x=R/2$ 当作[竖直投影](vertical.md#两次固定一侧)的原点，$A$ 只保留左边，$B$ 只保留右边。用 $p$ 表示各图边界上的根增量。写
$$
 \begin{aligned}
 V_{L,S}&=\int_{x<R/2}(p_A-p_J)\,dx+\int_{x>R/2}p_A\,dx,\\
 F_{L,S}&= t\int_{-L}^0(p_A-p_J)\,dx
           =t\int_R^{R+S}(p_J-p_B)\,dx,\qquad
 U_{L,S}=V_{L,S}-\cot b\,F_{L,S}.
 \end{aligned}                                                       \tag{1}
$$
$F$ 的等式用 $\int p\,dy$，见[两种力](join.md#两种力)。因而 $U$ 的第一种表示，只须在 $V$ 首式中删去 $-L<x<0$。另一种表示只须在 $V$ 的第二式删去 $R<x<R+S$。两种表示中的差都非负，剩余的单项也非负，因 $A$ 在水平半面内且 $B$ 包含水平半面。固定左端时用第一式，固定右端时用第二式，得到 $V,F,U$ 分别随 $L,S$ 不减。两端皆无限时记
$$
     V_b(R)=V_{\infty,\infty},\qquad
     F_b(R)=F_{\infty,\infty},\qquad
     U_b(R)=U_{\infty,\infty}.
$$
$F_b$ 正是[共线展开的水平力](../selection/straight.md#共线起步)。由[中央段公式](vertical.md#留一段水平直边)，$U_b(R)$ 有精确分解
$$
               U_b(R)=Q_b(R/2)+\int_{R/2}^\infty K_b(u)\,du ,
                    \qquad K_b(u)=K(\pi-b,u).                      \tag{2}
$$

## 右边截平的代价

对固定的 $L$ 和 $0<S<T<\infty$，将 $J$ 在右平台上的读数记为 $p_{L,S}(v)$，$v=x-R-S>0$。有
$$
 \boxed{\qquad
    0\le U_{L,T}-U_{L,S}
         \le\int_0^\infty[p_{L,T}(v)-p_{L,S}(v)]\,dv
         \le\frac{F_b(S/\cos b)}{\sin b}.
    \qquad}                                                        \tag{3}
$$

事实上在两图上分别作积分
$$
                    \int p\,(dx-\cot b\,dy).
$$
结果相等，因为各图两端的斜率都没有变。两斜段的系数各自为零。因此**不动的全部水平段**上，旧读数减去新读数的积分恰好等于 (3) 中间的量。不动的各段上图形随 $S$ 增大而扩大，故读数之差非负。只保留 $x<R/2$ 的水平段即得第一条上界。

将右平台起点移到原点。此时 $g$ 在 $[-S,0]$ 上为 $t x$，在 $x\ge0$ 为零，在 $x<-S$ 介于无限直线 $t x$ 和平台 $-t S$ 之间。由反单调性，
$$
       k_{b,S/\cos b}(v)\le p_{L,S}(v)\le K_b(v),
$$
其中 $k$ 为[截平角](../selection/torque.md#阶梯和尾部估计)的非负读数。这里已把该处的折线取补集再上下反射。右平台读数的上界对 $T$ 也成立。最后由[水平力的定义](../selection/straight.md#共线起步)，
$$
           \sin b\int_0^\infty [K_b(v)-k_{b,w}(v)]\,dv=F_b(w).
$$
代入即得 (3)。

令 $T\to\infty$ 时，$U_{L,T}\to U_{L,\infty}$。只需在 $U$ 的第一种表示中取极限。固定根时给定图形递增穷竭，而差非负递增。所有积分有限，由直射线上的可积半圆盘上界。左边也有同样的估计，转半周再取补集即可。这两步不要求另一端仍是无限斜线。

## 两端同时变浅

取 $L=S$，两次用 (3) 得
$$
 \begin{aligned}
       0\le U_b(R)-U_{S,S}
           &\le 2F_b(S/\cos b)/\sin b,\\
       V_b(R)
           &\le V_{S,S}
              +2F_b(S/\cos b)/\sin b+\cot b\, F_b(R).
 \end{aligned}                                                       \tag{4}
$$
若 $0<\lambda<1,\ 0<\eta<1/2$，取 $S=\lambda\eta R$，$b'=\arctan(\lambda\tan b)$。把两个铰点各向中央推进 $\eta R$，再向两端画斜率 $\tan b'$ 的射线。它们在原来的两个铰点处就已经覆盖截平高度 $tS$。按[竖直投影单调性](vertical.md#两次固定一侧)，$V_{S,S}\le V_{b'}((1-2\eta)R)$。故有
$$
 \boxed{\quad
   V_b(R)\le V_{b'}((1-2\eta)R)
        +\frac{2F_b(\lambda\eta R/\cos b)}{\sin b}
        +\cot b\,F_b(R).
      \quad}                                                        \tag{5}
$$
这是同时削弱两侧角度的比较。对 $0<R<A$ 积分，以 $C_b(0,A)=\int_0^A F_b(w)\,dw$ 表示，给出
$$
     \int_0^A V_b(R)\,dR
         \le \frac1{1-2\eta}\int_0^{(1-2\eta)A}V_{b'}(R)\,dR
              +\left(1+\frac{2}{\lambda\eta}\right)
                                        \cot b\, C_b(0,A).
$$
同角预算在缩短中段后有 $(1-2\eta)^{-1}$ 的放大。这个比较单独没有给出随开角的幂次下降。
