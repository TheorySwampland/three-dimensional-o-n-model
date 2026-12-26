# 正场增隙控制全格单磁的原格层原子

**条件定理，研究推导待复核。** 接[无柱条件的可见质量等号](cavity.md)。在三维最近邻自由 XY，另有临界标准柱曲率一致有界。设
$$
   0<c_0\le Rm_{\rm ax}(b)\le C_0,\qquad
    h=H/(R^3v_R),\quad v_R^2=R^{-3}\sum_{Q_R}G_{\beta_\chi},
     \qquad 0<H\le H_0 .
$$
写 $m=m_{\rm ax}(b)$，$m_T=m_T(b,h)$ 为齐次正场中的横向质量。令 $\eta=\min(1,R(m_T-m))$。只要 $\eta>0$，即有
$$
           \boxed{\qquad
      \frac{a(b)}{R^2v_R^2}\ \ge\
             c\exp\left\{-\frac C\eta\log\frac2\eta\right\}.
             \qquad}                                                 \tag{1}
$$
常数只依赖 $c_0,C_0,H_0$ 和柱上盖。这里 $a(b)$ 是[先在原格送距离所得的层原子](../mass/inversion.md#整层谱的原子)。特别若某固定 $H$ 有 $\liminf R(m_T-m)>0$，则 $a(b)\asymp R^2v_R^2$ 且 $\chi(b)\asymp X_R$，无需假设一荷粒子壳有隙、磁点的尺度律、单流投影或[有限自由环压强](wall.md)。在 $Rm\to\mu>0$ 时原子留在可见谱底 $\mu$。这里尚未证明某个固定 $H$ 一定给出正的缩放增量。

证明用一枚零场接线块，先令它与有限片角表之间隔着一段齐次正场。只在估计两者的预测内积时，把片外的正场延到无穷，用两座大去场盒消去归一化的体积费用。真实磁腿仍只经过紧支正场。把这两份图分开可以对远腿作整个横截面的求和。

## 一个自由角

记 $A=Q_R$，$M_D(y)=E_0[X_y\mid +_D]$，$X=\cos\theta$，$Y=\sin\theta$，$0$ 表示全格零场。用 $\tau(D,F)$ 表把两组分别接为自由角后的点积。对位移 $x$，有
$$
 \begin{aligned}
    \tau(A,x+A)&\le C e^{-m|x|_\infty}
                             &&(|x|_\infty\ge 20R),\\
    M_A(x)&\le C v_R e^{-m|x|_\infty}
                             &&(|x|_\infty\ge 20R).                 \tag{2}
 \end{aligned}
$$
首式用[两处局部钉扎密度与转移隙](../thermal/strip.md#两个小接线块穿过自由柱)于一根实现最大距离的轴，全格的有限时间损失 $O(Rm)$ 已计入常数。第二式对 $A$ 使用同一密度，另一端单磁先传播 $R$ 步，其反射范数 $\sqrt{G_b(2Re_1)}\le C v_R$。中心化或取一荷谐波再跨过余下的距离即可。

给 $A$ 加一枚角 $\alpha$，用强度 $u$ 连到 $A$ 全体点。记这张增广图的读数为上标 $u$，纵场表 $w\ge0$ 不直接加在 $\alpha$。最后取 $u\to\infty$。对 $i,y$ 在 $A$ 外，零场有
$$
       E_0^u[s_i\cdot s_y]\le G_b(i-y)+M_A(i) M_A(y).
$$
先给 $A$ 的全部角，用[任意外角的全正比较与两枚明腿 (1)](../../../ising-to-o-n/work/xy-cft/separated/outer.md#首次到达共同外点)。在删去 $A$ 后，内图自由二点可补边至 $G_b$。再由 Ginibre、[纵向截断与横向核](../../../ising-to-o-n/work/lee/response.md#正场与分离源)，
$$
 \begin{aligned}
   E^u_0[s_\alpha\cdot s_y]
     &\le E_w^u X_y+2K_w^u(\alpha,y)\\
     &\le \tfrac12\sum_i w_i G_b(i-y)
            +\tfrac12 M_A(y)\sum_i w_i M_A(i)+2K_w^u(\alpha,y),
         \qquad K_w^u(\alpha,y)=E_w^u[Y_\alpha Y_y].                 \tag{3}
 \end{aligned}
$$
取 $w$ 支撑不碰 $A$。第二行用 $E_w^u X_y=(K_w^u w)_y$ 和 $K_w^u\le K_0^u$。

## 有限场和被命中的片

取充分大固定整数 $a_0\ge32$，$l=a_0R$。取待选整数 $D\ge a_0$，$d=DR$，$T=l+d$，$W=1024T$。时间用第一轴，记
$$
       w_i=h\,\mathbf1_{\{l<i_1<T,\ |i_\perp|_\infty\le W\}},
               \qquad P=\{T\}\times[-4T,4T]^2 .
$$
由 (2)，$\sum_i w_i M_A(i)\le C H_0\sum_{k\ge a_0}(k+1)^2e^{-c_0 k}$，选 $a_0$ 使它至多 $1/4$。

用时间 $T$ 的其余小方片 $P_j$ 补足平面，各片包含于 $x_j+A$，$x_j=(T,z_j)$，$|z_j|_\infty\ge4T$，每一横向边长 $R$ 的盒内中心数有界。对 $y=(n,z)$，$n>T+10R$，横向实色路从 $\alpha$ 出发必经该面。由[空轴预测 (1)](../../../ising-to-o-n/work/continuity/predict-ward.md#一任意共同的观测集)，
$$
 \begin{split}
 K_w^u(\alpha,y)
   \le{}& B(P)\,M_{S}(y)\\
       &+\sum_j \tau(A,x_j+A)
              \big[M_A(y)+M_{x_j+A}(y)\big],                        \tag{4}\\
 B(P)={}&\sup_{|F(P)|\le1}|E_w^u[Y_\alpha F(P)]|,
                  \qquad S=A\cup P\cup\operatorname{supp}w .
 \end{split}
$$
确实，命中 $P$ 的路权至多为两端给出 $P$ 的预测内积。远腿预测的模至多 $M_S(y)$，因为可再给出 $A$ 及全部场点，剩下的外图零场，逐个角表用全正上盖。近腿预测一阶范数恰是 $B(P)$。

命中其它片的路权先[逐路撤场](../../../ising-to-o-n/work/xy-cft/arm/vacuum.md#记号与抽路)，再用同一命中界。近腿在 $P_j$ 全正时的读数至多为 $\tau(A,x_j+A)$，只须增大星边至无穷并扩大 $P_j$。远腿在 $P_j$ 全正时再把 $A$ 钉正，由[硬场次可加](../../../ising-to-o-n/work/lee/response.md#正场与分离源)即得 (4)。这些并集界可先在大自由盒使用，$M$ 和 $\tau$ 直接用增边补至全格。$P$ 固定时 $B(P)$ 在自由耗尽下也收敛，因为给有限角表的角密度及带一枚有界标签的边缘均可由外邻点的连续 Gibbs 核积分，有限表上有一致收敛。

## 两座去场盒

现证一致于 $u$ 的
$$
          B(P)\le C e^{-4mT}+
                   C\exp\{-m_T(d-d_*)\},\qquad
         d_* =2R\left\lceil C_2\log(2+D)\right\rceil ,              \tag{5}
$$
其中 $D$ 充分大，尤其 $d>d_*+4$。把上述 $w$ 在 $Q_W$ 外补成 $h$，记新表为 $\widetilde w$。原图到新图的 $A,P,\alpha$ 记录总变差至多 $C e^{-4mT}$。由[有同向背景的密度增边上界 (2)](../thermal/increment.md#先加正项)，只需在原图无场时估计记录到新增场点的角曲率。把所有记录端扩大至 $Q_{8T}$ 及 $\alpha$，星边变成常数，再把对端扩大到 $\partial Q_{40T}$ 以外，由[远柱 (2)](../thermal/strip.md#较远标准柱)及六面分片有 $C e^{-8mT}$ 上界。比较先取有限图即可。这一步只用了单向的密度上界和两份边缘都是概率。

$\widetilde w$ 是齐次场 $h$ 撤掉以下两盒所得，
$$
      L=[-W,l]\times[-W,W]^2,\qquad
      J=[T,W]\times[-W,W]^2 .
$$
先在没有 $\alpha$ 的齐次 $h$ 全格上令
$$
     U_E=\frac{\exp(-h\sum_{x\in E}X_x)}
                     {E_h\exp(-h\sum_{x\in E}X_x)}
                           \qquad(E=L,J).
$$
对相隔 $q$ 步的两盒（允许其中一盒和自己的时间镜像），由[撤场混合压强 (3)](cavity.md#两座去场盒)
$$
        1\le E_h[U_E U_{E'}]\le
                  \exp\{C H_0^2(W/R)^3 e^{-m q}\}.                  \tag{6}
$$
此式只用盒中点数和零场整层尾，故平移两盒使间距为 $d_*$ 仍适用。选 $C_2$ 充分大使该处上界为固定常数。

记
$$
       V^j=\frac{\int f_j(\alpha)
                \exp\big(u\sum_{i\in A}\cos(\theta_i-\alpha)\big)
                                      \,d\alpha/(2\pi)}
               {E_0\exp(u\sum_{i\in A}X_i)},\qquad
                     f_0=1,\quad f_1=\sin .
$$
有 $|V^1|\le V^0$，且两盒撤场后 $E_{\widetilde w}V^0\ge1$，由增场 Ginibre。因而
$$
      E_{\widetilde w}^u[Y_\alpha F(P)]
                =\frac{E_h[U_L V^1 U_J F(P)]}
                       {E_h[U_L V^0 U_J]},
            \qquad E_h[U_L V^0 U_J]\ge1 .
$$
$F$ 可先投至取负角奇部。$U_L V^1,U_J F(P)$ 都奇，各支在相应端。对两份读数各取自己的镜像，使支撑端面与镜像相隔 $d_*$ 步。反射平方均一致有界。右端直接用 (6) 和 $|F|\le1$。左端在撤场的两盒中，$A$ 及镜像的 $Q_{5R}$ 仍完全无场且互离，故给各自外壳后，$V^0$ 的条件均值至多为常数。确实给外角时固定 $\alpha$ 的插入配分比在全对齐时最大，除以零场均值后由[固定比例钉扎密度](../thermal/strip.md#两个小接线块穿过自由柱)的同一混合压强界控制，有限强度不超过硬端。乘回 (6) 即得。

在这两个正镜距上作反射 Cauchy，把剩余的 $d-d_*$ 步给[齐次正场的奇谱隙](../../../ising-to-o-n/work/xy-cft/pole/field.md#奇局部量的精确谱界)。故分子至多 $C e^{-m_T(d-d_*)}$。加回总变差误差，得到 (5)。没有估计无限截面上齐次零场与正场两份真空向量的重叠。

## 回到真实单磁

令 $u\to\infty$，(3) 左侧成为 $M_A(y)$。以
$$
             Q=\limsup_{n\to\infty}
                    e^{mn}\sum_{z\in\mathbb Z^2} M_A(n,z)
$$
记原格首态的硬端振幅，$cR\sqrt{a(b)}\le Q<\infty$，见[硬端层和](wall.md#原格层原子)。$S$ 能由 $C(1+D)^3$ 份 $A$ 的平移覆盖，所有中心时间在 $[0,T]$。横向求和且乘 $e^{mn}$ 后取上极限，它的 $M_S$ 对应量至多 $C(1+D)^3 e^{mT}Q$。对 (4) 的其余小片，一切 $x_j$ 有相同时间 $T$，横向求和后每个平移读数都一样。另由 (2)
$$
                  \sum_j\tau(A,x_j+A)
                         \le C(1+D)^2 e^{-4mT}.
$$
故 (3)–(5) 给
$$
 \begin{aligned}
 Q\le{}& C H_0(1+D)^3 e^{mT}\,a(b)/v_R + Q/8\\
       &+ C(1+D)^3 e^{mT}
                        \left[e^{-4mT}+e^{-m_T(d-d_*)}\right]Q .
 \end{aligned}
$$
前一行用了 $\lim e^{mn}\sum_zG_b(n-i_1,z)=e^{m i_1}a(b)$。由 $m_T\ge m+\eta/R$，
$$
        mT-m_T(d-d_*)\le C+C\log(2+D)-\eta D .
$$
可取 $D=\lceil C_3\eta^{-1}\log(2/\eta)\rceil$，$C_3$ 充分大，使最后一项至多 $Q/4$。把 $Q$ 的下界代回即得 (1)。
