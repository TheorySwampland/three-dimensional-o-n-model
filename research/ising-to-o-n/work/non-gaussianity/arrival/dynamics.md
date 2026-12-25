# 角电荷的连续时间转移与给定半径的磁场

**研究推导，待复核。** 在强实源下，保持全部平面外自旋坐标不动，只移动电荷表。这个转移的一个读数有 Ornstein–Uhlenbeck 极限。由极限半群可另证[给定半径的横向条件律](../longitudinal/transverse.md#条件配对)在受控窗上的情形。在已有高斯反设下，即使给定每个点的平面半径，垂直于实源的平面磁窗仍渐近服从原来的中心高斯律。平行磁窗则可由这些半径预测。

## 条件极限

采用[两种角源](coherent.md#波函数和电荷律)的三维最近邻、周期磁化率端点、任意固定有限整数 $N\ge3$、W 及[可积二荷牛顿纪录](../plateau/selector.md)。先送偶周期热力学体积，再依纪录送格距，最后 $t\to\infty$。$R$ 的上极限包含前两步。不加其他边。取 $f\ge0$ 光滑紧支，$G(f,f)=1$，$G(x)=1/|x|$。实源自旋概率 $\langle\ \rangle_t$ 的外加因子为 $e^{t(Z_f+Z_f^-)}$。记
$$
    z_i=x_i^1+\mathrm i x_i^2=r_i w_i,\qquad
    y_i=(x_i^3,\ldots,x_i^N),\qquad r_i^2=1-|y_i|^2,\qquad
    Z_g=\sum_i \frac{g(i/R)}{R^3\sqrt{g_R}}z_i,\qquad Z_g^-=\bar Z_g .
$$
以下磁窗 $g$ 是实的。给定 $y$ 后，平面角度服从已知半径 $r$ 的 XY 模型，故相应条件期望只依赖 $r$。对 $g=fh$，$h$ 光滑实值，证明
$$
  \boxed{\quad
     \lim_{t\to\infty}\limsup_R
       \left\|\big\langle e^{Z_g-Z_g^-}\mid y\big\rangle_t
                          -e^{-G(g,g)}\right\|_{L^1(\langle\ \rangle_t)}
                         =0 .
       \quad}                                                       \tag{1}
$$
这包括支于 $\{f>0\}$ 中的任意光滑紧支磁窗。可以同时取任意有限组 $\operatorname{Im} Z_g$ 的任意固定混合矩，条件期望在每个有限阶 $L^l$ 下收敛到协方差 $G/2$ 的实高斯矩。另一方面，记 $\widehat Z_g=Z_g-tG(f,g)$，对任意实光滑紧支 $g$，包括远处磁窗，有
$$
   \limsup_R\left\|\operatorname{Re}\widehat Z_g
       -\big\langle\operatorname{Re}\widehat Z_g\mid y\big\rangle_t
                                      \right\|_{L^l}\le C_{g,l}/t
                                 \qquad(1\le l<\infty,\ t\ge1).       \tag{2}
$$
因此条件化后的两种读数有不同的极限行为。

## 取像及单步

置
$$
      p=G*f,\qquad d\nu=fp\,dx,\qquad
      Ph=\frac{G*(fh)}p,\qquad
      a_h=\int h\,d\nu,\qquad G_{hk}=G(fh,fk)=\langle h,Pk\rangle_\nu.
$$
$P$ 是 $L^2(\nu)$ 上自伴、半正定的 Markov 收缩。确实 $\nu$ 可逆，半正定性由磁协方差得到，且 $p$ 在每个紧集上光滑严格正。后续测试 $h$ 只用其在 $\operatorname{supp} f$ 上的值，$P$ 的任意固定次迭代仍光滑，上确界不增。

固定 $0<a<b<1$，在 $a\le s\le b$ 取
$$
   \Psi_s=\exp\left(\sum_{ij}P_{ij}r_i r_j w_i/w_j
                  +t[(1-s)Z_f+s Z_f^-]\right),\qquad
   C_s(n)=[w^n]\Psi_s,\qquad
   d\mathbb P_s(y,n)= C_s(n)^2\,d\nu_{\rm ext}(y)/Z_t .
$$
$P_{ij}$ 是固定的双向正边分配，和上述算子 $P$ 无关，$\nu_{\rm ext}$ 是[波函数和电荷律](coherent.md#波函数和电荷律)中的平面外权。$C_s(n)$ 在全部整数表上严格正，略去零测集。$\mathbb P_s$ 的 $y$ 边缘与实源自旋律相同。令
$$
 \begin{aligned}
    \mathcal U_s L&=\frac{[w^n](L\Psi_s)}{C_s(n)},&
    b_i&=\frac{r_i f(i/R)}{R^3\sqrt{g_R}},\\
    X_h&=\mathcal U_s \widehat Z_{fh},&
    Y_h&=\mathcal U_s\overline{\widehat Z_{fh}},\\
    A_h&=(Z_{fh}-Z_{fh}^-)/2,&
    B_h&=\mathcal U_s A_h=(X_h-Y_h)/2 .
 \end{aligned}
$$
$B_h$ 为实数，且按[整函数极限 (2)](coherent.md#随机整函数的极限)趋于协方差 $G_{hk}/2$ 的中心实高斯场。该页允许直接使用 $fh$，因为只用每个测试被 $f$ 的常数倍控制，分解成非负测试时可用 $f(\|h\|_\infty\pm h)$。上述结论及下文的单时刻均值估计均对 $s\in[a,b]$ 一致，因可沿任意这样的参数序列取限。

定义单步的有限测度及增量
$$
   dI_s(i,n,y)=b_i C_s(n) C_s(n+e_i)\,d\nu_{\rm ext}(y)/Z_t,\qquad
   \Delta_i B_h=B_h(n+e_i)-B_h(n).
$$
要用的估计为
$$
   \boxed{\quad
       t^{-1}\int |t\Delta_i B_h-Ph(i/R)|^2\,dI_s
                                 \longrightarrow 0 .
      \quad}                                                        \tag{3}
$$
先控制对数导数
$$
    D_h=B_h^2-\mathcal U_s(A_h^2)
        =-\left.\partial_u^2\log\mathcal U_s e^{u A_h}\right|_{u=0}
                 \longrightarrow G_{hh}
$$
于二阶均方。依概率收敛已经由上述整函数极限得到。为证一致可积性，把各点的正源增量和负源的相反增量作为独立变量。按[上下半平面的取系数](coherent.md#二阶核与无零点)，得到实稳定多项式的局部一致极限，故负的对数二阶导数矩阵逐项非负，见[微分界 (4)](../slow/array.md#实稳定多项式的一项微分界)。因此 $|D_h|\le\|h\|_\infty^2 D_1$。固定 $y,n$，将 $C_s(n)$ 的正项展开按总质量归一，记两种源的个数为 $m_+,m_-$。取 $t_+=(1-s)t,\ t_-=st$，则
$$
    4D_1
     =\mathbf E\left(\frac{m_+}{t_+^2}+\frac{m_-}{t_-^2}\right)
           -\operatorname{Var}\left(\frac{m_+}{t_+}-\frac{m_-}{t_-}\right)
     \le\frac{t+X_1}{t_+}+\frac{t+Y_1}{t_-}.
$$
$X_1,Y_1$ 的二阶矩按等距性有界，故得所需二阶均方收敛。

取另一光滑实测试 $k$，写 $dI_{s,k}=k(i/R)dI_s$，$W=Z_{fk}$，$T=W+\bar W$。按[两步的取像恒等式](jump.md#两个取像恒等式)同样展开，此处全部电荷可达，得
$$
 \begin{aligned}
       t^{-1}\int dI_{s,k}&=t^{-1}\langle W\rangle_t
                                       \longrightarrow \int k\,d\nu,\\
       t^{-1}\int t\Delta_i B_h\,dI_{s,k}
                   &=\langle W(\bar A_h-A_h)\rangle_t
                                       \longrightarrow \int kPh\,d\nu,\\
       t^{-1}\int (t\Delta_i B_h)^2\,dI_{s,k}
                   &=t\left[\mathbb E_s B_h^2\mathcal U_s T
                                       -\langle |A_h|^2 T\rangle_t\right].
 \end{aligned}                                                       \tag{4}
$$
前两式只需普通磁场极限。末式中交叉项用 $C_s(n)B_h(n)=[w^n](A_h\Psi_s)$，平方的两项分别将 $W$ 和 $\bar W$ 插入 $\mathcal U_s$ 即得。按 Parseval，末式中两处 $tT$ 可以同时减去任意只依赖 $y$ 的平方可积读数。

现在用[实源预测 (2)](reverse.md#实源预测)。取任意光滑紧支 $v$，有只读 $y$ 的 $H_{R,\epsilon}(v)$ 满足
$$
 \begin{aligned}
     t(\widehat Z_{vp}+\overline{\widehat Z_{vp}})
        &=H_{R,\epsilon}(v)-Q_{v,\epsilon}+o_{R,\epsilon}(1),\\
     Q_{v,\epsilon}&=\int v(x)\left(
            |\widehat Z_{\varphi_{\epsilon,x}}|^2
                            -G(\varphi_{\epsilon,x},\varphi_{\epsilon,x})
                                     \right)dx .
 \end{aligned}                                                       \tag{5}
$$
$\varphi_{\epsilon,x}$ 是实光滑近似单位。这里只用[真实变量乘法](curvature.md#用真实变量乘法)在原始自旋律下的等式，因此无须平滑窗或 $v$ 支在 $\{f>0\}$。确实[横向替代 (5)](../skew/mixing.md#纯平面平方可以在两端同侧换成横向真实读数)允许任一紧支，固定 $t$ 的换律用磁指数上界，展出平移的一次项即可。误差在固定 $t$ 时先送 $R$ 再送 $\epsilon\downarrow0$ 在每个有限阶 $L^l$ 下消失。$Q_{v,\epsilon}$ 在这两个极限后有不依赖 $t$ 的各阶矩上界，因其极限是中心圆对称复高斯 $\zeta$ 的 $\int v{:}|\zeta|^2{:}$，$G^2$ 局部可积。以 $v=g/p$ 使用 (5)，再用条件期望收缩，已经证明 (2)。

在 (4) 的末式取 $v=fk/p$。将 $tT$ 减去 (5) 的 $H$ 和相应常数，只留下 $-Q_{v,\epsilon}$。误差可由取像等距和 $B_h^2=\mathcal U_s(A_h^2)+D_h$ 的二阶矩界控制。再将 $D_h$ 换成 $G_{hh}$，由 $Q$ 的一致二阶矩界，依所述次序误差仍消失。因此 (4) 末式的极限是
$$
  \begin{aligned}
    \lim\big\langle Q_{v,\epsilon}
              (|A_h|^2-\bar A_h^2-G_{hh})\big\rangle_t
     &=2\mathbf E\left[\left(\int v{:}|\zeta|^2{:}\right)
                                (\operatorname{Im}\zeta(fh))^2\right]\\
     &=\int v\big[G*(fh)\big]^2=\int k(Ph)^2\,d\nu .
  \end{aligned}
$$
第二行中虚轴协方差是 $G/2$，有两种配对。用 $k=1,Ph,(Ph)^2$ 合并 (4) 就是 (3)。

## 正反两个时间方向

从时刻 $a$ 的 $\mathbb P_a$ 出发，固定 $y$，令 $n(s)$ 以如下速率跳动。用 $L_s^-,L_s^+$ 分别表示沿时间增加、沿时间减少时的跳跃生成元。
$$
    \begin{aligned}
       n\longrightarrow n-e_i&\quad\text{正向速率 }
                   2t b_i\,C_s(n-e_i)/C_s(n),\\
       n\longrightarrow n+e_i&\quad\text{反向速率 }
                   2t b_i\,C_s(n+e_i)/C_s(n).
    \end{aligned}                                                    \tag{6}
$$
可先只定义正向过程。因
$$
         \partial_s C_s(n)=t\sum_i b_i[C_s(n+e_i)-C_s(n-e_i)] ,
$$
$\mathbb P_s$ 正好满足正向方程。固定 $y$ 后，将各状态方程乘去留在原地的指数，按流入项作非负迭代，给定解逐项支配至多跳有限次的概率。故最小过程爆炸前的边缘受给定解支配。其预期总跳数有限，因为对每个 $i$ 有 $\sum_n C_s(n)C_s(n-e_i)\le\sum_n C_s(n)^2$，且此时图有限。由此没有爆炸，每个时刻的律正是 $\mathbb P_s$。再按两端概率反读每次跳跃得到 (6) 的反向速率。

若 $L$ 是与 $s$ 无关的原始自旋读数，$R_s=\mathcal U_s L$，则直接微分分子和分母有
$$
      (\partial_s+L_s^-)R_s=(-\partial_s+L_s^+)R_s
                       =\tfrac12(L_s^-+L_s^+)R_s.                  \tag{7}
$$
记 $M_R^-(u,v)$ 为 $u$ 到 $v$ 的正向增量减去正向漂移积分，$M_R^+(v,u)$ 为 $v$ 返回 $u$ 的反向增量减去反向漂移积分。于是 $u<v$ 时
$$
        2(R_v-R_u)=M_R^-(u,v)-M_R^+(v,u).
$$
这里用于 $R_s=B_h$。等式可先在有限状态内计算，鞅由跳跃减补偿给出，二阶可积由 (4) 的末式与 (6) 得到。在固定有限图上，前述 $D_h$ 上界及 Parseval 也给相应积分有限，故可移去停时。

对坐标 $n_h(s)=\sum h(i/R)n_i(s)$，记 $n_h/t$ 的两种补偿鞅为 $M_h^-,M_h^+$，则
$$
 \begin{aligned}
   M_h^-(u,v)&=\frac{n_h(v)-n_h(u)}t
                       +2\int_u^v(t a_h+X_h(s))\,ds,\\
   M_h^+(v,u)&=\frac{n_h(u)-n_h(v)}t
                       -2\int_u^v(t a_h+Y_h(s))\,ds.
 \end{aligned}
$$
按 (3)、(6)，$M_{B_h}^\pm$ 与 $M_{Ph}^\pm$ 的差在二阶均方趋零。确实任一方向的误差鞅二阶矩为
$$
      2\int_u^v \frac1t\int|t\Delta_i B_h-Ph(i/R)|^2\,dI_s\,ds.
$$
由二阶鞅最大不等式，取时刻上确界仍成立，反向鞅可固定 $b$ 为起点后取两次之差。将 (7) 用于 $B_h$，代入上面两式，得到
$$
   B_h(v)-B_h(u)
        =M_{Ph}^-(u,v)-2\int_u^v B_{Ph}(s)\,ds+o_{L^2}(1) .         \tag{8}
$$
误差对 $a\le u\le v\le b$ 一致。

## 极限转移

正向坐标鞅的可预测协变差密度为
$$
       2\left(a_{hk}+\frac{X_{hk}(s)}t\right)
                                   \longrightarrow 2\int hk\,d\nu
$$
于一阶绝对均值，且单跳大小至多 $\|h\|_\infty/t$。因此即使与任意有界的初始记录联合抽取极限，其有限维增量仍收敛到与初始记录独立的布朗增量，记为 $dW_h(s)$，协变差密度 $2\int hk\,d\nu$。具体地，在 $u$ 时刻乘任意模至多一的过去读数，对 $\exp(\mathrm i M_h^-(u,s))$ 求均值。跳跃补偿中的线性项抵消，二次项按上式换成 $-a_{h^2}$ 乘该均值，余项的时间积分至多为常数乘 $\|h\|_\infty/t$ 乘预期二次变差。解这一标量积分方程即得条件特征函数的极限。多时刻按从后到前迭代，同一时刻合并线性组合。

在 (8) 反复对漂移项使用同式，得到任意两个固定时刻 $u<v$ 的极限转移
$$
 \boxed{\quad
      B_h(v)= B_{\exp(-2(v-u)P)h}(u)
               +\int_u^v dW_{P\exp(-2(v-s)P)h}(s) .
     \quad}                                                         \tag{9}
$$
右边的噪声独立于时刻 $u$ 的场和所保留的任意有界过去读数。为说明迭代，前 $m$ 项只用 $h,Ph,\ldots,P^m h$。初值和噪声项分别按指数的前 $m$ 项展开，确定性多项式权的鞅积分可用阶梯函数逼近，二阶误差由协变差上界控制。固定 $m$ 的误差由 (8) 消失，尾部的漂移积分在极限上二阶范数至多为 $C_h(2(v-u))^m/m!$，因等距性及普通磁极限给 $\limsup\|B_{P^m h}\|_2\le \|h\|_\infty$。故可送 $m$ 到无穷。最后 (9) 右边用 $L^2(\nu)$ 的连续延拓理解，初值高斯场的方差为 $\langle h,Ph\rangle_\nu/2$。这里只需有限组时刻的收敛。

## 从时间不变的边缘恢复条件律

令 $J=J(y)$ 为任意实值、模至多一的读数，允许随着 $R,t$ 改变。在任一聚点同时保留 $J$ 及上述时刻的场。按取像和 Parseval，
$$
    \mathbb E_s\left[J\,\mathcal U_s e^{Z_{fh}-Z_{fh}^-}\right]
                     =\langle J e^{Z_{fh}-Z_{fh}^-}\rangle_t .
$$
右边对 $s$ 严格不变。左边的取像有二阶范数一，由[整函数极限 (2)](coherent.md#随机整函数的极限)，它与 $B_h(s)$ 联合收敛到 $\exp(2B_h(s)-2G_{hh})$ 及 $B_h(s)$。于是对任意实测试 $h$，极限中
$$
              \mathbf E[J\exp(2B_h(s))]
$$
也不随 $s$ 变。可以把 $J$ 换成任意有界连续函数 $j(J)$，故 $(J,B(s))$ 在 $u,v$ 具有同一联合律。此处只需沿可数测试族抽取，包含所用磁窗的所有 $P$ 次幂和有理线性组合，再由高斯矩延拓。

由 (9)，若 $\delta=v-u>0$，这份联合律在保持 $J$ 不动的时间 $\delta$ 转移下不变。可以迭代该极限转移任意次，不要求原来有更长的时间区间。迭代 $m$ 次的初值项方差为
$$
         \tfrac12\langle h,P e^{-4m\delta P}h\rangle_\nu
                                                 \longrightarrow0
$$
由半正定谱定理即得。其余项都独立于 $J$，因此 $B$ 与 $J$ 独立。回到取像等式，极限中 $\mathbf E\exp(2B_h-2G_{hh})=e^{-G_{hh}}$。由于可取 $J$ 为条件特征函数偏差的符号，得到 (1)，这里条件特征函数按角度反射为实数。最后，对任意多测试取实线性组合，用普通磁极限的各阶一致矩界截断，得到所述条件混合矩的 $L^1$ 收敛，再用条件 Jensen 和更高阶矩插值得任意有限阶 $L^l$ 收敛。
