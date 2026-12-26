# 两端独立改变时的真实输运面积

**研究推导，待复核。** 在两种端权之间分别插值。取每个参数方向上解加权 Poisson 方程得到的真实速度，则每个柱内带上两份速度的 Gram 行列式都有一个下界。这里与[高斯后验的容量估计](../response/capacity.md)不同，所用变量只有真实自旋。相对于[受 Gibbs 更新限制的单参数长度](../../../ising-to-o-n/work/center-kernel/length.md)，本页需要特定的双参数填充，并同时限制两份速度在带上的线性相关性。

## 有限图

在同一张有限球面图上取两端可分别改变的正光滑权
$f_u,g_v$，$0\le u,v\le1$。设关于参数也光滑且一端的权只读自己端上的自旋。中间是宽度 $L$ 的共同柱。记 $\mu=\mu_{u,v}$ 为归一化后的全图律，$\mathcal Z(u,v)$ 为配分。允许在两端外各保留相应的外接部分。置
$$
   F=\partial_u\log f_u,\qquad G=\partial_v\log g_v,\qquad
   c=\operatorname{Cov}_\mu(F,G)=\partial_u\partial_v\log\mathcal Z .
$$
在内部只用有界度及相邻层之间的真实作用 $J_{ij}x_i\cdot x_j$，$0\le J_{ij}\le\beta$。在全图的乘积球面上记
$$
     \mu(dx)=e^{-V(x)}\,d\sigma(x),\quad
     \mathcal L h=\Delta h-\langle\nabla V,\nabla h\rangle ,
       \qquad
     a=\nabla(-\mathcal L)^{-1}(F-\mu F),\quad
     b=\nabla(-\mathcal L)^{-1}(G-\mu G).
$$
逆在零均值子空间上取。每个有限图上的密度光滑严格正，故由紧流形上的椭圆理论可用光滑解。对每个固定测试 $h$ 有
$\partial_u\mu h=\mu\langle a,\nabla h\rangle$，另一方向用 $b$。任何其它满足同一式的平方可积速度都只多一个与全部梯度正交的场，故 $a,b$ 分别为全图的最小平方速度。下文限制到带后不再作第二次极小化。

取互不触及端权的连续 $R$ 层为 $\mathcal B$，$R\ge4$。令
$$
   H_{\mathcal B}
       =\sum_{i\in\mathcal B}\mathbb E_\mu
         \begin{pmatrix}|a_i|^2&a_i\cdot b_i\\
                          a_i\cdot b_i&|b_i|^2\end{pmatrix}.
$$
则
$$
      \boxed{\qquad
               R^2 |c|\le C_\beta\sqrt{\det H_{\mathcal B}} .
              \qquad}                                                \tag{1}
$$
常数还可依赖固定度数上界。特别若 $c\ne0$，在每个这样的带上 $a,b$ 都不能以确定性系数线性相关。对于
$$
              q=\log\frac{\mathcal Z(0,0)\mathcal Z(1,1)}
                                {\mathcal Z(0,1)\mathcal Z(1,0)}
$$
必有
$$
      \int_0^1\!\!\int_0^1\sqrt{\det H_{\mathcal B}}\,du\,dv
                              \ge C_\beta^{-1} R^2 |q|.              \tag{2}
