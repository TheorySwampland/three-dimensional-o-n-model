# 用两张多项式在同一圆周上分离磁腿

研究推导，待复核。在[两根磁腿之间的无迹键能](rectangle.md)中，所有条件和归一不变。对任意 $\epsilon>0$ 有
$$
 \boxed{\quad
     |\langle z_x\bar z_y D\rangle|
           \le C_{\gamma,\epsilon}\sqrt{a_r a_R}\,r^{-5/2+\epsilon}
                    \qquad (|x-y|_\infty\ge\gamma r).
       \quad}                                                       \tag{1}
$$
这里 $r\le R$ 是两根磁腿到无迹键能的距离加一。没有给出 $\epsilon=0$。下面直接改动前稿的复平移。关键是使用相互独立的两次横移，让原来矩形的两条水平边所占的调和测度可以任意小。

## 一个实系数多项式

令
$$
       P(w)=\tfrac1{100}(44+80w+42w^2+11w^3+3w^4+9w^5+5w^6).
$$
在 $w=e^{\mathrm i\theta}$ 上写 $c=\cos\theta$。则
$$
         |\operatorname{Im}P(w)|\le0.98,\qquad
         \operatorname{Re}P(w)=c\,H(c)/100,\quad H\ge 1 .
                                                                    \tag{2}
$$
为便于复用，给出有理数证书。展开得到
$$
 \begin{aligned}
 H(c)&=160c^5+144c^4-216c^3-136c^2+150c+92,\\
 100\operatorname{Im}P(w)&=\sin\theta\,Q(c),\\
 Q(c)&=160c^5+144c^4-136c^3-64c^2+102c+78 .
 \end{aligned}
$$
对 $T=H$ 及 $T=98^2-(1-c^2)Q^2$ 分别取 $d=5,12$。把 $T((j+u)/4)=\sum_{l=0}^d b_l u^l$，$-4\le j\le3$ 为整数。各小区间上的 Bernstein 系数为
$$
               \sum_{l=0}^k b_l\binom{k}{l}/\binom{d}{l},
                 \qquad 0\le k\le d .
$$
在 $j,k$ 上的最小值分别为 $17/10$ 与 $52303345/202752$。因 Bernstein 基非负且和为一，这给 (2)。

在 $|s|\le1/2$ 的实线段，$P(s)>0$，例如 $44-40-11/8-9/32>0$。且
$$
      P(s)+P(-s)\ge0.88,\qquad P(1/2)>0.96 .
$$
若 $u,v\ge0,\ u+v\le0.84$，则可取 $s\in[-1/2,1/2]$ 使
$$
               u\le P(s),\qquad v\le P(-s).
$$
若 $u\le P(-1/2)$ 可直接取 $-1/2$，否则按连续性取 $P(s)=u$。

## 包括全部坏方向

沿用[闭室和两个横向法线](rectangle.md#坏几何与一个矩形)。先在闭室内，记 $A=x_1>0,\ B=-y_1>0$。选 $n=e_3$ 或 $(e_2-e_3)/\sqrt2$，使
$$
       u=n\cdot x/A,\qquad v=-n\cdot y/B,\qquad
                  u+v\le 2/(1+\sqrt2)<0.84 .
$$
取上段的 $s$。令 $T_s(w)=(w-s)(1-sw)$，在单位圆上实部为 $c(1-2sc+s^2)$，括号至少 $1/4$。置
$$
 \begin{aligned}
     F_x(w)&=\frac{u}{P(s)}P(w)+d_x T_s(w),\\
     F_y(w)&=-\frac{v}{P(-s)}P(-w)+d_y T_s(w),
                 \qquad d_x,d_y\in\{1/1000,2/1000\}.
 \end{aligned}
$$
两表的虚部在闭盘都小于 $0.985$，因为 $|T_s|\le9/4$。在 $s$ 处的实值分别为 $u,-v$。在单位圆上，两表实部与 $c$ 同号，绝对值均至少 $|c|/4000$。即使 $u$ 或 $v$ 为零也成立。

取 $\alpha=A/\max(A,B)$，$\lambda=B/\max(A,B)$。还可使
$$
             \alpha\operatorname{Re}F_x-\lambda\operatorname{Re}F_y
$$
在圆周上不恒为零。只须在较大速度的那一张表中选 $d$，两个选项之差是非零函数。该实三角多项式只有有限多个零点。给定 $\delta>0$，去掉包含这些点和 $c=0$ 的若干开弧，总归一化弧长不超过 $\delta$。在剩余闭集上两张表的实部绝对值及上式绝对值都有正下界。

实际使用的格点方向可以在该构形的邻域内。保持两张表减去其在 $s$ 处值的多项式不动，作横移
$$
           x+A(F_x(w)-F_x(s))n,\qquad y+B(F_y(w)-F_y(s))n .
                                                                    \tag{3}
$$
在 $s$ 处恰回原格点。在保留弧上，两点实部的法向位置同号，分别与零至少相隔 $c_\delta A,c_\delta B$，且相互投影至少相隔 $c_\delta\max(A,B)$。这里先对每个闭室构形取邻域，再用紧性取有限覆盖。参数中一并包括归一速度 $\alpha,\lambda$，允许一者趋零。故间隙常数可以统一。在该覆盖以外，按前稿的可分离情形可用单一平面，反射范数直接给 (1)。

## 在整张圆盘上取均值

取 $0<\sigma<1/100$。先如[实小盒的磁腿](rectangle.md#真实小盒的磁腿)将两腿在各自尺度的 $r^{-\sigma}$ 倍内作高阶平均，取阶数 $m$ 使 $m\sigma>10$。在第一轴转移中将两次横移视为独立变量，取速度为 $A,B$。前稿的[第一轴解析带](rectangle.md#第一轴的解析带)给出闭盘邻域上的全纯函数 $\Phi(w)$，对应两次横移参数 $F_x(w)-F_x(s),F_y(w)-F_y(s)$。有
$$
    |\Phi(w)|\lesssim H_*:=r^{3\sigma}\sqrt{a_r a_R},\qquad
    |\Phi(s)-\langle z_x\bar z_y D\rangle|
                      \lesssim r^{-8}\sqrt{a_r a_R}.
$$
在每条保留弧上
$$
                       |\Phi(w)|\lesssim_\delta H_* r^{-5/2}.        \tag{4}
$$
说明如何使用[复时间的换轴](rectangle.md#两条竖线)。原证明在实参数对 $(l,l)$ 周围用新的两段时间，在该实小方块上和第一轴插值比较，然后分别沿两个虚方向延拓。它只用两个实参数邻域内三处的同侧关系、两段实间隙及虚部模小于 $0.99$。对本页每个保留点，取 (3) 中两次横移的实参数对为小方块中心，两数无需相等。间隙和方块大小按上段统一。两独立实格仍是步长 $1/A,1/B$ 或 $\sqrt2/A,\sqrt2/B$，插值比较在代入多项式之前做。余下各步原样给 (4)，其中外磁盒的复时间与实时间之比可以依赖 $\delta$，故所需固定矩阶也可依赖 $\delta$。

在盘内实点 $s$，Poisson 核至多三。对 $\log|\Phi|$ 作次调和估计，坏弧占的调和测度至多 $3\delta$。故
$$
      |\Phi(s)|\lesssim_\delta H_* r^{-(5/2)(1-3\delta)} .
$$
先取 $\delta$ 及 $\sigma$ 使 $3\sigma+15\delta/2<\epsilon$，即得 (1)。这里只取固定阶，未对随 $r$ 增长的复转移角或磁矩阶数要求一致估计。
