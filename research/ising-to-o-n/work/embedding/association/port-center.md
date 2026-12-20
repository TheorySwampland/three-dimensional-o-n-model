# 任意秩弱割的正源删除

本页去掉[荷二范数判据](port-trace.md)中的秩代价。证明使用两次不同的配对。保留侧在二分图匹配中标记一条交替路，删路后的中心化导数可用另一条不交路估计。删除侧只保留两种坐标的 FK 簇标签，所有标签的偶性使一个永久式之和化为单方向自旋矩。以下为研究推导，待独立复核。

## 结论

取任意有限零场铁磁 XY 图，分为 $D,S$，各自自由期望记为 $\langle\cdot\rangle_D,\langle\cdot\rangle_S$。记单位复自旋为 $z_i,y_s$，自由点积矩阵为 $G,C$。跨割作用取
$$
 V+\bar V,\qquad
 V=\sum_{s}X_s\bar y_s,\qquad X_s=\sum_{i\in D} B_{is}z_i,\qquad B\ge0.
$$
写 $\mathbb E$ 为全图期望，$Z=\langle\langle e^{V+\bar V}\rangle_D\rangle_S$。对任意非负系数的 $W=\sum_{i\in D}w_i z_i$，置
$$
 \begin{aligned}
 G(P,Q)&=\langle P\bar Q\rangle_D,\qquad
 m_0=\sum_s G(W,X_s)y_s,\\
 A(P,Q)&=G(W,P)G(W,Q)-\tfrac12\langle W^2\bar P\bar Q\rangle_D,\\
 M&=\sum_{s,t} C_{st}G(X_s,X_t),\qquad
 T=\sum_{s,t} C_{st}A(X_s,X_t).
 \end{aligned}
