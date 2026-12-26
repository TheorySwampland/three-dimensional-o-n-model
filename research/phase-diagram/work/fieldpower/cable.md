# 球面热核边上的端点移动与两条出线

研究推导，待复核。本页为[被动角的球谐判据](criterion.md#额外的球谐条件)发展一种微分方法。只读一对端点，不要求所有次数的球谐都对数凸。以下 $d\ge3$ 是角图的维数，写
$$
        l=d-1,\qquad r=\frac{2d}{l},\qquad
        P(T)=\frac{d T^2-1}{l}.
$$
采用单位球面热半群 $e^{t\Delta}$，一次、二次球谐的衰减率分别为 $l,2d$。

取有限连通无自环图，边权为球面热核 $k_t(s,s')$，时间 $t>0$ 可逐边不同。把每条边看成长 $t$ 的线段，内部任一点都可以按半群律插入一个自旋。固定端点 $y$，移动另一端 $x$，置
$$
             T=s_x\cdot s_y,\qquad g=\langle T\rangle,\qquad
            q=\langle P(T)\rangle,\qquad
                  F=\log q-r\log g .
$$
普通指数键可以按正混合回到此类图。确实取生成元 $\Delta_{\mathbb R^d}$ 的布朗运动，从球面一点出发，时间 $1/(2J)$ 处条件于半径一，则终角密度正比于 $e^{J T}$。在极坐标中，生成元为 $\partial_R^2+(d-1)R^{-1}\partial_R+R^{-2}\Delta$。先取径向扩散，再取独立球面布朗运动并以 $\int R^{-2}dt$ 为时间，就给出这一生成元，可先在截去零点的环带中计算再取极限。径向过程不碰零点，例如用 $R^{2-d}$ 的停时公式。条件于终半径一时可用从单位向量到给定球面终点的欧氏布朗桥再混合终点，前半段和反向前半段分别对布朗运动绝对连续，故仍不碰零。由极坐标的径向转移密度，径向桥的有限维分布由条件于正终半径的连续密度比给出。等价地可先条件于终半径在一附近的小区间，再利用布朗桥的连续平移和不碰零取极限。因而所需指数核是热核的正混合。在每条边分别取混合，再按各自配分乘回并归一，若热核图有 $q\ge c g^p$，$p\ge1$，由 Jensen 传给普通图。

反过来，任一固定正时间的热核可以用 $n$ 段强度 $n/(2t)$ 的归一指数链逼近，任意固定阶导数也收敛。确实 $j$ 次本征值的一步渐近见[球谐特征值的链极限](../inequality/casimir.md#图的生成及其限制)，且链的 $j$ 次值由一次值的 $j$ 次幂控制。对角核及导数可用球谐维数的多项式界和归一带状谐波的 Markov 导数界。这一逼近允许带两种核的混合图。说明 $g>0$。非负指数图上的[单端响应比 (1)](../inequality/ratio.md#有限图)在一个顶点定向时给 $G_{ij}\ge G_{ia}G_{aj}$。在任一给定热核边上，去掉本边后的两端角核随内积不减，因为指数图两端核在 $-1$ 有非负幂级数，链极限保持此序。因此每条边上的 $g$ 至少为孤立边的 $e^{-lt}$，再沿路应用上述三角乘积。$q\ge g^4$ 由[任意图四次幂下界](../inequality/harmonic.md#结论)取极限。

## 顶点与边内的一阶式

在任一点 $x\ne y$，对其相接的每条边 $e$ 记
$$
    U=\nabla_x T,\quad L_e=\nabla_x\log k_e,\quad
       M_e=\langle U\cdot L_e\rangle,\qquad
       Q_e=\langle T\,U\cdot L_e\rangle.
$$
在边内只需两段。所有这些数都非负，且
$$
      \sum_e M_e=l g,\qquad \sum_e Q_e=l q.
                                                                    \tag{1}
$$
两项求和式是对 $T$ 和 $T^2/2$ 用球面分部。非负性可先把各边换成指数链，钉 $s_x$ 为纵向，$L_e$ 成为第一步强度乘另一端的横向分量。$T$ 是 $s_y$ 的纵向分量。其它顶点上的实场均沿纵向且非负，实配对给出符号。还原各边核后，再按一阶导数收敛取极限。

将测试端从 $x$ 沿 $e$ 走出的右导数为
$$
                 g'_e=-l g+2M_e,\qquad q'_e=-2d q+2rQ_e .
                                                                    \tag{2}
$$
确实被移动的读数 $f$ 在原点的导数为
$k_e^{-1}[\Delta_x(f k_e)-f\Delta_x k_e]$，其中 $s_y$ 固定。故 $F$ 连续并满足
$$
                        \sum_{e\ni x} F'_e=0 .
                                                                    \tag{3}
$$
这一步用的是 $r=2d/l$。在边内驻点 $F'=0$ 处，两段 $A,B$ 的份额相同，即
$$
                z_e:=\frac{M_e}{l g}=\frac{Q_e}{l q},\qquad
                             z_A+z_B=1 .
                                                                    \tag{4}
$$
顶点处若 $F$ 为局部最小，(3) 也使每个方向的份额相同。

## 两枚横荷的矩阵

令 $\Pi$ 为切空间恒等阵，
$$
   S= U U^\mathsf T-\frac{1-T^2}{l}\Pi,\qquad
   D_{ef}=\frac{l}{l-1}
       \begin{cases}
          \langle L_e^\mathsf T S L_f\rangle,&e\ne f,\\
          \langle S:(\nabla_x^2 k_e)/k_e\rangle,& e=f .
       \end{cases}
$$
$:$ 是逐项内积。则 $D$ 逐项非负，有
$$
     \boxed{\qquad
        D\mathbf1=(l+2)Q,\qquad
          D\preceq \frac{l+2}{l q}\,Q Q^\mathsf T .
              \qquad}                                               \tag{5}
$$
特别在边内任何位置均有
$$
           D_{AB}\ge \frac{l+2}{l q}Q_A Q_B .
                                                                    \tag{6}
$$
行和来自 $\operatorname{div}_x S=-(l-1)(l+2)T U/l$，这用 $\nabla_x^2 T=-T\Pi$。对 $S L_e$ 与全部核的乘积取散度即得。第二式的矩阵序在 $2\times2$ 情形，因减后的行和为零，给出 (6)。

证明矩阵序时先用逐边的指数链逼近。将 $s_x$ 钉在纵向，取两根正交横轴，令 $w_j$ 是 $s_j$ 在这两根轴上的复坐标，$W_e=J_e w_{j_e}$ 为该臂第一步强度乘第一点的复坐标。则在这张图上
$$
                  D_{ef}=\frac{l(l+2)}8
                       \langle W_e W_f\bar w_y^2\rangle .
                                                                    \tag{7}
$$
在对角项上，指数核二阶导数中多出的度量项被 $S$ 消掉。对 (7)，将两横轴在 $l$ 维切空间作共同旋转平均。若 $v$ 是两根轴合成的复向量，$\mathbb E(v_iv_j\bar v_k\bar v_m)$ 是对称去迹投影的 $8/((l-1)(l+2))$ 倍，因其迹为 $|v|^4=4$，投影维数为 $(l-1)(l+2)/2$。也可直接用二阶与四阶的均匀球面矩得到这个张量。于是得到 (7)。实配对给各项非负。

在钉住 $s_x$ 的图上，纵向实场垂直于所取荷平面，[两荷源无零性 (3)](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)允许这一背景。先对 $\bar w_y$ 的源求二阶偏导，再令所有负荷源为零，所得正荷源多项式由总次数平衡正好是二次齐次式，且仍在右半平面无零或恒零。取各个正荷源为各臂源按 $J_e$ 相加的形式，就得到 (7) 对应的二次型，因行和不为零而非零。对任意实列 $v$，$(v+s\mathbf1)^\mathsf T D(v+s\mathbf1)$ 的两个零点均为实数，由齐次性和半平面无零性即知。因此
$$
      (v^\mathsf T Dv)(\mathbf1^\mathsf T D\mathbf1)
                            \le(v^\mathsf T D\mathbf1)^2 .
$$
把同一臂上的两次微分都先放在第一段，再积掉链内点，得到该臂总核的二阶导数。于是按二阶导数收敛传到热核图，证明 (5)。

## 边内二阶式

令 $R=L_A\cdot L_B$，在边内按长度坐标作普通微分，另用 $\mathcal T=\partial_{t_A}+\partial_{t_B}$ 表示保留 $x$ 的位置标签，**同时增加**两个臂长的导数。置
$$
       E_{AB}=D_{AB}-\frac{l+2}{l q}Q_A Q_B\ge0 .
$$
在边内驻点 $F'=0$ 有精确式
$$
   \boxed{\quad
    \frac{F''}{4r}+\frac12\mathcal T F
      =(l+2)z_A z_B
          +(r-1)\frac{\operatorname{Cov}(T,R)}g
                       -\frac{l-1}{l q}E_{AB}.
             \quad}                                                  \tag{8}
$$
在边内移动端点使一段增长、另一段缩短，配分不动。两次微分时将 $s_y$ 固定，对任何测试 $f=f(T)$ 得
$$
   \frac{d^2}{ds^2}\langle f\rangle
          =\left\langle\Delta_x^2 f-
                  4\nabla_x^2 f(L_A,L_B)\right\rangle .
$$
确实，令 $a,b$ 是两边核，只需对 $\int f[(\Delta^2 a)b-2(\Delta a)(\Delta b)+a\Delta^2 b]$ 分部。先把两端写为 $\int(\Delta a)[b\Delta f+2\nabla b\cdot\nabla f]$ 与交换式，再对 $\Delta a,\Delta b$ 各作一次分部，含两核的二阶导数合计为 $-2\nabla(\nabla a\cdot\nabla b)\cdot\nabla f$，与前面的项相消，留下所给公式。因此
$$
 \begin{aligned}
       g''&=l^2g+4\langle T R\rangle,\\
       q''&=(2d)^2q+4r\left[\langle P(T)R\rangle
                                              -\frac{l-1}l D_{AB}\right].
 \end{aligned}
$$
另一方面，$\Delta(ab)=a\Delta b+b\Delta a+2\nabla a\cdot\nabla b$ 给出
$$
    \frac12\mathcal T F
         =-\frac{\operatorname{Cov}(P(T),R)}q
                       +r\frac{\operatorname{Cov}(T,R)}g .
$$
在 $F''$ 中用 $q'/q=r g'/g$ 和 $g'/g=\pm l(z_A-z_B)$，展开后减去 (6) 的下界，恰得 (8)。

若取指数链逼近，$\operatorname{Cov}(T,R)/l$ 正是钉住 $s_x$ 后两臂首点的一个横向二点乘两条首键强度，再对 $y$ 处纵场微分。尚缺对这一项与 $E_{AB}$ 的联合比较。在 (8) 中只用 $E_{AB}\ge0$，要让右侧非正，仍需 $\operatorname{Cov}(T,R)\le-l g z_A z_B$。即使证明边内某一类驻点不出现，还须处理端点在分支顶点的极小以及变动边长的极限。这里没有将局部二阶式当作全图球谐下界。
