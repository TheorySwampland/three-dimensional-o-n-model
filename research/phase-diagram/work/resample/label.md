# 半格只留两类有限标签的变温比较

研究推导，待复核。固定 $N=k+2\ge3$，偶周期立方体上自旋写成 $(x_i,z_i)\in\mathbb R^k\times\mathbb C$，$z_i=r_i e^{\mathrm i\phi_i}$，$x_i=\sqrt{1-r_i^2}\,\omega_i$。下文只从偶点自旋产生记录。与[半格记录 (1)](../inequality/half.md)相比，不精确读取任何实数，两个温度还允许使用不同标签。标签的字母表大小与盒子体积无关。精度依赖温差，结论不是固定标签的温度导数。

## 记录和结论

允许任意有限二分图 $E\sqcup O$，在无向边 $ij$ 上用 $tJ_{ij}s_i\cdot s_j$，$J_{ij}\ge0$，每行和至多 $D$。真空取零场。两个逆温度 $\beta<\theta$ 在正紧区间 $J$，记 $\delta=\theta-\beta$。有常数 $\sigma>\eta>0$ 和 $c>0$，只依赖 $N,D,J$。取 $0<\epsilon\le c\delta$。

* 将 $[0,\pi/2]$ 分成长度至多 $\epsilon$ 的相等小格。在 $i\in E$ 只报 $\alpha_i=\arcsin r_i$ 的格号 $R_i$，记相应的半径区间为 $I_i$，$\bar\alpha_i$ 为角度格的中点。
* 在 $j\in O$ 报
  $$
             A_j=\epsilon\left\lfloor
               \epsilon^{-1}\left|
                       \sum_{i\sim j}J_{ij}\cos\bar\alpha_i\,\omega_i
                                    \right|^2\right\rfloor .
  $$
  这一数也只用偶点。先用格中点代替实际角度，是为了令此标签不再限制偶点在格内的半径。零测集上任意补方向。

整表记为 $Q=(R,A)$。每点至多 $C/\epsilon$ 种标签。记低、高逆温度的两份正概率记录为 $q,q'$，对应区间和数值分别不加、加撇。允许的比较方向为
$$
 \begin{gathered}
 \forall i\in E,\qquad
       I_i'=I_i\quad\text{或}\quad e^{\eta\delta}\inf I_i'\ge\sup I_i,\\
 \forall j\in O,\qquad A'_j\le A_j+c\delta .                         \tag{1}
 \end{gathered}
$$
特别允许两表完全相同，或每个 $R_i$ 不减且每个 $A_j$ 不增。格号的次序按角度从小到大排列。

**结论。** 可以耦合这两份记录下的条件半径表，使每个样本同时满足
$$
 \boxed{\quad
       r_i'\ge e^{-\eta\delta} r_i\ (i\in E),\qquad
       \theta r_j'\ge e^{\sigma\delta}\beta r_j\ (j\in O).
       \quad}                                                       \tag{2}
