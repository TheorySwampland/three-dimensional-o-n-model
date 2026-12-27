# 只用真空级数的绝对上界

**研究推导，待复核。** 将[交替薄层](stripe.md)中三分量的混合真空 Wick 前提换成[扣去二点后的绝对估计](../fock/majorant.md#结论)。三维最近邻零场，偶周期磁化率端点取同温周期热力学极限。假设 W、$3/2<\rho<2$ 的宽二荷纪录和向外幂 $1+\delta>1$。旧路后选定的有效尺度及合格图 $q$ 保留[弱首行](../overlap/total.md#物理矩)、[两区共轭](../fock/bicolor.md#混合的逐阶公式)和上述绝对估计的试验。$W$ 为任意非负弱端，$V_q(W,f)=1$，在未动开侧读数。仍用[薄层的输入](stripe.md#输入)的 $\mathbb E_\chi,B,L,L_\gamma,K,G,U,h,\ell,x_\gamma,M$。这里不用真空混合高阶张量的值。

## 需要的两个界

取一个非负有界连续势 $v$ 和移动势 $v_b(x)=v(x-b)$，$b$ 在终点内紧区 $E$ 中变动，$\operatorname{supp} v_b\subset K\Subset\{f>0\}$。只在 $E$ 用终点权，约定 $0\le\chi\le1$。令
$$
 R_b(z)=h(b)+\sum_{k\ge1}z^k\int
       h(x_1)\prod_{i=1}^k v_b(x_i)\,U(x_i-x_{i+1})\,d\mathbf x,
                             \qquad x_{k+1}=b .
$$
若取 $R$ 的权为 $\chi$，便有 $R(z)=\int_E \chi f R_b(z)$，与[薄层输入](stripe.md#输入)一致。先要求在 $E$ 的指示权下
$$
                   \int_E f(b)R_b(t_*)\,db\le C_* e^{C_* n}        \tag{1}
$$
对固定 $t_*>0,\ C_*<\infty$ 和 $n\ge1$ 成立。

用 $\mathcal W_k(\mathbf D;\mathbf x)$ 表[正半径 (1)](../fock/majorant.md#结论)的真空矩，已扣去每份真实的二点收缩。$T=\operatorname{diag}(1,\omega,\bar\omega)$，$\omega$ 为非实三次单位根。记
$$
   a_k(b)=\frac1{k!}
       \sum_{D_1,\ldots,D_k\in\{T,\bar T\}}
            \int |\mathcal W_k(\mathbf D;\mathbf x)|
                                   \prod_{i=1}^k v_b(x_i)\,d\mathbf x ,
                      \qquad a_0=1 .
$$
第二个界为
$$
             \sup_{b\in E}\sum_{k\ge0} t^k a_k(b)
                \le C_* e^{C_* n t^2}\qquad(0<t\le t_*).          \tag{2}
$$
对一份固定势，可取 $n=1$，由上述正半径及 $a_1=a_2=0$ 得 (2)，允许常数依赖势。此时 (1) 也成立，先对开链终点求和，再从末端按局部行和积分即可。对增长的一串锥壳，以下保留 (1)–(2) 的定量依赖。

## 结论

对复对角无迹阵 $D=(\lambda T+\mu\bar T)/2$，置
$$
    A_b(z,D)=\sum_{k\ge0}\frac{z^k}{k!}
             \int\mathcal W_k(D,\ldots,D;\mathbf x)
                        \prod_{i=1}^k v_b(x_i)\,d\mathbf x .
$$
记 $d_1$ 为其首元。存在同一份随机数 $\Delta$ 满足[两侧指数矩 (2)](stripe.md#结论)，使
$$
        \boxed{\quad
    \mathbb E_\chi[e^{q_D z^2\Delta}P_D(z)]
           =\int_E \chi(b)f(b)\, A_b(z,D)\,R_b(d_1z)\,db
                \quad}                                             \tag{3}
$$
在一致小盘内成立，$q_D,P_D$ 按所引页。常数只需依赖 $C_*,t_*$ 及阵的界。$P_D$ 所含的 $\ell,x_\gamma$ 都是真实弱桥及末图真空圈的时间。本式同时适用于每份终点权。

对小实 $t$ 及**实**对角无迹 $D$，有
$$
              0<A_b(t,D)\le C e^{Cn t^2}.
$$
因而对几乎每个 $b\in E$，在一段统一的负实区间 $-c\le t\le0$ 上有 $R_b(t)\ge0$。有用之处是可在 (3) 的终点积分以前将真空压强移出。具体对 $D=\operatorname{diag}(-2,1,1)$，$0<t\le c$，有
$$
    \boxed{\quad
       \mathbb E_\chi
        \exp\{-2t\ell+t^2\Delta-Ct^3 M\}
              \le C e^{Cn t^2}\int_E\chi(b) f(b)R_b(-2t)\,db .
           \quad}                                                   \tag{4}
$$
这里不需要 $\chi$ 的光滑性。若无逐点非负性，仅知 $A_b$ 有界，直接使用右侧带号积分会有缺口。

## 用分离的二点收缩换掉行列式

按[分两区的 (3)](../fock/bicolor.md#混合的逐阶公式)用[确定薄层](stripe.md#选取有间隙的薄层)，每一步先固定两区间隙，取参数 $z\lambda,z\mu$。真空级数 $\Xi_b$ 保留自己的值。它的 $k$ 阶项就是
$$
        \frac1{k!}\int P_k(D_j(x_1),\ldots,D_j(x_k);\mathbf x)
                      \prod_{i=1}^k v_b(x_i)\,d\mathbf x,\qquad
      D_j(x)=\lambda a_j(x)T+\mu b_j(x)\bar T ,
$$
$P_k$ 是 $q$ 的未扣真空分离矩。此处去等高、近对及保留跨区余量均按所引两区公式。$a_j,b_j$ 表分区，和上文的系数 $a_k(b)$ 由自变量区别。

由[真空二点](../fock/majorant.md#结论)，$T,T$ 及 $\bar T,\bar T$ 的收缩为零，$T,\bar T$ 的收缩为 $3U^2/2$。于是 $z^2$ 项仍是 $\lambda\mu Q_j(b)$，$Q_j$ 为[跨区参考 (5)](stripe.md#选取有间隙的薄层)。逐个部分匹配展开，得
$$
  e^{-z^2\lambda\mu Q_j(b)}\Xi_b(z\lambda,z\mu)
       =\sum_{k\ge0}\frac{z^k}{k!}\int
           \mathcal W_k(D_j(x_1),\ldots,D_j(x_k);\mathbf x)
                   \prod_i v_b(x_i)\,d\mathbf x .                   \tag{5}
$$
这里每份匹配只用相隔正距的二点，未扣矩用 (3) 所引的两区非负系数。也可从 (2) 的可积性递推恢复未扣的有限阶积分。因 $\mathcal W_k$ 对各矩阵分别线性，(2) 给右端一致绝对界。薄层极限对每一 $b$、每一阶均可取，用[薄层等分 (4)](stripe.md#选取有间隙的薄层)及绝对可积性，得到 $A_b(z,D)$ 的系数。开链也用相同的体积弱星极限，对几乎每一 $b$ 取极限，绝对级数的支配函数是 $R_b(t_*)$。因此二者相乘后可以按 (1) 在终点积分。

说明[中心化余量的两侧](stripe.md#中心化余量的两侧)各个输入现在怎样取得。

1. 单区域仅用 $T$ 时，二点收缩为零，故 $\Xi_b$ 不用任何修正就有 (2) 的界。用[单位根的形式式 (1)](../fock/unity.md#逐阶公式)在小正点按非负系数求和，仍有 $\mathbb E_{\mathbf1_E} e^{c M}\le C e^{Cn}$。
2. 每步两区域在扣掉 $z^2\lambda\mu Q_j$ 后的期望系数，由 (1)、(2)、(5) 在一致小盘受 $C e^{C n}$ 控制。于是 $\Delta_j$ 的所有固定矩仍有对 $j$ 一致的上界。沿共同子列连同 $B$ 和圈、桥读数取极限，逐固定阶得到 (3)。此时只要求终点权连续，再由有限测度的唯一性得到任意有界终点权。
3. 当 $\lambda=\mu=2$，未扣前的级数有非负系数。每一固定 $j$ 的 $Q_j$ 在终点上一致有界，故由 (5) 在小正点有有限的未扣级数，先用非负项求和再乘回负指数即可。于是[正侧证明](stripe.md#中心化余量的两侧)给出 $\mathbb E_{\mathbf1_E} e^{c(\Delta)_+}\le C e^{Cn}$。在 $\lambda=2+4/\sqrt3,\ \mu=2-4/\sqrt3$ 的反向剂量上，只用已经取得的系数界和前两项，在[偶次系数的命题](saddle.md#命题)中应用。得同一 $\Delta$ 的负部指数矩。取用的各项未依赖 $\chi$，全在 $\mathbf1_E$ 测度上计算。

由两侧小指数矩及[样本级数的模界 (6)](stripe.md#每一步先扣除整份跨区二次项)，(3) 在一致小盘内是真实解析等式。

## 真空和弱桥两次应用

再固定 $b$，只在 $q$ 的真空上作上述证明。此时开桥时间取零，终点参数固定，开链级数恒为一。真空可直接使用[等高控制](../fock/height.md#联合聚点)和[跨区二访](../fock/bicolor.md#要一同记录的二访)。每个 $b$ 可另选一份薄层，因为 (5) 的极限系数由分离矩唯一确定。于是 $A_b(z,D)$ 自身就是 (3) 左端的真空版本，半径与 $b$ 无关。对实 $t,D$，$w_D(t x)>0$，小圈扣二次后的对数有绝对可和的三次界，真空乘积几乎处处严格为正。因此有 $A_b(t,D)>0$。上界直接用 (2)。

真实弱桥上的 (3) 左端也非负。取 $D=\operatorname{diag}(-2,1,1)$，在任意终点权下均如此，故 $A_b(t,D)R_b(-2t)\ge0$ 几乎处处，以上真空正性给 $R_b(-2t)\ge0$。先取可数稠密 $t$，再用 (1) 的绝对级数界取同一个满测集。由 $\operatorname{tr}D=0$，$w_D(t x)\ge1$，对 $x\le1$ 有
$$
              \log w_D(t x)-t^2 x^2\ge -C t^3 x^3 .
$$
代回 (3)，再把 $A_b$ 逐点放大，得到 (4)。
