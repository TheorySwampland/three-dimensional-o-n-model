# 任意间距的横向投影分布

**研究推导，待复核。** 任取整数 $N\ge3$，取三维最近邻铁磁球面，逆温度在给定正紧区间 $J$。用 $\nu_{\beta,h}$ 表示沿 $X$ 的齐次正场态，$h=0$ 时指沿 $X$ 撤场所得的态。另取一根轴 $W\perp X$，$Y$ 表示与这两根轴正交的任意 $d$ 维坐标投影，$1\le d\le N-2$。令 $B$ 为含 $k$ 个任意格点的集合。记 $\pi_{\beta,h}^B$ 为 $Y_B$ 的分布。无需假设零磁化。

## 结论

对任意固定的 $\alpha<1/11,\ \gamma<3/29$，有
$$
 \boxed{\begin{aligned}
    \|\pi_{\beta,h}^B-\pi_{\beta,0}^B\|_{\rm TV}
                &\le C h^\alpha,\\
    \|\pi_{\beta',0}^B-\pi_{\beta,0}^B\|_{\rm TV}
                &\le C|\beta'-\beta|^\gamma .
 \end{aligned}}                                                       \tag{1}
$$
常数可依赖 $k,J,N,\alpha,\gamma$，不读点间距离。对固定次数的单项式测试，两个幂可以取到端点而只多付对数。这里沿用[多坐标的转动分部](../center/separation.md)，并使用[一对额外标签](virtual.md)、带噪观测及[高频协方差的记录成本](posterior.md)。带噪版本用于将末尾的记录改变换成与测试次数至多指数相关的常数，从而允许只留 $X,W$ 两根轴。总变差来自有限窗边缘密度的多项式逼近。

令 $\ell_h=\log(2/h)$，
$$
             w=(h\ell_h^2)^{1/11}.
$$
在体极限，对 $Y_B$ 的次数至多 $n$ 的任一单项式 $F$ 有
$$
 \boxed{\begin{aligned}
   |\nu_{\beta,h}F-\nu_{\beta,0}F|
         &\le C_k^{n+1} w,\\
   |\nu_{\beta',0}F-\nu_{\beta,0}F|
         &\le C_k^{n+1} \delta^{3/29}\log^{2/11}(2/\delta),
                    \qquad 0<\delta=|\beta'-\beta|\le1.
 \end{aligned}}                                                       \tag{2}
$$
以下固定 $n\ge1$。可先按各根横轴的共同反号对称，故只须处理在每一根横轴上总次数均为偶数的单项式。

## 任意少量坐标记录下的矩

在偶环面 $\Lambda$ 上工作，体积 $V$，真实场 $hX$，$0<h\le1$，记有限体积均值 $M=\mu X_i$。记录集合 $S$ 上取
$$
         U_i=Y_i+s \xi_i,\qquad s=(n+1)^{-1/2},
$$
其中 $\xi_i$ 是独立标准 $d$ 维高斯。以尖括号表示给定记录后的均值，沿用[额外一对标签](virtual.md#条件图和一对标签)的 $Z$，以及 $K,m_i=h(K\mathbf1)_i,b^a=K a,M^a$ 的记号。$a$ 是非负辅助表。记
$$
 H_{il;j}^a=\langle Z_i W_l W_j Z_a\rangle,\qquad
 T_{il;j}^a=H_{il;j}^a+\mathbf1_{\{j=l\}} b_i^a .
$$
则
$$
 \boxed{\begin{aligned}
    M_{ij}^a&\ge a_l H_{il;j}^a,\\
    H_{il;j}^a&\le 2[b_i^a K_{lj}+b_l^a K_{ij}],\\
    M_{ij}^a&\ge c\,m_i^3 m_j\qquad(a\ge h\mathbf1).
 \end{aligned}}                                                       \tag{3}
$$
首式只留 $a_l W_l$。对第二式，在有记录惩罚的模型上加 $\epsilon W_v$。用实场比较
$\operatorname{Cov}(W_i,W_l)\le\langle Z_i Z_l\rangle$，
右边为只计普通边的标记路。$\epsilon=0$ 时取等，比较二次项即得 $M_{il}^v\le(Kv)_i(Kv)_l$，和[标记路的实场比较](virtual.md#实场比较及标签)相同。取 $v=a+u e_j$，$u>0$，只保留 $uH_{il;j}^a$ 后优化。第三式是[实际场的同点下界和二阶主子式](modulus.md#有限体积的目标)。

在 $l\notin S$ 的条件图有
$$
                        H_{il;l}^a\ge c b_i^a .                      \tag{4}
$$
可直接用下述删路展开。给定除 $X,W$ 以外的全部坐标，平面半径为 $r$。标记 $Z_i Z_q$ 的路按从 $i$ 到 $q$ 的格步列 $\omega$ 分组。路可自交，含两端，$v_x$ 为经过 $x$ 的次数。删去所用的边及配对，在原条件配分分母不动时，每条路留下因子
$$
       \prod_{e\in\omega}J_e\ \prod_x\frac{r_x^{2v_x}}{2^{v_x}v_x!}
$$
和半径 $r_x\sqrt{D_x}$ 的未归一化圆周积分，$D_x$ 独立，$v_x>0$ 时取 $\operatorname{Beta}(1,v_x)$，否则为一。确实路的顺序标号消去边副本的降阶乘，路外 $b_x$ 对的分母用 $\mathbb E D_x^{b_x}=b_x!v_x!/(v_x+b_x)!$ 恢复。这与[实际配对的分母分解](../../../ising-to-o-n/work/uniform-phase-diagram/arm/conditional.md#一两条路都避开场)相同。插入任意只读 $W$ 的多项式仍用同一展开，余图中所有 $W$ 读数都带缩后的半径。

为见 (4)，在 $b_i^a$ 的 $Z_i Z_q$ 图给 $l$ 处添加一对彼此直接配对的 $W_l$ 腿。原图在该点有 $c_l$ 对时，相对代价是 $r_l^2/(2+2c_l)$。$l$ 未记录，故 $r_l^2\ge1/2$ 且 $c_l$ 有界的图占 $Z_i Z_q$ 质量的固定比例。证明同[单点费用 (5)](modulus.md#对角的单点费用)，此处把加倍入射参数的点由 $i$ 换成 $l$。$l$ 与两个端点均不相同时，偶源符号展开的 $\tanh$ 比值仍只涉及其入边，保持一致上界。按非负 $a_q$ 求和即得。

另有对任一单项式 $P(W_B)$ 的界
$$
           |\langle Z_i Z_a W_j P(W_B)\rangle|
                         \le\sum_{l\in B} H_{il;j}^a .              \tag{5}
$$
确实先删路，在每份余圆周图上固定绝对值，$W$ 符号是无场铁磁 Ising。按开簇给公平号，$j$ 所在簇若不含任何 $P$ 中的点则贡献为零，否则在乘积中只留 $W_j$ 与所遇的一枚 $W_l$ 的模，其余模至多一。对可能的 $l$ 求和即可。有 $j\in B$ 时也包含长度零的选取。单独一个没有 $W_j$ 的多项式单项的相应绝对值至多为 $b_i^a$。

## 用带噪多项式读取原读数

暂取一批互不相交的点组，每组至多 $k$ 点。用 $F_B$ 表示各组的上述单项式，允许零。$S$ 取其中若干整组的并，$a$ 在 $S$ 上严格正。则
$$
   \operatorname{Var}_\mu\sum_{B\subseteq S} F_B
       \le C_k^{n+1}\!\!\sum_{B\subseteq S}\sum_{i,l\in B}\sum_{j\in S}
           \mathbb E\left[
             (1+\max_{x\in B}|U_x|)^{2n}
                         \frac{(T_{il;j}^a)^2}{M_{ij}^a}\right].       \tag{6}
$$

先对各单项式逐变量作反向的高斯卷积。把 $y^q$ 换成
$$
        \sum_{b=0}^{\lfloor q/2\rfloor}
          \frac{q!}{(q-2b)!\,b!}(-s^2/2)^b\,u^{q-2b}.
$$
所得 $F_B^\#(U_B)$ 在给定原自旋后均值恰是 $F_B(Y_B)$，由生成函数 $e^{t u-s^2 t^2/2}$ 即得。系数模和至多 $\exp(s^2 n^2/2)$，用 $q!/(q-2b)!\le q^{2b}$ 后相乘。原方差由估计量的方差控制。

对记录的光滑测试 $\psi$，$\mathcal L=-\rho^{-1}\sum_{i\in S}\nabla_i\cdot(\rho b_i^a\nabla_i)$，$\rho$ 为记录密度。有
$$
     \mathbb E(\mathcal L\psi)^2\ge
          \mathbb E\sum_{i,j\in S}M_{ij}^a\|\nabla_i\nabla_j\psi\|_{\rm HS}^2 .
                                                                         \tag{7}
$$
这是[部分表的二阶分部 (7)](virtual.md#从完整表到部分表)的向量形式。按[多坐标的旋转](../center/separation.md#记录与转动)，取 $\delta Y_i=w_i W_i,\ \delta W_i=-w_i\cdot Y_i$，$w_i=\nabla_i\psi$，把散度代替原一维导数，$g_i=\operatorname{div}_i w_i+\sum J_{ik}(w_i-w_k)\cdot Y_k$。第二次分部仍用一对 $Z$ 标签，在此旋转中不动。边权的二次项中只有 $-J_{ij}|w_i-w_j|^2 W_i W_j$ 含 $W$，其余乘 $W_a^2-Z_a^2$ 后抵消。给定带噪记录对应惩罚强度 $1/(2s^2)$，故同一比较得到 (7)，像稠密性也与该页相同。

令 $\eta_i$ 是另一组独立标准实高斯，$T_j'=W_j+s\eta_j$。按每根 $Y^\alpha$ 分别与 $W$ 共同旋转，同时让 $\xi^\alpha,\eta$ 作相同旋转。生成元 $D_\alpha$ 满足 $D_\alpha U_i^\alpha=T'_i,\ D_\alpha T'_i=-U_i^\alpha$。对 $i\in B$，$\partial_{i\alpha}F_B^\#$ 在相差 $\pi$ 的两角时反号。取零均值原函数 $P_{i\alpha}$ 满足
$D_\alpha P_{i\alpha}=-\partial_{i\alpha}F_B^\#$，可用[旋转积分](../center/separation.md#记录与转动)。$P_{i\alpha}$ 是 $U_B,T'_B$ 的次数至多 $n$ 的多项式，系数模和至多 $C^{n+1}$。这是因为单位三角函数替换至多每次增加二倍，积分因子有界。

由分部和共同旋转，
$$
 \begin{aligned}
  \mathbb E[F_B^\#\,\mathcal L\psi]
    &=\sum_{i\in B,\alpha}
           \mathbb E[Z_i Z_a(\partial_{i\alpha}F_B^\#)\,\partial_{i\alpha}\psi]\\
    &=\sum_{i\in B,\alpha,j\in S}
           \mathbb E[Z_i Z_a T'_j P_{i\alpha}\,\partial_{j\alpha}\partial_{i\alpha}\psi].
 \end{aligned}
$$
给定记录，将 $T'_j$ 的 $W_j$ 部分按 (5) 控制，含 $\eta_j$ 的部分只有 $j\in B$ 才保留，可用 $b_i^a$ 控制标记读数。展开 $T'_B$ 时，次数至多 $n+1$ 的 $s\eta$ 乘积的绝对矩至多 $C^{n+1}$，由高斯矩及 $s=(n+1)^{-1/2}$。因此各条件系数的模至多
$$
           C_k^{n+1}(1+\max_{x\in B}|U_x|)^n\sum_{l\in B} T_{il;j}^a.
$$
再用加权 Cauchy、(7) 及像稠密性，即得 (6)。

## 以整组为单位抽样

在一批互不相交的点组上工作，缺点补成单点组且测试取零。以概率 $p$ 独立抽每组，令 $S$ 为抽到的点组之并。置 $t=h/p$，$a_S=h\mathbf1+t\mathbf1_S$，$a_{B,C}$ 表示将组 $B,C$ 强制加入后对应的源。记 $B_i$ 是 $i$ 所在组。对 (6) 用随机抽样的方差凸性，按 $B,C$ 是否相同取出包含概率，再撤去这两组的记录，有
$$
 \frac hV\operatorname{Var}_\mu\sum_B F_B
    \le \frac{C_k^{n+1}}V \mathbb E
      \sum_{i}\sum_{l\in B_i}\sum_j
       (h+t\mathbf1_{\{B_i=B_j\}})
                     \frac{(H_{il;j}^{a_{B_i,B_j}})^2}{M_{ij}^{a_{B_i,B_j}}}
         \,\mathbf1_{\{i,j\notin S\}} .                              \tag{8}
$$
确实，给定旧记录时每个新增记录只改动权重
$\exp((U_x\cdot Y_x-|Y_x|^2/2)/s^2)$。因此各个条件矩至多付
$\exp(C\sum_{x\in B\cup C}(1+|U_x|)/s^2)$
的相对因子，因为全表外投影给定后的矩非负。与 (6) 中的 $2n$ 次多项式一同平均，仍至多 $C_k^{n+1}$，用 $|Y_x|\le1$、高斯指数矩及 $s^2=1/(n+1)$ 即可。撤回后 $l\notin S$，(4) 把 $T_{il;j}^a$ 控制在 $C H_{il;j}^a$ 内。经过上述处理，右侧才回到未强制的抽样，$p\le1/2$ 时只多出至多四倍。

使用[抽样上尾 (7)](modulus.md#两个抽样上尾)的证明，将其中的每个确定权换为相应整组之和除以 $k$，新增两组的费用也至多 $2kt$。则对所有 $j$ 有
$$
       b_i^{a_{B_i,B_j}}\le C_k(m_i+t\ell_h)+\epsilon_i,\qquad
              \mathbb E\epsilon_i^2\le C_k h^{20}.                  \tag{9}
$$

### 记录的熵估计

本节允许所取的点组分割不具平移不变性。$S$ 与原自旋独立，平均大小为 $pV$。在[记录的信息量](posterior.md#记录的信息量)中，条件于 $X_i$ 或 $W_i$ 时，可见投影的单点密度换为半径 $\sqrt{1-x^2}$ 的 $d$ 维球上的密度，单位半径时正比于
$(1-|y|^2)^{(N-d-3)/2}$。最低指数为 $-1/2$，故对数仍可积。加独立噪声按数据处理只会减小互信息。于是 (2) 的两种单轴熵均有 $CpV$ 上界。

令 $E_i=\{|m_i-M|>M/2\}$，$P_0=pM^{-6}\ell_h^2$。有
$$
  \frac1V\sum_i\mathbb E[(M^2+m_i^2)\mathbf1_{E_i}]
                              \le C M^2 P_0+o_V(1).                 \tag{10}
$$
这用[均值的块差](posterior.md#条件均值的短程和长程部分)，对偏差 $q\in[M/2,1]$ 取块边长 $C q^{-2}\log(2/p)$ 后积分尾概率。无平移不变性时先对 $i$ 平均，每个固定路径的位移在此平均下仍只使用全图梯度平方和。

若 $p\ge h,\ t=h/p\le M$，则
$$
       \frac hV\mathbb E\sum_{j\colon m_j\le 2M}\sum_i K_{ij}^2
                   \le C M p^{1/3}+o_V(1).                          \tag{11}
$$
事实上对[带权平方和 (7)](posterior.md#带噪记录及带权平方和)取 $r=p^{1/3}$，其首行已给出 $(P K)_{ij}$ 的费用，乘回 $m_j+t\le3M$ 即可。对低频，使用 $h K\preceq\operatorname{diag} m$，得到
$$
       h\sum_{ij}\frac{(Q K)_{ij}^2}{m_j+t}\le\operatorname{tr}(Q K Q).
$$
右侧取均值除以体积为 $O(r)+o_V(1)$。

### 积分前的方差

取 $t=w^3,\ p=h/t=w^8/\ell_h^2$，$h$ 充分小。先设 $M\ge w$。若 $i,l,j$ 都在各自 $E$ 的补集，且 $\epsilon_i,\epsilon_l\le M$，由 (3)、(9) 得 (8) 中的商至多为
$$
                       C_k M^{-2}(K_{lj}^2+K_{ij}^2).
$$
对非同组项用 (11)，同组用 $K\le1$。于是 (8) 乘 $M$ 后，此部分至多为
$$
            C_k^{n+1}(p^{1/3}+t/M)+o_V(1).
$$
其余情况都可用商至多 $H/t$。先按 (3)、(9) 把 $H$ 上估成
$$
      C_k[(m_i+M)K_{lj}+(m_l+M)K_{ij}]
                  +C(\epsilon_i K_{lj}+\epsilon_l K_{ij}).
$$
对 $\epsilon$ 项及 $\epsilon_i>M$ 或 $\epsilon_l>M$ 的小概率费用用 (9)、$h\sum_j K_{ij}\le1$ 即可，合计至多 $C_k^{n+1} h^4$。若 $E_i$ 或 $E_l$ 发生，先对 $j$ 求和，用 $h\sum_j K_{ij}=m_i$。这给 $C_k(M^2+m_i^2+m_l^2)/t$ 的上界。同组额外 $t$ 的项在 $K\le1,\ t\le M$ 下也被其控制。对这一上界用 (10)，注意 $m_l^2\mathbf1_{E_i}\le C M^2\mathbf1_{E_i}+m_l^2\mathbf1_{E_l}$，另一个方向同理。最后若仅 $E_j$ 发生，先对 $i,l$ 求和，两种 $K$ 的列和乘 $h$ 均至多 $k m_j$，故同样受 (10) 控制。由此得到
$$
    \frac{M h}V\operatorname{Var}_\mu\sum_B F_B
        \le C_k^{n+1}
                [p^{1/3}+t/M+M^3P_0/t+h^4]+o_V(1)
        \le C_k^{n+1} w^2+o_V(1).
$$
此处 $M^3P_0/t=w^5/M^3$。对 $M<w$ 时用[隐去平面的原投影方差](../../../ising-to-o-n/work/center-kernel/projection.md#一模型和结论)，$h V^{-1}\operatorname{Var}\sum_B F_B\le C_k^{n+1}M$，因为测试梯度至多 $n$。因而对所有 $M$ 均有
$$
   \frac hV\operatorname{Var}_\mu\sum_B F_B
                    \le C_k^{n+1} w+o_V(1),\qquad
   \frac{M h}V\operatorname{Var}_\mu\sum_B F_B
                    \le C_k^{n+1} w^2+o_V(1).                       \tag{12}
$$
所有误差在 $h$ 的正紧区间一致趋零。将固定点集 $B$ 的平移按相交图着色，至多 $k^2+1$ 批互不相交的组。方差平方根三角给所有平移和的同一估计。

## 两个参数和总变差

利用平移不变、纵横比较和[全温区键能方差](../../../ising-to-o-n/work/uniform-phase-diagram/arm/thermal.md#结论)，对有限体积单个平移得
$$
    h|\partial_h\mu F|\le C_k^{n+1} w+o_V(1),\qquad
    |\partial_\beta\mu F|\le C_k^{n+1} h^{-5/6}\sqrt w+o_V(1).
$$
先在固定正场紧区间积分，再送体积极限。撤场时用[正场选态](../../../ising-to-o-n/work/continuity/face.md)及 $\int_0^h w(s)\,ds/s\le C w(h)$，得到 (2) 首行。比较两个温度用 $h=\delta^{33/29}$，在中间的正场段用第二个导数界，恰得 (2) 次行。较大的固定场和温差可调整常数。

最后，相对各点投影先验的乘积测度，两种边缘密度均可被次数 $\le 2q$ 的多项式一致逼近，误差至多 $C_k^{q+1}/q!$。确实在给定 $B$ 外自旋时只须对 $B$ 内和相接的有限条边、场的指数截断到第 $q$ 项，局部作用绝对值及归一化倒数有一致上界。每点剩余坐标按半径 $\sqrt{1-|Y_i|^2}$ 的球面平均，只留下偶次齐次项，得到 $Y_B$ 的多项式。再平均外自旋即可，常数不读各点间距。

对投影先验乘积下二次范数为一的次数 $\le2q$ 的任一多项式，系数模和至多为 $C_k^{q+1}$。取球内的一小立方体，密度有正下界，故该多项式在积立方体上的二次范数有界。在每一坐标展开成归一 Legendre 多项式，其系数模和的指数上界由三项递推即得。按 Cauchy 及固定维数的项数得所述界。于是对两密度差的次数 $\le2q$ 的正交投影取二次范数，可用 (2) 控制。余项二次范数用前段的逼近。若记 (2) 右边去常数后为 $x$，则
$$
    \|\pi-\pi'\|_{\rm TV}\le C_k^{q+1}\left(x+\frac1{q!}\right).
$$
取 $q=\lceil 2\log(1/x)/\log\log(1/x)\rceil$，右侧为 $x^{1-o(1)}$，证毕。

(1) 比较的都是平移不变的正场态及沿同一方向撤场的态。它没有给任意边界的同一比较，也没有恢复所有坐标的联合律。