$$
因此对**每一条物理边**都有 $\theta r_i' r_j'\ge b r_i r_j$，其中 $b=\beta e^{(\sigma-\eta)\delta}$。对给定半径后的单位圆周，记 $C^t_{ij}(r)$ 为边强 $tJ_{uv} r_u r_v$ 的角差余弦均值。由圆周 Ginibre 不等式，[例如 Peled–Spinka 定理 2.3](https://arxiv.org/pdf/1708.00058v3#page=13)，在 $i,l\in E$、$i\ne l$ 时有
$$
 \boxed{\quad
 \mathbb E_\theta[\Re(z_i\bar z_l)\mid q']
   \ \ge\ e^{-2\eta\delta}\mathbb E_\beta[r_i r_l C^b_{il}(r)\mid q]
   \ \ge\ e^{c_1\delta}\mathbb E_\beta[\Re(z_i\bar z_l)\mid q].
       \quad}                                                       \tag{3}
$$
常数 $c_1>0$ 可只依赖上述参数。第一步也允许任意整数角荷，外面不乘端点半径时没有 $e^{-2\eta\delta}$ 的损失。

对非负表 $h_i$ 支在 $E$，$X_i=\Re z_i$，记 $P_t(h\mid q)=\log\mathbb E_t[\exp(\sum h_i X_i)\mid q]$。同一比较给
$$
                  P_\theta(e^{\eta\delta}h\mid q')\ge P_\beta(h\mid q).
                                                                         \tag{4}
$$
这里先在零场抽半径，再取给定半径的角指数矩。角指数矩随铁磁耦合及同向非负场逐个不减，后者可接同一个额外点。(2) 保证角耦合和实际场 $h_i r_i$ 都有序。对所取耦合平均后再取对数即得 (4)。

## 偶点格内的一致比较

先在两份记录下分别再给定全部 $\omega_E$，两份方向可以完全不同，只要各自实现其表。此时先验下偶点半径在各自小格内独立，每点的密度正比于
$$
                 f(r)=r(1-r^2)^{k/2-1}.
$$
保持一个格号不动，将格内角度从一个值改到另一个值而保持复相位不动，自旋欧氏位移至多 $\epsilon$。因 $A$ 不再读取这一变化，真实权的比值在 $e^{\pm D(\sup J)\epsilon}$ 之间。固定任意一部分其它偶点的半径并将剩余量积分掉后，该点的条件分布相对于截到本格的先验也有相同的密度比振幅界。

任取非退化区间 $I\subset [0,1]$，以 $F$ 记截到该区间后 $f$ 的分布函数。在区间内部，
$$
        \frac{d}{d\log r}\log\frac{F(r)}{1-F(r)}\ge c_k>0.          \tag{5}
$$
事实上在 $r\le1/2$，或 $k\le2$ 时在整个区间，都有 $\int_{\inf I}^r f\le C_k r f(r)$。剩余情况用 $\int_r^{\sup I} f\le (1-r^2)^{k/2}/k\le C_k r f(r)$。两者各控制对数比的一项。

给密度乘以最大最小比不超过 $e^{D(\sup J)\epsilon}$ 的因子，左尾与右尾之比的对数在每点至多改变 $D(\sup J)\epsilon$。所以两侧区间相同时，两份条件分布在同一分位处的半径之比在 $e^{\pm C\epsilon}$ 之间，包含接触 $r=0$ 的首格。这一步免去了在零半径旁无限细分。取 $C\epsilon\le\eta\delta$，沿任意固定次序逐个偶点用相同的独立均匀数抽分位。区间不同时直接用 (1)，于是得到 (2) 的前一条。整个比较对先前抽出的半径没有额外要求。

## 奇点的外部向量和

现在固定所有偶点半径。置
$$
           a_j=\left|\sum_{i\sim j} J_{ij} x_i\right|^2,
       \qquad 0\le a_j\le D^2 .
$$
由角度格宽，$|a_j-A_j|\le (1+2D^2)\epsilon$。因此 $a'_j-a_j\le C_D c\delta$。奇点的外部向量和只需这个单侧界。

在温度参数 $t$ 令 $v_j=t e^{-\sigma(t-\beta)}r_j$。给定偶点的 $x$ 后，积分掉奇点的 $\omega$，先不计圆周配分。此时奇点独立，$v_j$ 在 $0<v<t e^{-\sigma(t-\beta)}$ 上的上尾权，略去不依赖 $v$ 的因子，正是
$$
       H_a(s)=s^{k/2}\Phi_{k+2}(\sqrt{as}),\qquad
       s=t^2-e^{2\sigma(t-\beta)}v^2,\qquad
       \Phi_d(u)=\int_{S^{d-1}}e^{u\omega_1}\,d\sigma_d(\omega).
$$
这由球面偶矩积分得到，参见[活动平面的上尾](../disorder/rank-two.md#两维投影的上尾)。写 $g_a(s)=\partial_s\log H_a(s)$。在所用有界范围，
$$
     0<g_a(s)\le k/(2s)+C,\quad
     g'_a(s)\le-k/(2s^2),\qquad 0\le\partial_a g_a(s)\le C.
$$
前两项可直接用[单点危险率](../inequality/half.md#单点危险率)。最后一项由
$2s g_a(s)=k+u(\log\Phi_{k+2})'(u)$，$u=\sqrt{as}$，以及 $\log\Phi$ 的凸性、偶性及二阶导数至多一得到。

在两端的 $a_j,a'_j$ 间作线性插值，斜率 $\dot a\le C_D c$。在公共支撑内，上尾权的对数沿 $t$ 求导再按 $s$ 求导，得到
$$
      2\sigma g_a(s)+2[t-\sigma(t^2-s)]g'_a(s)
                         +\dot a\,\partial_a g_a(s)\le0 .             \tag{6}
$$
先取 $\sigma>0$ 足够小，再取 $c$ 足够小。确实中项至多 $-(\inf J)k/(2s^2)$，其它两项的上界至多为 $C(\sigma+c)/s^2$。支撑上端严格递增。因此高逆温的上尾除以低逆温的上尾随 $v$ 非降。按[上尾比的加权规则](../../../ising-to-o-n/work/phase-diagram/signal.md#二上尾比与任意非降乘子)，两侧同乘任一正的连续非降函数后仍有随机序。

## 恢复角配分

奇点 $j$ 到偶点 $i$ 的圆周耦合为
$$
                  e^{\sigma(t-\beta)}J_{ij} v_j r_i .
$$
由偶点已得的比较，在固定 $v$ 下高逆温一侧的全部前系数都不减。角配分随每个 $v_j$ 不减，对数的异点混合偏导非负，高低两侧的角配分之比也随每个 $v_j$ 不减。三条均用 Ginibre 和链式法则。给定其余奇点的两套有序值，用同一低侧角配分乘子处理 (6)，再用高低乘子之比递增，便得到该点条件律的随机序。作单点有序更新，有限图上扫一遍对相应独立基律的乘积有严格正下界，故迭代给出两个联合律的有序耦合。最后按任意方式耦合最初所给的两套 $\omega_E$，积分即证 (2)。

由[端点圆周响应 (6)](../inequality/mobility.md#不在两个端点时)，$i\ne l$ 时 $C^b_{il}(r)\ge e^{c_0(\sigma-\eta)\delta} C^\beta_{il}(r)$，$c_0>0$ 一致于所有半径表，因为每行角耦合有统一上界。零关联的情形直接成立。选定 $\sigma$ 后将 $\eta$ 取得足够小，使 $c_1=c_0(\sigma-\eta)-2\eta>0$，最后减小 $c$ 满足偶点的分位要求。这就证明 (3)。

同温单表的比较不包含整个温度方向的导数。即使只剩有限标签，$\mathbb P_\theta(Q=q)$ 与 $\mathbb P_\beta(Q=q)$ 仍需分别使用。