$$
$P,Q$ 为 $D$ 上实系数的单荷线性形式。$G,A$ 都是实对称半正定形式，在非负锥上逐项非负，后者见[四点核表示](../gram.md#一条跨色开迹给出的-gram-表示)，也见下文的同侧路表示。

存在绝对常数 $c>0$，若 $M\le c$，则
$$
 \boxed{\qquad
   Z\left[G(W,W)-\mathbb E|W-m_0|^2\right]\ \ge\ \tfrac12 T .
 \qquad}                                                        \tag{1}
$$
最佳线性预测的误差也满足这个上界。条件只含割相互作用在两侧独立自由律下的二阶矩 $M=\mathbb E_0|V|^2$，与 $B$ 的秩、任一侧的体积均无直接关系。这里没有给出强割上的结论。

## 展开与同侧路

用带标签的表 $\mathbf P,\mathbf Q$ 记一组正腿与一组负腿，写
$$
 C_D(\mathbf P;\mathbf Q)=
       \left\langle\prod_i P_i\prod_j\bar Q_j\right\rangle_D .
$$
漏掉位置 $j$ 记作 $\widehat j$。若 $|\mathbf P|=n,|\mathbf Q|=n+1$，记
$$
 D_n(\mathbf P;\mathbf Q)=
   \sum_j G(W,Q_j) C_D(\mathbf P;\mathbf Q_{\widehat j})
                    -C_D(W,\mathbf P;\mathbf Q).
$$
当两表长度均为 $n$ 时，定义
$$
 H_n(\mathbf P;\mathbf Q)=
 D_n(\mathbf P;W,\mathbf Q)
 -\sum_i G(W,P_i)D_{n-1}(\mathbf P_{\widehat i};\mathbf Q).
                                                               \tag{2}
$$
$D_0=0$。将 $\bar y_s$ 所乘的 $X_s$ 插入 $\mathbf P$，将 $y_s$ 所乘的 $\bar X_s$ 对应的 $X_s$ 插入 $\mathbf Q$，对所有外标签独立求和，再对 $S$ 取自由期望。把此操作记为 $\mathcal I_n$。平衡荷并展开指数，直接得到
$$
 Z\left[G(W,W)-\mathbb E|W-m_0|^2\right]
      =\sum_{n\ge1}\frac{\mathcal I_n(H_n)}{(n!)^2}.
                                                               \tag{3}
$$
其中 $D_n$ 包含 $G(W,W)$ 项、$-|W|^2$ 项与一项交叉乘积，后一和式给另一项交叉乘积和 $-|m_0|^2$ 项。

先有 $\mathcal I_1(H_1)\ge T$。事实上任意非负 $P$ 满足
$$
 H_1(P;P)=G(W,W)G(P,P)+G(W,P)^2
                         -\langle |W|^2|P|^2\rangle_D\ge A(P,P).
                                                               \tag{4}
$$
将 $D$ 加上沿实轴的场 $t(P+\bar P)$。由[正场横向比较](../../lee/response.md#正场与分离源)，两倍的 $\operatorname{Im} W$ 方差至多为 $G(W,W)$。其 $t^2$ 系数正是 $A(P,P)-H_1(P;P)$，而常数项取等。将 $C$ 分为非负向量的外积之和并应用 (4) 即得所需结论。此分解也可直接取文末的簇向量。

对高阶项采用[有限二分图匹配逼近](../../sector/matching.md#匹配表示)，先在每个匹配模型上使用相同的矩记号。对原图或任一诱导子图 $L$，写 $Z_L(P;Q)$ 为正侧单体权 $P$、负侧单体权 $Q$ 的匹配配分，均除以原二分图无单体的配分。用 $C_L(\mathbf P;\mathbf Q)$ 表示在零单体权处取相应方向混合导数的读数。克隆上的线性权按原标签复制。在原二分图上简写为 $Z_*(P;Q)$，在删去一条路 $\gamma$ 全部顶点的子图上简写为 $Z_\gamma,C_\gamma$。以下等式只用有限匹配，最后在固定阶上传极限。

对负侧两腿 $Q_j,Q_l$，以 $d\omega_{jl}(\gamma)$ 表示负侧到负侧有向简单路的计数测度，乘上沿路的边权积和两端的 $Q_j,Q_l$ 权。容许零长路。由[单条交替路的分解](port-trace.md#条件均值余项的一条交替路)，
$$
 D_n(\mathbf P;\mathbf Q)=
 \sum_{j\ne l}\int C_\gamma(W;\varnothing)\,
           C_\gamma(\mathbf P;\mathbf Q_{\widehat j\widehat l})
                   \,d\omega_{jl}(\gamma).
                                                               \tag{5}
$$
这里 $\mathbf Q$ 长 $n+1$。具体地，叠加红匹配的 $W,Q_j$ 两洞与蓝匹配的其余洞。红色两洞相连的项经翻路正好相消，余下的红洞 $Q_j$ 接到蓝洞 $Q_l$。删去该路得到 (5)。特别地
$$
 \int C_\gamma(W;\varnothing)^2\,d\omega_{jl}(\gamma)=A(Q_j,Q_l).
                                                               \tag{6}
$$
这是 $n=1$、正腿取 $W$ 时 (5) 的一半，两种路向给相同质量。

把 (5) 用于 (2)。对非负腿，第一项中涉及专门负腿 $W$ 的路贡献非负。故对 $n\ge2$，
$$
 H_n(\mathbf P;\mathbf Q)\ge -N_n(\mathbf P;\mathbf Q),
$$
其中 $N_n$ 是分别对称的多线性形式
$$
 \begin{aligned}
 N_n&=\sum_{j\ne l}\int C_\gamma(W;\varnothing)\,D_\gamma
                                 \,d\omega_{jl}(\gamma),\\
 D_\gamma&=\sum_i G(W,P_i)
     C_\gamma(\mathbf P_{\widehat i};\mathbf Q_{\widehat j\widehat l})
          - C_\gamma(\mathbf P;W,\mathbf Q_{\widehat j\widehat l}).
 \end{aligned}                                                   \tag{7}
$$
$D_\gamma$ 的第一个因子 $G(W,P_i)$ 仍在整张二分图取值，不能直接把 (5) 用到删路后的图上。以下以绝对常数 $K$ 表示可逐式增大的上界。

## 删路后的中心化导数

本节证明对角估计。将两表分别全部填入同一个非负的 $P,Q$，则
$$
 \boxed{\quad
 |N_n(P^{[n]};Q^{[n]})|\le
 K^n n!\sqrt{A(P,P) A(Q,Q)}\,G(P,Q)^{\,n-1}.
 \quad}                                                        \tag{8}
$$
方括号上标表示按标签重复。置
$$
 \begin{gathered}
 f(u,t)=Z_*(P;uQ+tW),\qquad f_\gamma(u,t)=Z_\gamma(P;uQ+tW),\\
 h=G(P,Q),\quad g=G(P,W),\quad a=A(P,P),\\
 R_v[p]=(\partial_v p)^2-p\,\partial_v^2 p,\qquad v=u,t.
 \end{gathered}
$$
于是 $f(0,0)=1$，$f_u(0,0)=h$，$f_t(0,0)=g$，$R_t[f](0,0)=a$，最后一式用正负对换。用 $d\omega_Q,d\omega_W$ 分别表示两端都取 $Q,W$ 的路测度。任意单体背景下有
$$
 R_u[f]=\int f_\gamma^2\,d\omega_Q(\gamma),\qquad
 R_t[f]=\int f_\delta^2\,d\omega_W(\delta).
                                                               \tag{9}
$$
证明与 (5) 相同，两个同侧标记不直接相连时沿第一标记的交替路换色，路的另一端若是普通单体就同时换色。留下的正是标记相连的项。这对任意诱导子图也成立，单一归一化常数只使等式两边同时乘其平方。

在 $u,t\ge0$，两次应用 (9)，再交换两条不交路的次序，有
$$
 \begin{aligned}
 I(u,t)&=\int R_t[f_\gamma]\,d\omega_Q(\gamma)\\
 &=\iint_{\gamma\cap\delta=\varnothing}
             f_{\gamma\cup\delta}^2\,d\omega_Q(\gamma)d\omega_W(\delta)
   =\int R_u[f_\delta]\,d\omega_W(\delta)
   \le\tfrac12\partial_u^2 R_t[f].
 \end{aligned}                                                  \tag{10}
$$
最后一步因为 $\tfrac12(p^2)_{uu}-R_u[p]=2p p_{uu}\ge0$。令
$L_\gamma(u)=g f_\gamma(u,0)-\partial_t f_\gamma(u,0)$。核心平方恒等式为
$$
 \int L_\gamma(u)^2\,d\omega_Q(\gamma)
       =\left.\tfrac14\partial_t^2(e^{-2gt}R_u[f])\right|_{t=0}
                                    +\tfrac12 I(u,0).
                                                               \tag{11}
$$
逐路对平方求导即得。这样导数中心化后的损失只用到 $W$ 方向的二阶量。

### 正实参数

这些二元匹配多项式均有非负系数，并实稳定或恒零，见[异侧单体半平面递推](gram-line.md#有限多项式的实根性质)。其中正侧固定为非负实数，可由半平面内部特化。由[二元实稳定铅笔](../../walsh/finite/pencil.md#对称行列式与收缩)，
$$
 f(u,t)=\det(I+uB_0+tH),\qquad B_0,H\succeq0 .
$$
对 $f_\gamma$ 若常数项为零但 $f_\gamma(r,0)>0$，$r>0$，则可在 $(r,0)$ 作相同的归一化。事实上常数矩阵为半正定，因沿两坐标同时取正的射线行列式不消失，最高次系数为正使方向矩阵正定。此时 $f_\gamma$ 的 $u$ 方向归一化矩阵的特征值在 $[0,1/r]$。

有 $\operatorname{tr}B_0=h,\ \operatorname{tr}H=g,\ \operatorname{tr}H^2=a$。在 $B_0$ 的特征基下，
$$
 R_t[f](u,0)=
    \sum_{i,j} H_{ij}^2
        \frac{\prod_l (1+u b_l)^2}{(1+u b_i)(1+u b_j)},
                                                               \tag{12}
$$
$b_l$ 是特征值。每项至多有两份各因子，故 $u\ge0$ 时
$$
 I(u,0)\le 2h^2 a e^{2uh}.
                                                               \tag{13}
$$
同理 $R_u[f](u,0)\le h^2 e^{2uh}$。

为估计 (11) 的第一项，在 $(u,0)$ 处作合同归一化。记
$H_u=(I+uB_0)^{-1/2}H(I+uB_0)^{-1/2}$。其特征值 $\lambda_i$ 满足
$$
 \sum_i\lambda_i^2\le a,\qquad
 0\le g-\sum_i\lambda_i
    =\operatorname{tr}\big[uB_0(I+uB_0)^{-1}H\big]\le uh\sqrt a .
$$
将 (12) 的两个方向互换，在 $H_u$ 的特征基下，
$e^{-2gt}R_u[f](u,t)$ 为若干函数
$$
 e^{-2gt}
    \frac{\prod_l(1+t\lambda_l)^2}{(1+t\lambda_i)(1+t\lambda_j)}
$$
的非负线性组合，系数和为 $R_u[f](u,0)$。每个函数在零处的对数一阶导数绝对值至多 $2(1+uh)\sqrt a$，对数二阶导数绝对值至多 $2a$。由 (11)、(13)，
$$
 \int L_\gamma(u)^2\,d\omega_Q(\gamma)
                  \le K a h^2(1+uh)^2 e^{2uh}.
                                                               \tag{14}
$$

### 复参数与抽系数

固定 $r>0$ 与 $|\zeta|\le r$。对每条路有
$$
 |L_\gamma(\zeta)|\le |L_\gamma(r)|
                         +4\sqrt{R_t[f_\gamma](2r,0)} .
                                                               \tag{15}
$$
若 $f_\gamma(r,0)=0$，则由非负系数 $f_\gamma(\cdot,0)$ 恒零，(15) 由 $\partial_t f_\gamma$ 的非负系数直接得到。否则记 $p=f_\gamma$，写成
$$
 p(u,t)=p(r,0)\det(I+(u-r)B'+tH'),\qquad
 B'=\operatorname{diag}(b_i'),\quad 0\le r b_i'\le1,\quad H'\succeq0 .
$$
置 $m=\operatorname{tr}H'$。因为 $|1+(\zeta-r)b_i'|\le1$，按行列式展开
$$
 \begin{aligned}
 |p_t(\zeta,0)-m p(\zeta,0)|
 &=p(r,0)\left|(\zeta-r)\sum_i H'_{ii} b_i'
                       \prod_{l\ne i}(1+(\zeta-r)b_l')\right|\\
 &\le 2r\left(\sum_i b_i'\right)\sqrt{R_t[p](r,0)}.
 \end{aligned}
$$
另一方面，(12) 在 $r$ 处的版本给出
$$
 R_t[p](2r,0)\ge \tfrac14\left(1+r\sum_i b_i'\right)^2 R_t[p](r,0).
$$
再用 $|p(\zeta,0)|\le p(r,0)$ 即得 (15)。

把 (13)–(15) 合并，得到
$$
 \sup_{|\zeta|\le r}\|L_\gamma(\zeta)\|_{L^2(d\omega_Q)}
               \le K h\sqrt a\,(1+rh)e^{2rh}.
$$
$h>0$ 时取 $r=n/h$，用 Cauchy 公式抽取系数，
$$
 \left\|[u^{n-2}]L_\gamma(u)\right\|_{L^2(d\omega_Q)}
                  \le \frac{K^n}{n!}\sqrt a\, h^{n-1}.
                                                               \tag{16}
$$
这里使用 $n!\le n^n$，多项式因子可吸入 $K^n$。若 $h=0$，上式由任意 $r>0$ 的界直接成立。

删去负端到负端的路后，剩余正侧点数比负侧多一，故 (7) 中两表取对角时
$$
              D_\gamma=n!(n-2)!\,[u^{n-2}]L_\gamma(u).
$$
由 (6)、(16) 及 Cauchy–Schwarz，再乘 $n(n-1)$ 个有序端点选择，便是 (8)。

## 从对角到永久式

对非负腿的两张表，写
$$
 L_{ij}=G(P_i,Q_j),\qquad
 a_i=\sqrt{A(P_i,P_i)},\qquad b_j=\sqrt{A(Q_j,Q_j)},\qquad
 R=\begin{pmatrix}L&a\\ b^{\mathsf T}&0\end{pmatrix}.
$$
则
$$
         |N_n(\mathbf P;\mathbf Q)|\le K^n\operatorname{per}R .
                                                               \tag{17}
$$
为此，对任意逐项严格正的 $x,y$，分别把两组输入按子集和
$\sum_{i\in U}x_i P_i,\sum_{j\in V}y_j Q_j$ 作有限差分极化。每一组提取全异的带标签项给出因子 $n!$。由 (8)，用 $G$ 的逐项非负性及 $A$ 半范数的三角不等式，
$$
 |N_n(\mathbf P;\mathbf Q)|
 \le \frac{K^n}{n!}
       \frac{(x^{\mathsf T}a)(b^{\mathsf T}y)(x^{\mathsf T}Ly)^{n-1}}
            {\prod_i x_i y_i}.
$$
有限匹配中 $A$ 的半正定性也成立，将 (6) 中的两种极性对换，改为剥去两枚 $W$ 之间的路即可得到 $A$ 的非负外积分解。给 $x,y$ 各添一项正数成为 $x',y'$。上述分式至多为
$$
       \frac{((x')^{\mathsf T}R y')^{n+1}}{\prod_i x_i' y_i'}.
$$

这里给出所需的永久式下界。令 $m=n+1$。先对 $x'$ 取下确界，得到
$m^m p(y')/\prod_i y_i'$，其中 $p(v)=\prod_i (R v)_i$。有
$$
           \inf_{v>0}\frac{p(v)}{\prod_i v_i}\le e^m \operatorname{per}R .
$$
事实上 $p$ 实稳定或为零，有非负系数。把其中一个变量 $t$ 的一次项取出后仍具这两条性质，且相应下确界至多损失因子 $e$。固定其他变量为正，记所得单变量多项式为 $q$。若 $q(0)>0$ 且 $q'(0)>0$，因根都实且非正，
$q(t)\le q(0)\exp(t q'(0)/q(0))$，代 $t=q(0)/q'(0)$ 即得
$q'(0)\ge e^{-1}\inf_{t>0} q(t)/t$。若 $q(0)=0$，令 $t\downarrow0$ 即可，若 $q(0)>0=q'(0)$ 则 $q$ 是常数。迭代取出所有一次项得所述下界。由 $e^m m^m/n!\le K^n$ 证明 (17)。

至此可在固定 $n$ 取匹配极限。具体地，对固定标签集 $S$ 和对应的 $X_s$，(17) 控制了 $N_n$ 在有限个基本表上的所有系数，因为 $G,A$ 均有极限。沿子列取系数极限，仍记为 $N_n$。极限保留 (17) 在这些 $X_s$ 的所有非负组合上的估计，且 $H_n+N_n$ 在基本表上逐项非负。由于 $\mathcal I_n$ 对这些表的权是自由侧 $S$ 的非负 Fourier 矩，
$$
               \mathcal I_n(H_n)\ge-\mathcal I_n(N_n).
                                                               \tag{18}
$$
以下不需要 $N_n$ 的极限唯一。关键在于 (18) 用完逐项正性之后，才对 $N_n$ 作另一种外侧分解。

## 两色簇与实自旋矩

将 $y_s$ 的两个实坐标分别取绝对值，给定这些幅度后，两组符号是独立零场铁磁 Ising。按[条件符号表示](../gram.md#条件符号)再取两组 FK 簇。用 $\alpha$ 标记所有簇，$v_{\alpha s}$ 是点 $s$ 所在簇对应的坐标绝对值，在簇外取零。实坐标簇取 $\rho_\alpha=1$，虚坐标簇取 $\rho_\alpha=\mathrm i$，则
$$
 y_s=\sum_\alpha \rho_\alpha v_{\alpha s}\sigma_\alpha ,
 \qquad
 C_{st}=\mathbb E_{\rm env}\sum_\alpha v_{\alpha s}v_{\alpha t},
$$
其中 $\sigma_\alpha$ 在给定幅度及簇后为独立公平符号。$\mathbb E_{\rm env}$ 指幅度和簇的平均。置
$$
 U_\alpha=\sum_s v_{\alpha s}X_s,\qquad d_\alpha=\sqrt{A(U_\alpha,U_\alpha)},
 \qquad U=\sum_\alpha\sigma_\alpha U_\alpha
        =\sum_s(\operatorname{Re} y_s+\operatorname{Im} y_s)X_s.
$$
对 $\mathcal I_n(N_n)$ 作多线性展开，再对簇符号求平均，只有每个簇标签在两表中总共出现偶数次的项保留。对这些项去掉模为一的相位，用 (17) 后有
$$
 |\mathcal I_n(N_n)|\le
 K^n n^2(n-1)!\,\mathbb E_{\rm env,\sigma}
       \left[\left(\sum_\alpha \sigma_\alpha d_\alpha\right)^2
                                          G(U,U)^{n-1}\right].
                                                               \tag{19}
$$
确实，永久式中一正腿、一负腿连接附加列与附加行，其他腿按一个双射两两相配。每种选择求和时，偶性条件恰可再次插入同一组公平符号取平均。这给出 (19) 的实矩。若在永久式求和之前把 $G(U_\alpha,U_\beta)$ 逐项改成两个范数之积，就得不到该矩。

对于 $K_0=G$ 或 $A$，记 $\tau=M$ 或 $T$。任意整数 $k\ge1$ 满足
$$
     \mathbb E_{\rm env,\sigma} K_0(U,U)^k \le (2k-1)!!\,\tau^k .
                                                               \tag{20}
$$
事实上 $\operatorname{Re} y+\operatorname{Im} y$ 与 $\sqrt2\operatorname{Re}y$ 同分布。实方向的偶矩逐项由协方差为 $C$ 的实高斯矩控制，展开为正负荷并应用[复 Wick 上界](../../sector/matching.md#二洞与四洞)即可。$K_0(X_s,X_t)$ 逐项非负，故可用这一比较。高斯二次型分解为独立标准实高斯平方的非负加权和，权之和为 $\tau$，再用 Jensen 即得 (20)。

给定簇以后，
$$
 \mathbb E_\sigma\left(\sum_\alpha\sigma_\alpha d_\alpha\right)^4
   \le3\left(\sum_\alpha d_\alpha^2\right)^2
   =3\big(\mathbb E_\sigma A(U,U)\big)^2
   \le3\,\mathbb E_\sigma A(U,U)^2 .
$$
在 (19) 用 Cauchy–Schwarz 和 (20)，得到
$$
 |\mathcal I_n(N_n)|\le
    K^n n^2(n-1)!\,T\sqrt{(4n-5)!!}\, M^{n-1}
       \le K^n(n!)^2 T M^{n-1}.
                                                               \tag{21}
$$
由 (3)、(4)、(18)、(21)，左侧不足 $T$ 的总量至多为
$T\sum_{n\ge2} K^n M^{n-1}$。取 $c$ 充分小即证 (1)。

本证明中的 $M$ 展开在跨边整体较弱时可求和。对三维最近邻图的大平面，固定温度下 $M$ 至少与跨边数成正比，故 (1) 本身尚不能处理这样的删除。