$$
因而若[固定中心异常要求的交比](../centerstep/posterior.md#保留对数交比所需的投影距离)有 $q\ge c_0 L\log L$，在任一固定比例的内带上右侧都至少为 $c' L^3\log L$。

## 每个切口的交错积

用切向量场上的双线性型
$$
      \mathcal E(A,B)=\mathbb E_\mu[
       \langle\nabla A,\nabla B\rangle_{\rm HS}
                       +\langle A,(\mathrm{Ric}+\nabla^2 V)B\rangle].
$$
由[加权散度平方](witten.md#空间块内的热流)，$\mathcal E$ 非负。对梯度向量场，球面 Ricci 交换式或同一散度分部给
$$
       \mathcal E(a,A)=\mathbb E_\mu\langle\nabla F,A\rangle,\qquad
       \mathcal E(b,A)=\mathbb E_\mu\langle\nabla G,A\rangle.
$$
特别 $\mathcal E(a,b)=c$。对不同格点 $i,j$，整个双线性型中涉及 $A_i,B_j$ 的项仅来自 $\nabla^2 V$。在共同柱内部只有最近邻可有此项，且为 $-J_{ij}\mathbb E_\mu A_i\cdot B_j$，因为各场已经切向。

令 $P$ 是保留切口左侧的格点投影，切口把两种端权分开。于是
$\mathcal E(a,Pb)-\mathcal E(Pa,b)=c$，展开即为
$$
       \boxed{\quad
         \sum_{\substack{i\text{ 在左},\,j\text{ 在右}\\i\sim j}}
            J_{ij}\mathbb E_\mu(a_i\cdot b_j-b_i\cdot a_j)=c .
            \quad}                                                  \tag{3}
$$
对每个切口都是同一个值。若用任意两组确定系数组合 $a,b$，左侧按系数矩阵的行列式变化。

## 在带内绕一次

取支撑在 $\mathcal B$ 的两个逐层常数表 $\chi,\eta$，在带内首尾层为零。对任意 $A$ 属于 $a,b$ 的线性张成，$\mathcal E(A,\chi^2 A)=0$，因为测试不读两端的向量分量。相减得到
$$
          \mathcal E(\chi A,\chi A)
             =\sum_{i\sim j}J_{ij}(\chi_i-\chi_j)^2
                                          \mathbb E_\mu A_i\cdot A_j .
$$
此处每条无向边只计一次，端权引入的额外项已经消去。另一方面
$$
     \mathcal E(\chi a,\eta b)-\mathcal E(\eta a,\chi b)
              =-c\sum_k(\chi_k\eta_{k+1}-\eta_k\chi_{k+1}),          \tag{4}
$$
其中 $k$ 是层号。因为只有相邻层的项保留，再用 (3) 即得。

令 $k=0,\dots,R-1$，取
$$
              \chi_k=1-\cos(2\pi k/(R-1)),\qquad
              \eta_k=\sin(2\pi k/(R-1)).
$$
两组近邻差至多 $C/R$，(4) 中的和的绝对值为
$(R-1)\sin(2\pi/(R-1))$，在 $R\ge4$ 时有统一正下界。于是用 $\mathcal E$ 的 Cauchy 不等式，得到
$$
        R^2 |c|\le C_\beta
          \left(\sum_{i\in\mathcal B}\mathbb E_\mu |a_i|^2\right)^{1/2}
          \left(\sum_{i\in\mathcal B}\mathbb E_\mu |b_i|^2\right)^{1/2}.
$$
由于 (4) 左侧交错，换 $b$ 为 $b-\lambda a$ 不变。令右侧最小即得 (1)。若第一份速度在带上为零，则已经有 $c=0$。最后按两个参数积分得 (2)。

## 两个热流谱值的必要条件

端权取 $f_u=f_0\exp(u F)$、$g_v=g_0\exp(v G)$，$F,G$ 为各端的对数权差。对普通长短端有
$\operatorname{osc}F+\operatorname{osc}G\le C_\beta S$，$S$ 为截面点数，因为只有各自接入边与公共段接触。每个参数下在全图的标量热流 $-\mathcal L$ 上，取包含 $F-\mu F,G-\mu G$ 的任一不变闭子空间，限制到零均值，前两个特征值按重数记为 $\lambda_1,\lambda_2$。例如，对普通自由柱可取内部正交不变函数。若该空间只有一个维数则 $c$ 由 (1) 为零，下文只考虑维数至少二的情形。

写 $C_{FG}$ 为两个端权读数的协方差矩阵。将 $H_{\mathcal B}$ 增为全图 Gram 阵，只会增加行列式。全图阵是 $F-\mu F,G-\mu G$ 在 $(-\mathcal L)^{-1}$ 下的 Gram 阵。由二阶外幂的范数，或按正交特征基展开二阶子式，有
$$
                  \det H_{\mathcal B}
                      \le\frac{\det C_{FG}}{\lambda_1\lambda_2}.
$$
沿 $u$ 积分 $\operatorname{Var}F$，得到端点的 $F$ 均值之差，至多为 $\operatorname{osc}F$，沿 $v$ 对 $G$ 同理。因此 $\int_0^1\int_0^1\sqrt{\det C_{FG}}\,du\,dv\le C_\beta S$。由 (2)，$q\ne0$ 时至少有一组参数满足
$$
                    \sqrt{\lambda_1\lambda_2}
                           \le \frac{C_\beta S}{R^2 |q|}.
$$
对长宽同阶的柱及 $R\asymp L$，在上述中心异常下右侧为 $O(1/(L\log L))$。本页没有排除这样的谱值，也没有把带内的两种真实速度替换成任意指定的线性响应。

## 一个指定的混合律

另取 $q\ge1$ 并写 $\epsilon=e^{-q/2}$。用正常数分别重标两份左权及两份右权，使四个配分成为
$$
 \begin{pmatrix}\widetilde{\mathcal Z}_{00}&\widetilde{\mathcal Z}_{01}\\
                 \widetilde{\mathcal Z}_{10}&\widetilde{\mathcal Z}_{11}\end{pmatrix}
                      =\begin{pmatrix}1&\epsilon\\ \epsilon&1\end{pmatrix}.
$$
这是行列缩放，因交比相同而可行。若左右由柱反射对应，则两端的第 $a$ 份权都乘 $\mathcal Z_{aa}^{-1/2}$ 即可。取两个端权为 $\tilde f_0+\tilde f_1$ 及 $\tilde g_0+\tilde g_1$，由此给出的全图律记为 $\mu$。它是四个真实图律 $\mu_{ab}$ 按上表混合后归一化的结果。下面的热流都取这一个混合律，未给出单个自由图的热流估计。

把两端标签 $0,1$ 记成 $+1,-1$。给定全图自旋后两标签独立，条件均值分别为
$$
       F=\frac{\tilde f_0-\tilde f_1}{\tilde f_0+\tilde f_1},\qquad
       G=\frac{\tilde g_0-\tilde g_1}{\tilde g_0+\tilde g_1}.
$$
这仍是前面的参数导数，局部取指数插值即可。二者均值为零，且
$$
          c=\mu(FG)=\frac{1-\epsilon}{1+\epsilon}=\tanh(q/4),\qquad
          \det C_{FG}\le 1-c^2\le4\epsilon .
$$
代入 (1) 及全图外幂估计得
$$
              \boxed{\qquad
                 \lambda_1\lambda_2\le C_\beta R^{-4}e^{-q/2}.
                   \qquad}                                        \tag{5}
$$
若两端反射对应，改用 $(F+G)/\sqrt2,(F-G)/\sqrt2$，它们分别在反射偶、奇扇区，方差至多为 $1+c,1-c$。用两份全图 Gram 对角项的乘积估计带内行列式，(5) 左侧还可换成这两个扇区各自的首个非常数特征值之积。普通长短自由端可同时限制在内部正交不变函数内。

对总质量零的光滑符号测度 $\nu$，记
$\|\nu\|_{-1,\mu}^2=\mu|\nabla(-\mathcal L)^{-1}(d\nu/d\mu)|^2$。
按标签展开有
$$
      (F+G)\mu=\frac{\mu_{00}-\mu_{11}}{1+\epsilon},\qquad
      (F-G)\mu=\frac{\epsilon(\mu_{01}-\mu_{10})}{1+\epsilon}.
$$
因此无需反射对称也有
$$
   \|\mu_{00}-\mu_{11}\|_{-1,\mu}
   \ \|\mu_{01}-\mu_{10}\|_{-1,\mu}
          \ge 2 C_\beta^{-1} R^2\, c\,(1+\epsilon)^2/\epsilon .
                                                                    \tag{6}
$$
这里的常数沿用 (1)。两个范数的平方积分都可以只计所选带内的梯度分量，Poisson 方程仍在全图上解。

## 单独控制偶扇区

继续用同一混合律，设每层点数至多为 $S$，带宽 $R\ge C\log(2S)$。利用[生长截面](../../../ising-to-o-n/work/center-kernel/ramp.md#五整个带上的确定测试)，可以只用端标签直接构造一个带测试 $H$，满足
$$
     |H|\le1,\qquad \mu H=0,\qquad
          \mu H^2\ge c^2,\qquad
          \mu|\nabla H|^2\le C_\beta(1-c^2)/R^2 .                    \tag{7}
$$
若柱与带都反射对称，可选 $H$ 为偶函数。因此该扇区的单个谱值至多为 $C_\beta e^{-q/2}/R^2$。此式和 (5) 都是上界，不能相除得到奇扇区的上界。

记左右符号标签为 $A,B$。令 $U$ 为从带的右端向左生长的已读集，含整段右边，左边端权还在未读侧，$H_U=\mathbb E(A\mid x_U)$。可将读数 $B$ 也加入条件而不改变它，因为右端权只读已知自旋。因此
$$
     \mu H_U=0,\qquad
     \mathbb E H_U B=\mathbb E AB=c,\qquad
                 c^2\le D(U):=\mu H_U^2\le 1 .
$$
$H_U$ 只读内边界。对任一内边界点 $i$，微分时只有由它出发的出边发生作用，故
$$
     \nabla_i H_U
       =\sum_{j\sim i,\ j\notin U}
          J_{ij}\Pi_i\mathbb E[(H_{U\cup\{j\}}-H_U)x_j\mid x_U].
$$
$\Pi_i$ 为正交投至切空间。用条件 Jensen、度数界及条件期望正交性得
$$
       \mu|\nabla H_U|^2
          \le C_\beta\sum_{i\in U,\ j\notin U,\ i\sim j}
                                   [D(U\cup\{j\})-D(U)].
$$

开始时已读带中间偏左的一层及其右侧，因此右半带全部已读，内边界留在左半带。每条出边独立以速率一加入其外点，至读到带最左一层或时间 $c_0R$ 时停止，记停时为 $\tau$。若提前读到最左一层，则从初始层沿一条长度 $d\ge R/4$ 的路有依次触发。按路并集计数，其概率至多为
$\sum_{d\ge R/4} S(\deg_{\max} e c_0R/d)^d$，取 $c_0$ 充分小得 $M=\mathbb E_{\rm cut}\tau\gtrsim R$。右侧增量和正是 $D$ 的跳跃生成元，故
$$
          \mathbb E_{\rm cut}\int_0^\tau
                    \mu|\nabla H_{U_t}|^2dt\le C_\beta(1-c^2).
$$
每点从加入到不再属于内边界的时间期望至多为度数上界。取
$H=M^{-1}\mathbb E_{\rm cut}\int_0^\tau H_{U_t}\,dt$，逐点在该时间集用 Cauchy 后相加即得 (7) 的能量界。它与 $B$ 的相关仍为 $c$。在反射情形下，记反射像为 $\check H$。因 $\check H$ 只读右半带，故在每个 $U$ 上都可测，且由反射对称性有
$$
         \mu(H_U\check H)=\mathbb E(A\check H)=\mathbb E(BH)=c .
$$
因此 $\mu(H\check H)=c$，用 $(H+\check H)/2$ 代替 $H$ 后方差至少为 $(c^2+c)/2\ge c^2$，能量只会下降。
