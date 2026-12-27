# 各点不同方向的极点实场

**研究推导，待复核。** 本页沿用[有号空间窗](../harmonic/window.md#结论)的三维最近邻零场球面、固定有限 $N\ge3$、偶周期磁化率端点先取周期热力学极限、W 及可积二荷纪录。这里不把磁窗限制在同一根色轴。先逐色加入真实外场，始终留一根空轴，最后才把磁腿拆开。

## 结论

记 $Y$ 为主特征值单位的全格点实磁列，$K$ 为单色协方差，$K v=v>0$，$\|v\|=1$。全色协方差写 $A=K\otimes I_N$。使用
$$
   \eta^4=1-\tfrac13\mathbb E (v^\top Y^1)^4,\qquad
   d\mu_i=v_i^2,\qquad k_{ij}=K_{ij}/(v_i v_j).
$$
下文 $\eta\to0$，只用 $\|k\|_{L^q(\mu^2)}\le C$ 对某个 $q>2$ 成立。这由[主窗的平方可积性](../harmonic/strong.md#主磁窗及一条新桥)给出。允许在这样的有限图列上直接使用。所有张量范数按计数。

固定一根空轴，其余各轴分别取 $v_i/2\le f_i^a\le 2v_i$，设
$$
             h=\sum_a t_a f^a\otimes e_a,\qquad |t_a|\le c/\eta .
$$
用实权 $\exp(h^\top Y)$ 归一倾斜，记均值 $m(h)$、协方差 $\Sigma(h)$。存在 $c,a_0>0$，使
$$
   \boxed{\quad
      \|m(h)-Ah\|_2+\|\Sigma(h)-A\|_{\rm HS}
                             \lesssim\eta^{a_0}.
   \quad}                                                          \tag{1}
$$
常数一致。所需场段是原点两侧足够小但固定的极点单位。均值一项还允许任意复 $h$，只要求 $|h_i|\le c v_i/\eta$，也不要求空轴。在这个复域，直至原点的对数分支存在。

## 单腿的三次项

取[两对变量的正性](../summable/average.md#两对变量的正性)的 $S$，对非负实窗 $u\le C v$ 写 $B_u(i,j)=S(i,j;u,u)$。它对称半正定且逐项非负。由[只用一窗的比较 (1)](../continuation/decay/one.md#两种荷源独立变化)及 $S(u,u;u,u)\lesssim\eta^4$，
$$
    0\le B_u(i,j)\le (Ku)_i(Ku)_j\lesssim v_i v_j,\qquad
    B_u(x,x)\lesssim\eta^2 K(x,x)\quad(x\ge0),\qquad
    B_u(v,v)\lesssim\eta^4 .
$$
第一行的逐项上界用平面荷矩非负。于是[大矩阵元的行集合](../harmonic/strong.md#大矩阵元的行集合)给某个 $b>0$ 使
$$
        \|B_u\|_{\rm HS}\lesssim\eta^{2+b},
     \qquad \|B_u v\|_2^2\le\|B_u\|_{\rm op}B_u(v,v)
                                    \lesssim\eta^{6+b}.            \tag{2}
$$
这里不需要 $u$ 是主窗，下文还会给带误差的版本。

任意三根窗逐点模至多 $Cv_i$，将四阶累积量的第一腿留作位置和颜色自由的列。该列的二范数至多 $C\eta^{3+b/2}$，每处模至多 $C v_i$。确实由球面配对和该页关于 $S$ 的恒等式，只须估计 $S(i,f;g,h)$。在后一对把 $g,h$ 分成正负再极化成 $u,u$，有 $|S(i,f;u,u)|\le C(B_u v)_i$。这证明两项估计。

## 同一根场的全部次数

任选第一轴作时间方向，令 $U=(-\mathrm iY^1,Y^\perp)$。先用 $F$ 为逐点实闭锥方向，$F_i^1\ge |F_i^\perp|$，$|F_i|\le C v_i$，置 $X=F^\top U$。再在一处用实闭锥方向读 $Z_i$，该方向的模至多二。记
$$
    P(s)=\mathbb E e^{sX},\qquad M_i(s)=\mathbb E[Z_i e^{sX}]/P(s).
$$
[实图锥逼近](../../continuity/cone-source.md#实铁磁图)给分母的实根逼近。逼近式的根倒数四次和趋于 $-\kappa_4(X)/6\lesssim\eta^4$。故在充分小的固定 $c_1>0$ 下，最终都在 $|s|\le c_1/\eta$ 无根。逼近中取新增方向的一次对数导数，在上半平面虚部非正。它是实有理函数，故实极点为单极，留数非负，多项式部分至多一次且斜率非正。由原点的一次或三次系数控制所有奇次系数，再过紧一致极限，
$$
 \begin{aligned}
  |[s^{2l+1}]M_i|
    &\le (C\eta)^{2l}|[s]M_i| &&(l\ge0),\\
  |[s^{2l+1}]M_i|
    &\le (C\eta)^{2l-2}|[s^3]M_i| &&(l\ge1).
 \end{aligned}                                                       \tag{3}
$$
偶次为零。第一式的末因子至多 $C(Kv)_i=Cv_i$。第二式的末因子有 (2) 后的列界。用有限个闭锥方向拆回任一单点色。

两式的结果可以传到任意复 $F$，只需增加 $C$。具体地，在 $v\otimes e_1$ 上加 $x\,\Re F+y\,\Im F$，$x,y$ 取固定小实区间。这样得到的全部方向都在锥中。第 $d$ 次系数是 $F$ 的 $d$ 次齐次多项式，取 $(x,y)$ 的最高次齐次部分再代入 $(1,\mathrm i)$ 只花 $C^{d+1}$。例如在区间上用两变量 Chebyshev 展开，每个系数由区间上的范数控制，每个次数至多 $d$ 的基多项式的系数和不超过 $C^{d+1}$。这也适用于向量值。以相同办法插值对数配分，或直接用[各阶实读数 (1)](../continuation/response/ising.md#单层与实场)，可知对数的四阶及以上系数至多 $(C\eta)^d$，故在缩小后的圆盘上给出对数分支。

于是对 $|h_i|\le c v_i/\eta$，
$$
   |m_i(h)|\le C v_i/\eta,\qquad
   \|m(h)-Ah\|_2\lesssim\eta^{b/2},\qquad
   |(\Sigma(h)u)_i|\lesssim v_i\quad (|u_j|\le v_j).
                                                                    \tag{4}
$$
第三式在第一式上沿方向 $u$ 用半径 $c/\eta$ 的 Cauchy 公式，先把可用的 $c$ 缩小一半。一样地，对任意四根模至多 $Cv$ 的窗，四阶累积量在这些场下都为 $O(\eta^4)$，由对数减去二次项后的统一界即得。

## 一次只用两条空轴

把实场 $h$ 的分量逐根加入，用各轴反射令 $t_a\ge0$。在加入一根场 $t f$ 以前，该轴和最终保留的空轴尚未使用，二者任一的旧二点记作 $G$。归纳假设 $\|G-K\|_{\rm HS}\lesssim\eta^\sigma$，$\sigma>0$，初次时误差为零。给定这两根轴以外全部坐标时，平面图是铁磁角图，故 $G$ 逐项非负。由 (4)，$Gv\le Cv$。此旧背景的 $d(f)=G(f,f)^2-\mathbb E(Y_f^a)^4/3$ 非负且为 $O(\eta^4)$。

这里两个轴上的[平面荷逼近](../../continuity/cone-source.md#平面荷的逼近系数)允许其余坐标处有任意实场。故[三阶符号](../traceaxis/pole.md#一个带任意纵向背景的三阶符号)的反演、一窗比较和[实场磁核比较 (2)](../harmonic/strong.md#一张有限图上的比较)在这份旧背景上仍成立。具体地，反演后的齐次稳定性和非负系数正是上述逼近的结论，两轴的共同转角仍为对称性，余下只用真实概率的方差非负。因 $f^\top G f\asymp1$，可以先把 $f$ 归一再恢复。写 $B$ 为旧背景以 $f$ 为窗的同号亏损矩阵，$G'$ 为加场后所留轴的二点。于是 $B\succeq0$，且
$$
 \begin{gathered}
     0\le B_{ij}\lesssim v_i v_j,\qquad B(v,v)\lesssim\eta^4,
        \qquad B(x,x)\lesssim\eta^2 G(x,x)\quad(x\ge0),\\
     |(G'-G)(x,x)|\lesssim
              \eta^{-1}\sqrt{B(x,x)G(x,x)}\qquad(x\ge0).
                                                                    \tag{5}
 \end{gathered}
$$
第一行中 $B(v,v)$ 由 $v\le2f$ 及逐项非负给出。若 $d(f)=0$，单窗比较使 $B=0$，后一式同样成立。

为写清误差能随步骤传递，置 $S_{ij}=B_{ij}/(v_i v_j)$，$g_{ij}=G_{ij}/(v_i v_j)$。取 $0<\delta<1$。对 $S>\delta$ 作[逐次取最大行](../harmonic/strong.md#大矩阵元的行集合)，得到不交集合 $T$。写 $E=\bigcup T^2$，$p=\mu^2(E)$。该论证由 Gram 不等式及 (5) 给出
$$
   \mu^2\{S>\delta\}\le2p,\qquad
   p\lesssim\eta^4\delta^{-2},\qquad
   p\lesssim\eta^4\delta^{-4}\int_E g^2\,d\mu^2 .
$$
最后一个积分至多 $C(p^{1-2/q}+\eta^{2\sigma})$。在 $S\le\delta$ 用 $S^2\le\delta S$，在余集用 $S\lesssim1$。取 $\delta=\eta^\epsilon$，$\epsilon>0$ 按 $q,\sigma$ 取得充分小，便有 $\|B\|_{\rm HS}\lesssim\eta^{2+\sigma'}$，其中 $\sigma'>0$。

$G'$ 和 $G$ 都是非负列外积的正积分，因为给定最后空轴的符号以外全部自旋坐标还可作无场 Ising 簇分解。对任一这样的矩阵 $D$ 积分 (5)，
$$
      |\langle G'-G,D\rangle|
             \lesssim\eta^{-1}\sqrt{\langle B,D\rangle\langle G,D\rangle}
             \lesssim\eta^{\sigma'/2}\|D\|_{\rm HS}.
$$
先取 $D=G'$ 得 $\|G'\|_{\rm HS}\lesssim1$，再用 $G',G$ 两式相减，得 $\|G'-G\|_{\rm HS}\lesssim\eta^{\sigma'/4}$。这完成有限次归纳。

## 恢复带场轴及反对称部分

以最后空轴作时间方向，记其二点为 $G_*$，其余颜色在 $i,j$ 两处的协方差块为 $D_{ij}$。由空轴反射，空轴和其余轴间无协方差。此时实场恰是空间坐标的实平移，故实锥稳定性仍成立。取两枚零方向 $-\mathrm i Y^0_i+u\cdot Y^\perp_i$ 和 $-\mathrm iY^0_j+w\cdot Y^\perp_j$，$|u|=|w|=1$，Rayleigh 不等式给 $u^\top D_{ij}w\le (G_*)_{ij}$。亦可取重号位置。因此
$$
  \|D_{ij}-(G_*)_{ij} I\|_{\rm HS}^2
       \le 2(G_*)_{ij}\big((N-1)(G_*)_{ij}-\operatorname{tr}D_{ij}\big).
$$
将括号内的非负项除以 $v_i v_j$ 得 $p_{ij}$，记 $g_*=(G_*)_{ij}/(v_i v_j)$。有 $p\le C g_*$，而 $\int p\,d\mu^2\lesssim\eta^2$，后者由对数配分减去二次项后沿各色 $v$ 求二阶导得到。于是
$$
 \begin{aligned}
  \int g_* p\,d\mu^2
        &\le \|g_*-k\|_2\|p\|_2+\|k\|_q\|p\|_{q/(q-1)}
          \lesssim \eta^{a_1}
 \end{aligned}
$$
对某个 $a_1>0$，末项在 $L^1,L^2$ 之间插值。结合空轴归纳及 (4) 即得 (1)。这一步允许 $D_{ij}$ 在颜色上不对称。
