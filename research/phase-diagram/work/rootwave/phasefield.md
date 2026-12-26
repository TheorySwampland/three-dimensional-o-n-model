# 任意场腿相位的实角和虚角界

研究推导，待复核。取任意有限零场铁磁球面图，固定 $N\ge2$，给各点加非负实场 $u_i X_i$，允许各点强度不同。将每条场腿的相位独立设置，记
$$
 \begin{aligned}
     Z(\theta)&=\left\langle
          e^{\sum_i u_i(\cos\theta_i X_i+\sin\theta_i Y_i)}
                           \right\rangle_0,\qquad
     T_{ij}=\langle Y_iY_j\rangle_{u X},\\
     W_{ij}&=u_i u_j T_{ij},\qquad
     Q(a)=\tfrac12\sum_{i,j}W_{ij}(a_i-a_j)^2 .
 \end{aligned}
$$
$X,Y$ 为正交的自旋分量。同一点允许重复场腿，这时下标表示腿，$T$ 按腿所在的点读。若有额外实场，须始终垂直于这两根轴。

## 结论

对任意实表 $a$，
$$
 \boxed{\begin{aligned}
     \tfrac12\sum_{i,j} W_{ij}[1-\cos(a_i-a_j)]
         &\le-\log\frac{Z(a)}{Z(0)}
                  \le \tfrac12 Q(a),\\
      \tfrac12 Q(a)&\le\log\frac{Z(-\mathrm i a)}{Z(0)}
             \le\tfrac12\sum_{i,j}W_{ij}[\cosh(a_i-a_j)-1].
 \end{aligned}}                                                      \tag{1}
$$
这包括[圆周模型的任意纯虚场表](../../../ising-to-o-n/work/lee/screen.md#任意源的不等式)，并对所有有限分量数使用原图的真实横向核。虚角式的应用见[联合压强](ramp.md)。这里仅转动场腿，不要求内部键上不成梯度的相位满足同一上界。

中间两项的比较已有[整数电流的共同无向图 (3)](../../../ising-to-o-n/work/continuity/cumulant.md#四阶张量)。给定所有平面外坐标，在条件圆周上应用该式，再以零角真实场律平均，使用 Jensen。每个条件律的相位一阶导数均为零，故二阶型直接平均，极限值由 Ward 公式为 $Q$。下面证明两侧的比较。

## 三个实方向

设 $P$ 为次数 $d$ 的实齐次稳定多项式，系数非负，$\mathbf1$ 为全一列，置
$$
               C_{ij}=-\partial_i\partial_j\log P(\mathbf1).
$$
则 $C$ 逐项非负且 $\sum_{ij} C_{ij}=d$。后式由齐次性，对角符号用单变量实根，异点符号用 Rayleigh 性。对任意正实列 $v,w$ 和复列 $z$，
$$
 \begin{aligned}
   \log\frac{P(v)P(w)}{P(\mathbf1)^2}
                         &\le v^{\mathsf T}Cw-d ,\\
     2\log\frac{|P(z)|}{P(\mathbf1)}
                         &\le z^*Cz-d .
 \end{aligned}                                                       \tag{2}
$$
第二行在零值时左侧取负无穷。

取 $\mathbf1,v,w$ 三个方向，限制齐次式后沿 $\mathbf1$ 双曲。由 [Lewis、Parrilo 与 Ramana 的三元行列式定理](https://arxiv.org/abs/math/0304104)，
$$
    P(t\mathbf1+xv+yw)/P(\mathbf1)=\det(tI+xV+yW)
$$
其中 $V,W$ 实对称，沿正列取值时正定。对两方向在 $\mathbf1$ 处作混合微分得 $v^{\mathsf T}Cw=\operatorname{Tr}(V W)$。因此第一行是 $\log\det(V W)\le\operatorname{Tr}(V W)-d$，用 $V^{1/2} W V^{1/2}$ 即可。第二行改取 $v,w$ 为 $z$ 的实、虚部，仍有同一表示，不用 $V,W$ 的定号。对 $(V+\mathrm iW)^*(V+\mathrm iW)$ 用该迹不等式，得第二行。

## 两类腿的反演

用[两荷源的多项式逼近](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)，先设 $u_i>0$。写 $\zeta_i=X_i+\mathrm iY_i$，两表的作用为 $p_i\zeta_i+q_i\bar\zeta_i$。设某个逼近为 $F(p,q)$，取各腿第二类的次数上界 $d_i$。按[反演后的实稳定性](../pressure/phase.md#两类荷源)，
$$
     P(x,y)=\prod_i y_i^{d_i}\,
               F((u_i x_i/2)_i,(u_i/(2 y_i))_i)
$$
满足 (2) 的条件。若有额外平面外实场，给定外坐标后角图的展开仍非负，稳定逼近使用同一平面外实场。对重复场腿在未反演前将各腿源加到其顶点即可。

在 (2) 首行取 $v_{x_i}=v_{y_i}=e^{a_i}$，$w_{x_i}=w_{y_i}=e^{-a_i}$。两份单项式因子相消，两个配分极限相同，给出 (1) 的虚角上界。在第二行取 $z_{x_i}=z_{y_i}=e^{\mathrm i a_i}$，单项式模为一，得到实角下界。具体地，右端分别为
$$
       \sum_{i,j}\sum_{\eta,\xi\in\{x,y\}}
          C_{\eta_i,\xi_j}
            \begin{cases}
               \cosh(a_i-a_j)-1,\\
               \cos(a_i-a_j)-1 .
            \end{cases}
$$
$i=j$ 项消失，无须控制次数上界。对 $i\ne j$ 的四项相加恰趋向 $u_i u_j T_{ij}$。直接将同一腿的两个变量一起乘 $e^{t_i}$，不同腿的对数混合导数在极限中为 $-u_i u_j T_{ij}$，见[相位二阶型](../pressure/phase.md#两类荷源)。最后可令部分场强为零。这证明 (1)。
