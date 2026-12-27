# 双向 Abel 等式确定真实盘的模对数

**研究推导，待复核。** 使用[两端角平均 (1)](diameter.md#两端的同一函数)及该文的全部探针。比较 [Ising 的两端数据](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/Cone/TwoEnds.lean#L21)和[矩形交换](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/Cone/Rectangle.lean#L22)。本页给出全部标量反演，包含无穷远端的可积性。仅此计算本身不使用场的额外性质。

## 结论

设 $L\ge0$，实数 $b\ge0$，有限 $q\colon\mathbb R\to[0,\infty)$。实值 Borel 函数 $S(T,a)$ 在 $a>L$ 上按区间 $(T,T+a)$ 的包含不减。假设对全部 $T\in\mathbb R,\ a>L$ 满足
$$
   \int S(T,a/c)\,d\gamma(c)=ba-q(T+a)/a,\qquad
   \int S(T-a/c,a/c)\,d\gamma(c)=ba-q(T-a)/a,
      \quad d\gamma(c)=\frac{dc}{\pi\sqrt{c(1-c)}}\quad(0<c<1).
$$
则存在实数 $d,e$，使每个 $T\in\mathbb R,\ a>L$ 都有
$$
  \boxed{\qquad
       q(T)=bT^2+dT+e,\qquad
       S(T,a)=-q'(T)-\frac{2q(T)}a .
       \qquad}                                                       \tag{1}
$$
特别在[同一物理网](diameter.md)上取 $L=2\rho$、$b=H[\eta]/2$，即给出盘模数对每个允许长度的精确公式，$q(T)$ 为二次剖面生成元的旋转平均。因为 $q\ge0$，有 $e\ge0,\ d^2\le4be$。在固定 $\rho,u$ 的复线性探针空间上，$b,d,e$ 都是二次型，因 $q(T)$ 对每个固定 $T$ 都是二次型。故 (1) 可极化。

## 两条射线和一个矩形

记 $x<y,\ a=y-x>L$，置
$$
    F(x,y)=S(x,y-x),\quad h(t)=q(t)-bt^2,\quad
    R(x,y)=\frac{F(x,y)}{y-x}+\frac{2bxy}{(y-x)^2}.
$$
将 $F$ 换成 $-2bxy/(y-x)$ 时两端公式成立，$q(t)=bt^2$，直接用 $\int c\,d\gamma=1/2$。扣去此项，在正向用 $c=(y-x)/(z-x)$，反向用 $c=(y-x)/(y-r)$，得
$$
 \begin{aligned}
   \int_y^\infty R(x,z)\frac{dz}{\sqrt{z-y}}
                          &=-\frac{\pi h(y)}{(y-x)^{3/2}},\\
   \int_{-\infty}^x R(r,y)\frac{dr}{\sqrt{x-r}}
                          &=-\frac{\pi h(x)}{(y-x)^{3/2}} .
 \end{aligned}                                                       \tag{2}
$$
每项绝对收敛。原始积分的被积函数由 $F(x,y)$ 下盖，故其有限值就保证绝对收敛。另一方面 $F(x,y)\le b(y-x)$，由正向平均及 $q\ge0$。

令 $x_0<x_1<y_0<y_1$ 且 $y_0-x_1>L$，以 $\delta_x,\delta_y$ 表对应两点的后值减前值。用 $k(v)=\mathbf1_{v>0}/\sqrt v$，约定非正数处为零。计算
$$
      \iint R(r,z)\,\delta_x k(x-r)\,\delta_y k(z-y)\,dr\,dz .
$$
只需用 $r<x_1,\ z>y_0$，其余处积分取零。在此象限上 $R$ 有界，因
$$
      F(x_1,y_0)\le F(r,z)\le b(z-r)
$$
且 $|r|/(z-r), |z|/(z-r)$ 均有界。每个核差都是 $L^1$ 函数，远端为 $O(|v|^{-3/2})$。故可交换次序。先对 $z$ 用 (2)，再对 $r$ 积分，用
$$
       \int_0^\infty\frac{dv}{\sqrt v\,(a+v)^{3/2}}=\frac2a
$$
得到 $-2\pi\delta_x\delta_y[h(y)/(y-x)]$。反序则得 $-2\pi\delta_x\delta_y[h(x)/(y-x)]$。从而
$$
                \delta_x\delta_y\frac{h(y)-h(x)}{y-x}=0.             \tag{3}
$$

固定 $x_0,x_1$，(3) 表明
$$
       \frac{h(y)-h(x_1)}{y-x_1}-
       \frac{h(y)-h(x_0)}{y-x_0}
$$
在 $y>x_1+L$ 恒定。通分知 $h(y)$ 在此半轴上是一份至多二次的多项式，因其系数为 $x_1-x_0\ne0$。任意两条这样的半轴有共同开段，且并集覆盖全轴，故 $q$ 是同一份多项式。这里不需先给 $q$ 的连续性或可微性。

## 反演和首项

暂写 $q(t)=At^2+dt+e$。固定 $T$，置 $G(v)=S(T,1/v)$，$0<v<1/L$，$L=0$ 时右端按无穷读取。用正向公式取 $a=1/u$，换 $v=uc$，得到
$$
    \frac1\pi\int_0^u\frac{G(v)}{\sqrt{v(u-v)}}\,dv
               =\frac{b-A}u-q'(T)-u q(T).                          \tag{4}
$$
任意 $0<w<1/L$，$G(v)/\sqrt v$ 在 $(0,w)$ 绝对可积，由 (4) 在 $u=w$ 的绝对收敛得出。故 (4) 两边都可按 $du/\sqrt{w-u}$ 从 $0$ 积到 $w$，左边绝对收敛用
$$
        \int_v^w\frac{du}{\sqrt{(u-v)(w-u)}}=\pi.
$$
这迫使 $b=A$。剩下的右边正是 $G_0(v)=-q'(T)-2v q(T)$ 的相同变换，再积分得
$$
                \int_0^w (G(v)-G_0(v))\frac{dv}{\sqrt v}=0
                            \qquad(0<w<1/L).
$$
所以 $G=G_0$ 几乎处处。由 $G$ 单调、$G_0$ 连续即逐点相等，证明 (1)。

特别对真实盘，每个固定热探针有
$$
    \lim_{a\to\infty} k(D(T,a))=-q'(T),\qquad
    \lim_{a\to\infty} k(D(T-a,a))=q'(T).
$$
这两项之和为零，只是同一向量的模读数极限。若要读成两只整锥互逆的模算子关系，还需处理极限图的分离性及生成元的共同核心。
