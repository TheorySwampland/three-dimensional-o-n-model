# 由单位荷平台控制任意磁荷的外部代价

**研究推导，待复核。** 取[逐层单侧真空](../current/layer.md#结论)，$\epsilon=d5^{-N},\ g=e\sqrt\epsilon,\ c=g^2/(4\pi^2)$，物理质量平方增量 $t_N$ 在实紧段。先取齐次模型。假设按照[相位因子化的定标](../match/plateau.md#结论)，单位荷的不变振幅满足
$$
                        \liminf_N A_{1,N}>0 .                       \tag{H}
$$
例如在[连续有序侧](../match/phase.md#点荷的有序判据)的实现列上只需 $a_1>0$。这里不以 Maxwell 留数为正替代 (H)。

## 开孔和结论

在两个对偶格点 $p,p'$ 的物理半径 $R$ 球内，令所有原格标量恒等于零。也就是去掉这些标量的积分，只对球外保留 Dirichlet 动能。所有角、整数面和 Maxwell 作用原样保留。两份配分都开相同的孔，以 $z^{\circ}_{N}(q)$ 记开孔后的带荷配分除以开孔真空配分，令
$$
   q=\delta_p-\delta_{p'},\qquad
   H_N^\circ(mq)=e^{m^2(q,Gq)/(2c)}z_N^\circ(mq).
$$
$G$ 用无限三维单位格 Green 核。先取共同偶环面的热力学极限或聚点，所用周期和质量实现同一份未开孔的单侧真空。对所有充分大的 $N,R$，有
$$
 \boxed{\qquad
      \liminf_{\epsilon |p-p'|\to\infty} H_N^\circ(mq)
                     \ge \exp(-K m^2/R)
                 \qquad (m\in\mathbb Z).
       \qquad}                                                      \tag{1}
$$
$K$ 不依赖 $m,N,R$。可以在同一个充分大的点距门槛上对所有 $m$ 使用，门槛可依赖 $N,R$。特别 $|m|\asymp L^2$，$R=D L$ 时，去掉完整 Coulomb 能后，在大荷速度 $L^3$ 上至多付 $O(D^{-1})$。若把球换成包含该球的更大孔也成立，因为下文只用两份指定区域内的物质流严格为零。

本估计给的是外部。要传给没有开孔的点振幅，还须另行接上两份真实内部。孔的原始真空配分不在 (1) 中作下界。

## 两份质量和同一份外部联络

给定实原格键 $B$，记 $W(B)$ 为只把标量跳跃角从 $b$ 换成 $b+B$ 的配分比，分母是未换角的同一模型。下标 $0,1$ 分别指原模型和开孔后模型。由[两种质量下的正核 (2)](../gauge/crossover.md#不同质量下的正核)，
$$
                 K(B,C)=W_1(B+C)W_0(B-C)                            \tag{2}
$$
为半正定核。实际只需其有限格部分。两份质量同时保留原反项、第二份在孔内增加正二次势，故[正核证明](../gauge/pair.md#两个核)适用。给定有限环面先令孔内新增质量趋于无穷，将各内标量按该质量的平方根重标后用支配收敛，剩余同一常数在分子分母约去，即得 (2)。$W_j$ 也是该模型整数物质流 $I$ 的特征函数。

写 $\mathcal R=*d$。对中性表 $p_0$ 及整数串 $s$，$\partial s=p_0$，记 $A(p_0)=-2\pi\mathcal R^*G s$。使用[带整数串的联络](../lattice/determinant.md#连接与远端回路)，对附加实键表 $B$ 有
$$
 \begin{aligned}
      W_j(A(p_0)+B)
        &=H_{j}(p_0)
             \mathbb E_{j,p_0}
                 \exp\{(Y,dB/g)-\|dB/g\|^2/2\},\\
      H_j(p_0)&=e^{(p_0,Gp_0)/(2c)}z_j(p_0),\qquad
      Y=F/g-(2\pi/g)*^{-1}(-DGp_0),
 \end{aligned}                                                       \tag{3}
$$
其中 $F$ 是实际角磁通。确实在有限环面将跳跃角换回，整数面同时加串，面增量为 Coulomb 面加 $dB$ 及[常量调和差](../lattice/condensation.md#带整数串的角源)。按[补回平方 (4)](../guard/compensate.md#两个配平方)配方即给 (3)，还要把 $dB/g$ 加上一份调和差。固定格距及各串后，调和差二阶范数趋零，其贡献按[绝对高斯界 (5)](../lattice/maxwell.md#定理二分出-coulomb-自能)在未除以带荷分母的公式中消失。该界在开孔时仍成立，因为物质流展开的权非负。无穷格的 (3) 可先在右边去掉 $\mathbb E_{j,p_0}$ 的归一化来读。任意给定的有限批联络可一起取极限，(2) 仍成立。以下可沿子列取所有整数倍，允许开孔聚点任意。

置 $A=A(q)$。设 $x$ 取自 $B(0,R/100)$ 中全部对偶格位移，$\langle\cdot\rangle_x$ 为离散均值。记 $A_x$ 为将整个 $q$ 平移 $x$ 的联络。构造时在原串两端各添一道位于各自孔内的最短格折线，所以
$$
             A_x=A+B_{p,x}-B_{p',x},
            \qquad B_{p,x}=A(\delta_{p+x}-\delta_p).
$$
取 $\chi_p$ 在 $p$ 的 $R/4$ 内为一、$R/2$ 外为零、格差至多 $K\epsilon/R$。定义
$$
  D_{p,x}=(\chi_p-1)B_{p,x},\qquad
  D_x=D_{p,x}-D_{p',x},\qquad X_x=A_x+D_x.
$$
则 $X_x$ 和 $A$ 对所有开孔后的跳跃角完全相同。设
$$
     M=\langle W_0(X_x)\rangle_x,\qquad
     Q=\langle W_0(X_x-X_y)\rangle_{x,y}.
$$
两次位移独立均匀。将 (2) 在指标 $kA/2+X_x$ 上作均值，与指标 $kA/2$ 作核 Cauchy，得
$$
          W_1((k+1)A)^2 M^2
                  \le W_1(kA) W_1((k+2)A)\,Q.                     \tag{4}
$$
故只需证明在充分大 $R$、充分细层及充分远的两端有
$$
                    M>0,\qquad Q/M^2\le1+K/R .                     \tag{5}
$$
事实上 $W_1(0)=1$，且 $W_1$ 为偶函数，取 $k=-1$ 先得 $W_1(A)\ge (Q/M^2)^{-1/2}$，再取 $k=0,1,\ldots$ 归纳得 $W_1(mA)\ge(Q/M^2)^{-m^2/2}$。归纳可对相邻项的比值进行，每步先保证下一项正。由 (3) 得 (1)。在 (4) 里可以取半整数倍的实跳跃角，因为正核测试在实键空间上，只有 (3) 中的实际磁荷要求整数。

## 未截断平均的方差

令 $b_N=\epsilon^{-\Delta_1}e^{b[1]}$，即[点乘子](../match/plateau.md#结论)除去 Maxwell 自能。在原模型物质流空间用
$$
      Z=b_N^2\langle e^{i(I,A_x)}\rangle_x,\qquad
      Z'=b_N^2\langle e^{i(I,X_x)}\rangle_x.
$$
所有二阶比较可直接在有限环面进行，再取共同极限。用复数的模平方定义方差。以下先在每个固定 $N,R$ 令两端距离趋于无穷，以 $\longrightarrow_{\rm far}$ 记之。由 (3) 和[单点平台 (2)](../match/phase.md#点荷的有序判据)，
$$
             \mathbb E Z=b_N^2 H_0(q)
                               \longrightarrow_{\rm far} A_{1,N}^2 .
$$
此处长距 Coulomb 交叉项趋于零。设 $\xi=\delta_{p+x}-\delta_{p+y}$。每端各自中性，由[固定层混合](../current/layer.md#两端与遍历性)，
$$
      \mathbb E |Z|^2
          \longrightarrow_{\rm far}
                    \left\langle \big(b_N^2 H_0(\xi)\big)^2
                                                \right\rangle_{x,y} .
                                                                    \tag{6}
$$
为说明适用范围，$A_x-A_y$ 是两端局部中性串联络之差。用 (3) 可只读这些串的实际磁通指数。任何固定层有限串的指数有全部有限次矩，按[有限路径表达式 (9)](../current/ordered.md#从两份目标积分到任意偶边长)及真空高斯支配，混合对这种读数适用。两端 Coulomb 交叉项趋零。各 $N,R$ 位移值只有有限个。

令 $s=\epsilon|x-y|$。有
$$
   b_N^2 H_0(\xi)\le
     \begin{cases}
       K(\epsilon+s)^{-2\Delta_1},&s\le 1,\\
       A_{1,N}^2+K/s,&s>1.
     \end{cases}                                                     \tag{7}
$$
小距离用[全距离余项上界 (2)](../match/exchange.md#结论)及[单胞回路下界](../convex/chargepair.md#单位荷的空间平均)，也含 $x=y$。在大距离，乘回 $e^{G(x-y)/c}\ge1$ 就是定标分离二点，用[分离值控制更远处 (2)](../match/phase.md#点荷的有序判据)，取固定物理初始间隔，剩余有界区间用[任意位置棋盘](../bound/chess.md#结论)。故 $A_{1,N}$ 有共同上界。因为[单位荷指数](../lattice/white.md#指数的严格次序)满足 $4\Delta_1<3$，(7) 平方后第一行的均值至多 $K R^{-3}$，第二行对 $A_{1,N}^4$ 的超额均值至多 $K/R$。得到
$$
             \limsup_{\rm far}\operatorname{Var} Z\le K/R.          \tag{8}
$$

## 截断只损失平方范数

记 $v_x=dD_{p,x}/g$。有
$$
   \|v_x\|_2\le K R^{-1/2},\qquad
   \|v_x\|_\infty\le K\epsilon^{3/2} R^{-2} .                        \tag{9}
$$
事实上设 $r=1+\operatorname{dist}_{\rm lat}(\cdot,p)$。只需 $r\ge R/(5\epsilon)$ 的部分。在这一段 $|B_{p,x}|\le K (R/\epsilon) r^{-2}$，由[远端联络 (4)](../lattice/determinant.md#连接与远端回路)的逐点证明。因串在内侧，$|dB_{p,x}|\le K r^{-2}$ 由 Coulomb 场衰减界。对乘子求差后仍为 $K r^{-2}$。除 $g$ 并求平方和即得 (9)。

对单端的 $\xi$，$0\le u,v\le1$，定义
$$
 F_{x,y}(u,v)=b_N^2 W_0(B_{p,x}-B_{p,y}
                                      +uD_{p,x}-vD_{p,y}).
$$
对 $i,j\in\{0,1\}$ 有
$$
  |\partial_u^i\partial_v^j F_{x,y}(u,v)|
      \le K R^{-(i+j)/2}
          \left[1+\mathbf1_{s\le1}(\epsilon+s)^{-2\Delta_1}\right].
                                                                    \tag{10}
$$
由 (3)，右边参与配分的是 $Y$ 的实源 $u v_x-v v_y$。对 $s\le1$，包括端点重合，由[带荷补偿的全方向界 (1)](../guard/compensate.md#记号和结论)，$\sqrt R(v_x,Y)$ 和 $\sqrt R(v_y,Y)$ 在该带荷概率下有一致的任意固定实指数矩。用 (7) 即可。

对 $s>1$，用[互离点的实源上界 (2)](../match/remote.md#任意位置的一致指数界)。把 $\sqrt R\,v_x$ 的面系数换成该页 $J_N$ 的物理测试，二阶范数与上确界由 (9) 一致有界，$v_y$ 相同。去掉确定 Coulomb 项也只减去有界常数。确实在距两枚荷各一物理单位内，用上确界及 $|(-DG\xi)(z)|\le K\sum_\pm(1+\operatorname{dist}_{\rm lat}(z,z_\pm))^{-2}$，其中 $z_+=p+x, z_-=p+y$。外面用两份平方和。该页未按带荷配分归一，但已含两个点乘子，换成此处的 $b_N^2 H_0(\xi)$ 只多一份不大于一的交叉因子。测试非紧支时按平方范数逼近，在固定层先用 (3) 及绝对高斯界即可。故仍有带相应权的实指数矩一致界。对 (3) 中的指数求导，每个参数导数付 $R^{-1/2}$，平方的混合导数付 $R^{-1}$，证明 (10)。

现在按 (6) 的混合论证，对 $u,v\in\{0,1\}$ 有
$$
       b_N^4 W_0(A_x-A_y+uD_x-vD_y)
                           \longrightarrow_{\rm far} F_{x,y}(u,v)^2 .
$$
因为两端相反且所用截断互为平移，两个实因子相同。有 $D_{p,x}$ 时，单端射入的额外实源在固定层是平方可和的。按格步截为有限表后作混合，再以绝对高斯界恢复，平移不改截断误差上界。两端的平方交叉和趋零。于是
$$
 \begin{aligned}
       \mathbb E|Z'-Z|^2
         &\longrightarrow_{\rm far}
            \left\langle
                 \int_0^1\int_0^1\partial_u\partial_v
                            (F_{x,y}(u,v)^2)\,du\,dv
                                             \right\rangle_{x,y}
          \le K/R .
 \end{aligned}                                                       \tag{11}
$$
最后用 (10) 及 $4\Delta_1<3$。关键是两端的位移使用同一个 $x$，平方配对的另一张表使用同一个 $y$，所以只出现一端两点的四个实源矩。即使 $R$ 很大，也无须对直径为 $R$ 的任意合点表调用带荷估计。

由 (8)、(11)，$\limsup_{\rm far}\operatorname{Var}Z'\le K/R$，且 $\limsup_{\rm far}|\mathbb E Z'-A_{1,N}^2|\le K/\sqrt R$。按 (H)，后一个估计给出 $\mathbb E Z'$ 的共同正下界。因为
$$
                 b_N^2 M=\mathbb E Z',\qquad
                 b_N^4 Q=\mathbb E|Z'|^2,
$$
即得 (5)。这一步只用截断前后均值差的一次界，却保留了方差的平方界。若分别比较 $M,Q$ 的绝对误差，就会丢掉 (1) 所需的一个半次幂。
