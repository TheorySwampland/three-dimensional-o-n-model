# 稀疏荷源的总亏量与同一层内的代价

**研究推导，待复核。** 有限零场铁磁球面图，$2\le N<\infty$。写 $z_i=X_i+\mathrm iY_i$，两张非负表对配分的作用为
$$
       F(u,v)=\log\left\langle
                \exp\sum_i(u_i z_i+v_i\bar z_i)\right\rangle_0.
$$
记
$$
 \begin{aligned}
   a_i&=u_i F_{u_i},& b_j&=v_j F_{v_j},&
   W_{ij}&=u_i v_j F_{u_i v_j},\\
   A_{il}&=-u_i u_l F_{u_i u_l},&
   B_{jl}&=-v_j v_l F_{v_j v_l},&
   \mathcal A(u,v)&=\sum_{il} A_{il}=\sum_{jl} B_{jl}.
 \end{aligned}
$$
各项非负，$\sum_l A_{il}+\sum_j W_{ij}=a_i$，反向同样成立。第二行的两和相等来自 $F(cu,v)=F(u,cv)$。这些关系与[层段上的两张源表](../neutrality/slab.md#任意两张正荷源表)相同，允许零表项。$\mathcal A$ 衡量只放大一张源表时的对数配分凹度。

## 单表比较

固定任意 $v\ge0$。对任意非负的 $u,w$，
$$
 \boxed{\quad
       \mathcal A(u,v)\le
       2\mathcal A(w,v)-2 F_{uu}(w,v)[u-w,u-w].
       \quad}                                                       \tag{1}
$$
记号 $F_{uu}(w,v)$ 表示对第一张表取 Hessian 后代入 $(w,v)$。另有 $\mathcal A$ 对两张表逐点不减。两式结合，就能在第一张表上付抽稀的方差，第二张表直接加满。

先对[两源稳定逼近](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)的每个多项式证明。以零源值归一化，固定第二表为 $v$ 后第一表有非负系数且实稳定，见[平面荷与普通实稳定性](../../../ising-to-o-n/work/dimer-hit/cubic/charge-pole.md#平面荷与普通实稳定性)。限制为 $P(r,s)$，第一表取 $ru+sw$。有半正定实对称矩阵 $U,V$ 使
$$
                          P(r,s)=\det(I+rU+sV).
$$
确实，若总次数为正，齐次化后沿 $(r,s,t)=(1,1,0)$ 双曲。对 $t\ne0$ 由实稳定性和实系数，对 $t=0$ 由连续性，最高次在 $(1,1)$ 处严格正。应用 [Lewis、Parrilo 与 Ramana 的三变量行列式定理](https://arxiv.org/abs/math/0304104)。从上述方向连到 $(0,0,1)$ 时齐次式严格正，第三个矩阵正定，可合同归一化。其余两矩阵沿各自非负射线无奇点，故半正定。常数情形直接成立。

写 $J(X)=I-(I+X)^{-1}$。于是 $\mathcal A(u,v)=\operatorname{Tr}J(U)^2$，相同公式适用于 $V$。若要将 $u$ 增大为 $u+d$，用两方向 $u,d$ 的同一个表示，在 $U$ 上加一个半正定矩阵即可。$J$ 保持半正定序，平方迹亦然。这给第一表的单调性，第二表用交换。

令 $D=(I+V)^{-1/2}$，$H=D(U-V)D$。由
$U\preceq V+D^{-1}|H|D^{-1}$ 得
$$
        0\preceq J(U)\preceq J(V)+D J(|H|)D .
$$
右端第二项的 Hilbert–Schmidt 范数至多 $\|H\|_{\rm HS}$。而 $\operatorname{Tr}H^2=-F_{uu}(w,v)[u-w,u-w]$，由行列式沿那条直线二次微分得到。这证明 (1)。在正配分点逐阶取导数极限，恢复实际球面图。

## 随机启用整层

取三维最近邻周期图，体积 $V_0$，将时间方向按长度 $8L$ 等分成段。每段以概率 $f\in(0,1/2]$ 独立入选，$S$ 是全部入选层的并。取
$$
       u=t\mathbf1_S,\qquad 0\le v\le t\mathbf1,\qquad
       h=2\sqrt f\,t,\qquad t>0 .
$$
$v$ 允许依赖整张入选表。齐次实场 $hX$ 的磁化记为 $M$，$T,H$ 是单轴横向二点与纵向协方差，$\chi=M/h$，$\delta=1-hM'/M$，$\xi^2=(6\chi)^{-1}\sum_x |x|_2^2T(x)$，距离取周期最短代表。则
$$
 \boxed{\begin{aligned}
 \frac{\mathbb E\sum_i a_i}{f V_0}
       &=\frac{\mathbb E\sum_j b_j}{f V_0}
                          \le \frac{hM}{f},\\
 \frac{\mathbb E\mathcal A(u,v)}{f V_0}
       &\lesssim \frac{hM}{f}\left[
             \delta+\frac1f\frac{\sum_{|x_1|\le8L}(T-H)(x)}{\chi}
                      \right]\\
       &\lesssim \frac{hM}{f}\left[
             \delta+\frac1f(hM L\,\xi^2)^{1/2}\right].
 \end{aligned}}                                                     \tag{2}
$$
最后一行在 $h\le1$、逆温度属于正紧区间时使用，常数与抽样概率无关。

由第一表凹性及 $F(0,v)=0$，$\sum a_i\le F(u,v)$。先加满第二表，再用第一表凹性，
$$
     \mathbb E F(u,v)\le F(ft\mathbf1,t\mathbf1)
                  =F(\sqrt f t\mathbf1,\sqrt f t\mathbf1)
                  \le V_0 hM .
$$
这证明首行。对 $\mathcal A$ 先用单调性加满第二表，再在 (1) 取 $w=ft\mathbf1$。由于可反向缩放两表，$-F_{uu}(w,t\mathbf1)$ 的矩阵元是 $(T-H)(i-l)/f$。于是 $\mathcal A(w,t\mathbf1)=V_0 hM\delta/4$。误差项中
$$
       \mathbb E[(u_i-w_i)(u_l-w_l)]
           =t^2 f(1-f)\,\mathbf1_{\{i,l\text{ 同段}\}},
$$
故只剩同段的核，这给第二行。由[同号两腿限制](../rootwave/window.md#同号两腿限制小体积)有 $0\le T-H\le\min(M^2,2T)$。横向距离不超过 $d\ge1$ 的部分除以 $\chi$ 后至多 $C hM L d^2$，其余至多 $C \xi^2/d^2$。优化或用总和 $\delta\le1$ 即得末行。这里 $\xi$ 一致离零，因 $T(0)$ 与最近邻 $T(e_1)$ 有正下界，且其余非零位移的距离至少一。

## 一次只动一种符号

写 $K_{ij}=F_{u_i v_j}$。若固定 $v$，使 $u$ 逐点不减地从 $u^0$ 走到 $u^1$，则
$$
 \boxed{\quad
       |\sqrt{K_{ij}^1}-\sqrt{K_{ij}^0}|^2
            \le (F_{u_i}^0-F_{u_i}^1)(F_{v_j}^1-F_{v_j}^0).
       \quad}                                                       \tag{3}
$$
由[混合三阶式](../disorder/probe.md#混合二阶导数的平方根)，线段上
$|(\sqrt{K_{ij}})'|\le\sqrt{(-F_{u_i}')(F_{v_j}')}$，先对所有动点用 Cauchy，再对参数积分用一次。根号里可先加任意小正数。固定 $u$ 改 $v$ 同理。

若从 $u=t\mathbf1_S,v=t\mathbf1_B$ 沿同一 $t$ 改变，$i\in S,j\in B$，则
$$
     \left|\frac d{dt}\sqrt{K_{ij}}\right|
      \le \frac2{t^2}\sqrt{ \left(\sum_l A_{il}\right)b_j}.           \tag{4}
$$
因 $K_{ij}(cu,c^{-1}v)=K_{ij}(u,v)$，沿射线微分可只动第一表再乘二。对第三导数求和后用 $\sum_l W_{lj}\le b_j$。式 (2) 能用在 (4) 的第一因子，第二因子还可以单独用化学势估计。
