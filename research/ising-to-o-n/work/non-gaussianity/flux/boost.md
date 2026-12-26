# 不越过角流的两腿共同推进

**研究推导，待复核。** 三维最近邻零场单位球面，固定有限 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度下的周期热力学极限 $\nu$。取[磁密度](board.md#质量窗) $J_R^{-1/2}X^a$ 的收敛子列，假定极限四点 Wick，分离二点的质量测度为 $\mu$。本页允许 $\mu$ 连续，也允许角流振幅发散。只对**两枚磁腿都在角流同一侧**的三点核作投影。

## 角流单位与结论

用[角流质量表示](../../../../phase-diagram/work/neutrality/edge.md)的 $j_i,K,c,\sigma$，取
$$
 b_R^2=1+R c(1/R),\qquad
          \frac{R}{b_R^2(1+M^2)}\,\sigma(d(M/R))
                            \Longrightarrow \zeta(dM).
$$
这里另用 $b_R$ 指角流单位，$\sigma(d(M/R))$ 是 $m\mapsto Rm$ 的推前，按[紧化谱](profile.md)可在 $[0,\infty]$ 取共同子列。若 $R c(1/R)$ 有界，下文也可直接取 $b_R=1$。写 $d\rho=(1+M^2)d\zeta$ 于有限轴。

以第零轴为时间。记
$$
 \begin{gathered}
   E_p=\sqrt{m^2+|\mathbf p|^2},\qquad
   P=(E_p,-\mathrm i p_1,-\mathrm i p_2),\qquad
   d\gamma(p)=d\mu(m)\frac{d^2\mathbf p}{(2\pi)^2\,2E_p}.
 \end{gathered}
$$
第二腿用 $q,n,Q$。取当前共同子列的一份进一步极限，$\mathcal T_i(x,y)$ 表
$$
          \frac{R^2}{b_R J_R}\,
           \nu\big(j_i(0)X^1_{\lfloor Rx\rfloor}X^2_{\lfloor Ry\rfloor}\big),
                   \qquad x_0,y_0>0,\quad x\ne y .
$$
则存在局部平方可积的向量核 $F$，使
$$
 \mathcal T(x,y)=\int e^{-P\cdot x-Q\cdot y}F(p,q)\,
                                       d\gamma(p)d\gamma(q).         \tag{1}
$$
点积为不取共轭的双线性积。在第零、第一轴上令 $\Lambda_s$ 是快度 $s$ 的推进，即对 $(E_p,p_1)$ 作用对角 $\cosh s$、非对角 $\sinh s$ 的矩阵，$\mathcal R_\theta$ 是同坐标平面的通常旋转，正向从第零轴转向第一轴。于是
$$
 \boxed{\qquad
     F(\Lambda_s p,\Lambda_s q)=\mathcal R_{-\mathrm i s}F(p,q)
                \quad (s\in\mathbb R).
       \qquad}                                                      \tag{2}
$$
同样的等式可用第二轴，均在局部平方平均意义下成立。特别地 $F$ 对切向平面的共同转动连续协变。证明分三步。先用复推进的四分之一周期取得两个方向各自的有限次数，再说明共同转角只有有限个谐波，最后用角流能量把推进次数降到一次。和[单腿推进](../angular/shell.md#只推进第一腿)不同，这里不要求电流夹在两根磁腿中间时的解析界。

## 同侧的壳核

在正时间距离 $t$ 的格点极限，$R^4 K(\lfloor tR\rfloor e_0)/b_R^2$ 的法向与切向分量分别为
$$
 \frac1{2\pi t^3}\int(1+tM)e^{-tM}\,d\rho(M),\qquad
 -\frac1{4\pi t^3}\int(1+tM+t^2M^2)e^{-tM}\,d\rho(M)
$$
由固定谱的位移公式直接得到。这些量都是 $o(t^{-5})$ 于 $t\downarrow0$，因为乘 $t^5$ 后关于 $\zeta$ 的被积式一致有界，有限轴逐点趋零，点 $\infty$ 不参与积分。

在 $x_0,y_0>a>0$ 的点对上沿深度 $a$ 作反射 Cauchy。[两根异色磁腿](spectrum.md#缝流在两粒子上的投影)的极限反射内积正是 $L^2(d\gamma)\otimes L^2(d\gamma)$ 中对应点向量的内积，深度各减 $a$。先取可数稠密点对的共同子列。对趋近同一对不同位置的两组格点，磁词之差的反射平方趋零，由四点的分离收敛即得。因此可取实位置的局部一致极限。乘 $R^2/b_R$ 的角流的反射平方用刚给出的 $2a$ 处读数，故 Riesz 表示给核 $e^{-a(E_p+E_q)}F$。各个 $a$ 可合用一个 $F$，因为任一开盒中的点向量已张成稠密子空间，可用正深度解析性及 Fourier、Laplace 唯一性。令 $a=1/L$ 即得
$$
      \int_{E_p+E_q\le L}|F(p,q)|^2d\gamma(p)d\gamma(q)
                                                 =o(L^5).           \tag{3}
$$
六种带号坐标时间都可用，重叠处的实核相等，且在同时转动两磁点时有立方群的极向量变换律。格边反向时起点移一格，不影响分离极限。

允许在 (1) 中各乘任一有界 Borel 质量函数 $f(m),g(n)$，记新核为 $\mathcal T_{fg}$。在各自的坐标时间表示中乘相同质量函数，不损失重叠处的一致性。确实先对 $\mathcal T$ 在两磁点施加相应的三维 Laplace 多项式，则各自乘的是 $m^2,n^2$ 的多项式。再以[指数重权逼近](charge.md#从角费用到支撑点个数)在 $L^2(e^{-\epsilon m}d\mu)$ 中取极限。每个保持正深度的内区可先固定足够小的 $\epsilon$，用 (3) 及两根壳向量的范数控制。因测试函数本身有界，各方向在复管域
$$
         d=\min\{\Re x_0-|\Im\mathbf x|,
                        \Re y_0-|\Im\mathbf y|\}>0
$$
中的绝对值及至二阶导数都至多为 $C(1+d^{-A})$，$A$ 为统一常数。这里仅需 $\int(1+m^2)^{-1}d\mu<\infty$。管域的两两交叠是凸的，可用实开集上的相等作同一化。

## 同时置零一个切坐标

取 $u,w>0$ 和 $r,t\in\mathbb R$。令
$$
 \begin{gathered}
 x(z)=(u\cosh z,-\mathrm i u\sinh z,r),\qquad
 y(z)=(w\cosh z,-\mathrm i w\sinh z,t),\\
 D(z)=\mathrm i\sinh z\,\partial_0+\cosh z\,\partial_1,\\
 h(z)=D_x(z)^\alpha D_y(z)^\beta\mathcal T_{fg}(x(z),y(z)),
                                      \qquad \alpha,\beta\in\{0,1\}.
 \end{gathered}
$$
只对 $\mathcal T_{fg}$ 的点变量求偏导，随后代入位置。$\cos(\Im z)$ 或 $\sin(\Im z)$ 的绝对值至少为 $1/\sqrt2$，取相应的带号坐标为时间，管域余量至少是 $\min(u,w)e^{-|\Re z|}/\sqrt2$。两根腿总能用同一时间方向。于是 $h$ 整且 $2\pi\mathrm i$ 周期，增长至多 $C_{u,w,f,g}\exp(A'|\Re z|)$，$A'$ 与所有选择无关。在 $e^z$ 上展开 Laurent 级数，并用立方群的四分之一转动，得到
$$
      h(z)=\sum_{|j|\le D} h_j e^{jz},\qquad
                \mathcal R_{\pi/2}h_j=\mathrm i^j h_j               \tag{4}
$$
对某个固定整数 $D$。这里两枚方向导数在 $z+\mathrm i\pi/2$ 也恰好转过 $\pi/2$。

实 $z=s$ 时对两个壳同时换元，得
$$
 h(s)=\int e^{-uE_p-wE_q+\mathrm i(rp_2+tq_2)}
       (\mathrm i p_1)^\alpha(\mathrm i q_1)^\beta
       f(m)g(n)F(\Lambda_s p,\Lambda_s q)\,d\gamma(p)d\gamma(q).
$$
故 (4) 也对 $F(\Lambda_s p,\Lambda_s q)$ 本身成立。详言之，先在 $2D+1$ 个固定快度插值，(4) 中的每条线性关系化为上式变换为零。独立改变 $f,g,u,w,r,t$ 可取回质量、两个能量及两枚第二切动量的联合测度。余下只有 $p_1,q_1$ 的符号，四种 $(\alpha,\beta)$ 恰可分别取回四项，零坐标可略去。只用未微分的点对会漏掉这些符号。变换的唯一性可以先乘固定正深度指数把测度变成有限，再用 Fourier、Laplace 唯一性。所得等式在局部平方平均下对每个 $s$ 成立，推进是强连续的，故也可对分布求导。

## 两个推进限制共同转角

以下给出所需的有限维论证。令 $X,Y$ 是两种共同推进的无穷小作用，$Z=[X,Y]$ 为带号的切平面转动，$[X,Z],[Y,Z]$ 属于 $X,Y$ 的线性张成。这些关系可直接从壳上的 $E_p\partial_{p_i}+E_q\partial_{q_i}$ 计算。对 $F$ 的任一分量 $v$，两次应用上一节给
$$
                P(X)v=P(Y)v=0,\qquad P(a)=\prod_{j=-D}^D(a-j).
$$
取壳上分布的循环空间，由 $X,Y,Z$ 的所有字作用于 $v$ 张成。零质量壳略去顶点。亦可先将两个质量限制在任一有界段上，对壳动量作弱微分。

给 $X,Y$ 权一，给 $Z$ 权二，按字的总权过滤该空间。在相继商空间的直和上，首阶作用 $x,y,z$ 满足
$$
       [x,y]=z,\qquad[x,z]=[y,z]=0,\qquad
       x^a v_0=y^a v_0=0,\qquad a=2D+1 ,
$$
$v_0$ 为初始向量的像。该分次空间由有限个
$x^i y^j v_0,\ 0\le i,j<a$
在 $\mathbb C[z]$ 上生成。先换序使 $y$ 在最右边，$j\ge a$ 即消失。若 $i\ge a$，将所有 $x$ 换到最右边，主项消失，交换子项少两个 $x,y$ 字母，归纳即可。现在扩标量到有理函数域 $\mathbb C(z)$，若维数为正，取 $[x,y]=zI$ 的迹矛盾。故每个生成元都被某个非零的 $z$ 多项式消去。分次空间于是也是复数域上有限维的，原循环空间同样有限维。这个论证可直接用于以这两个多项式为关系的抽象循环模，所以维数上界统一。

在该有限维空间上，沿切向转角的平移与 $Z$ 的矩阵指数相同。对分布测试求导即得常系数微分方程。由周期性，实际转角作用只含有限个整数谐波。特别有数值常数 $C$ 使
$$
       |F(p,q)|^2\le C\int_0^{2\pi}
        |F(R_\theta p,R_\theta q)|^2\,\frac{d\theta}{2\pi}           \tag{5}
$$
几乎处处成立，$R_\theta$ 只转两个切坐标。这里只需谐波个数有界，对有限 Fourier 和用 Cauchy 即可。

## 一次的增长上限

在 $F(\Lambda_s p,\Lambda_s q)$ 的 Laurent 和中若最高非零次数 $j\ge2$，可取一个有界壳片 $D_0$，其上 $E_p+p_1$ 有正下界，且该系数有正的平方积分。由有限和，$s\to+\infty$ 时在 $\Lambda_s D_0$ 上 $|F|^2$ 的积分至少为 $c e^{2js}$。在此壳片上 $E_p+E_q\le C e^s$，第一根腿的切动量与正第一轴夹角为 $O(e^{-s})$，因为 $p_2$ 有界而推进后的 $p_1\gtrsim e^s$。故固定任何目标点，$R_\theta\Lambda_s D_0$ 覆盖它的角度长度至多 $C e^{-s}$。对壳片积分用 (5) 再换元，得
$$
                c e^{2js}\le C e^{-s}
                   \int_{E_p+E_q\le C e^s}|F|^2d\gamma(p)d\gamma(q)
                             =o(e^{4s}),
$$
矛盾。负次数用反方向的推进，另一推进也一样。

只剩 $j=-1,0,1$。由 (4)，三个系数分别在四分之一转角的三个不同特征空间。在这些空间上 $\mathcal R_{-\mathrm i s}$ 的特征值恰好是 $e^{js}$，即得 (2)。再对两个推进作交换子即得全部切向转动协变。

本页保留的是共同作用。沿单条腿的推进仍容许依赖两粒子相对能量，见[轨道上的标量函数](orbit.md)。
