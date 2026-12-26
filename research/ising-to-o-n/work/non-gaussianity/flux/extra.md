# 双报告的逐块精度与远处协方差

**研究推导，待复核。** 三维零场最近邻球面，固定有限 $N\ge3$，最大磁化为零。用[局部方形](../nullcone/local.md#定量的有限区域条件)的外界 $\sigma$ 及[信噪分解](heat.md)。边长记 $L$，$A=L^2$，$-1\le t\le0$。以下的精度随机数独立于自旋，给定这些数后所有观测仍是实的。

## 保持原键不变

引入一份二维实指标，逐点选两向量 $a_i,b_i$，满足
$$
      |a_i|^2=\beta e^{-2t}\lambda_i,\quad
      |b_i|^2=\beta e^{2t}\lambda_i,\quad
      a_i\cdot b_i=\beta,\qquad 2\le\lambda_i\le3.
$$
可从 $t=0$ 的固定向量分别乘 $e^{-t},e^t$。每点观察
$$
      Y_i=X_i+\xi_i,\qquad
      X_i=a_i\otimes s_{0,i}+b_i\otimes s_{1,i},\qquad
                       \xi_i\sim\mathcal N(0,I_{2N})
$$
且噪声独立。$J$ 同时作用在两份记录的同一内部平面。由于交叉内积正好为 $\beta$，给定双报告后两侧仍独立。

在整个有限周期横截面上也可逐点选这些向量。保留[归一荷态](../nullcone/kinetic.md#整步的梯度恒等式)的 $D_t,u_t,E_q$，全时参数按相同倍数延拓。则
$$
       -\tfrac12(\log D_t)'=\mathbb E|\nabla u_t|^2,\qquad
       \int_{\mathbb R}\mathbb E|\nabla u_t|^2\,dt=E_q,
                \qquad D_t\ge e^{-2E_q}.
$$
原半积分中只须换成 $(a_i\cdot Y_i)\cdot s_i$ 并减 $|a_i|^2/2$，右半同理。两边仍按正反 Mehler 方程演化。$t\to-\infty$ 左端由 $a_i\cdot Y_i/|a_i|^2$ 恢复，$t\to+\infty$ 时 $a_i\cdot Y_i\to\beta s_{1,i}$，故两端极限仍为 $1,e^{-2E_q}$。这里**不用** $D_0=e^{-E_q}$，因为同一报告两侧的半积分可能不同。特别在 $[-1,0]$ 中选时刻和[荷态密度比](../nullcone/bias.md#割上改权的回拉)都仍可用。$u_t$ 的电荷是共同转动两份报告的电荷，因为半积分仍等变。

## 结论

回到给定真实外界的方形，取 $L$ 为二的幂。把方形分为边长 $r$ 的小方，$r$ 亦为二的幂，$1\le r\le L$。存在一份随机表 $\lambda$，不随 $t$ 和下述 $u$ 变化，使得对 $0<u\le1$，
$$
      C(u)=\operatorname{Cov}(X\mid\sigma,\lambda,\sqrt u\,X+\zeta),
          \qquad \zeta\sim\mathcal N(0,I_{2NA})
$$
满足
$$
 \boxed{\quad
     \mathbb E\|C(u)\|_{\rm HS}^2\le \frac{C A}u,\qquad
     \mathbb E\!\!\sum_{i,j\ \text{在不同小方}}
                       \|C_{ij}(u)\|_{\rm HS}^2
                  \le\frac{C A\log^6(2L)}{u^2r}.
            \quad}                                                  \tag{1}
$$
期望包括精度表、实际外界和观测。可以对所有二进划分同时用这一张表。第二项控制的是**给定全部报告后**协方差的平方，未把它换成对报告平均后的平方。

把点的两横坐标分别从零开始按二进写出，共 $m=2\log_2L$ 位。以 $d_j(i)$ 记第 $j$ 位，取相互独立的 $[0,1]$ 上均匀数 $U_*,U_{j,0},U_{j,1}$，置
$$
           \lambda_i=2+\tfrac12 U_*+
                   \frac1{2m}\sum_{j=1}^m U_{j,d_j(i)} .
$$
$L=1$ 时去掉末项。

## 逐位积分

写 $T_i=(s_{0,i},s_{1,i})$，$D_0=\operatorname{diag}(e^{-2t},e^{2t})\otimes I_N$，$Z_i=\sqrt\beta D_0^{1/2}T_i$。观测等价于对 $T_i$ 作精度矩阵
$$
      u\beta\begin{pmatrix}\lambda_i e^{-2t}&1\\
                                1&\lambda_i e^{2t}\end{pmatrix}\otimes I_N
$$
的线性高斯观测。等价只需将所有报告拉回到充分统计量，其条件均值是该矩阵乘 $T_i$，条件噪声协方差就是该矩阵。因此每增加一份 $u\,\Delta\lambda_i$，相当于在原观测上独立增加同一标量精度的 $Z_i$ 观测。$X_i$ 与 $Z_i$ 之间是逐点有一致范数上界和逆界的线性变换。

先固定除 $U_*$ 外的精度数及相应基准观测。从零到 $u/2$ 追加 $Z$ 的标量精度，条件均值的总平方增量恰为条件协方差 Hilbert–Schmidt 平方的积分，由[观测鞅](heat.md)。增量至多 $\mathbb E|Z|^2\le C A$，故有 (1) 首式。

给定 $r$，只用两坐标中权重至少为 $r$ 的二进位。固定一个这样的 $j$，记两类点为 $P,Q$。它们各自为若干完整小方的并。固定除 $U_{j,0},U_{j,1}$ 外的精度数，连同两数取零的基准观测和外界一起给出，记为 $\mathcal B$。现在对 $P,Q$ 分别独立追加 $Z_P,Z_Q$ 的标量精度 $v,w$，上限均为 $h=u/(2m)$。令
$$
        I(v,w)= I(\sqrt v\,Z_P+\eta_P\,;\sqrt w\,Z_Q+\eta_Q
                                            \mid\mathcal B)
$$
其中两份噪声独立标准正态。设 $\mathcal B_{v,w}$ 含基准资料和两份追加观测。则
$$
     2\partial_w\partial_v I(v,w)
       =\mathbb E\|\operatorname{Cov}(Z_P,Z_Q\mid
                                   \mathcal B_{v,w})\|_{\rm HS}^2 .
                                                                    \tag{2}
$$
事实上对给定任意初始资料的有界向量 $Z_P$，追加精度 $v$ 所得的互信息导数为后验总方差的一半。在 $vZ_P+B_v$ 表示下，给定信号的对数似然期望为 $v\mathbb E|Z_P|^2/2$，边缘对数似然对 $v$ 的均值导数为后验均值平方的一半，由指数混合的对数用 Itô 公式得到。两者相减即为所述导数。比较有无第二组观测，对 $\partial_v I$ 得两份后验方差之差的一半，之后在 $w$ 方向再用条件均值鞅等距，便是 (2)。

在边长 $h$ 的参数方形上取平均，(2) 右端等于 $2 I(h,h)/h^2$。有
$$
     I(h,h)\le I(T_P;T_Q\mid\mathcal B)\le I(T_P;T_Q\mid\sigma).
$$
第二步是因为基准观测在给定两组自旋后由分开的独立通道产生。依次补给左侧、右侧观测，链式公式每次减去一个非负互信息。再把 $P$ 中小方逐个列出，按链式公式
$$
      I(T_P;T_Q\mid\sigma)
          \le\sum_{D'\subset P}
              I(T_{D'};T_{D\setminus D'},\sigma)
          \lesssim \frac A r \log^3(2r).
$$
每项使用[边缘变薄的隔离层](wall.md#边缘变薄的隔离层)，参数 $d=r$，将 $|j|$ 改成时间到 $\{0,1\}$ 的距离，所有其余小方和外界均在试验值为零处。该证明给两层和全部这些外部的互信息至多 $C r\log^3(2r)$。小 $r$ 用单点界。最后每对来自不同小方的点至少有上述某一位不同，将至多 $m$ 个估计相加即得 (1)。

## 只留下邻近点

给一张表和外界后以 $p$ 记 $Y$ 的密度。$S_L$ 定义为[旋转速度平方](../nullcone/speed.md#结论) $T(p)$ 除以 $A$，即
$$
     S_L=\frac1A\sup_{F\in C_c^\infty}
                \frac{|\mathbb E_p[JY\cdot\nabla F]|^2}
                     {\mathbb E_p|\nabla F|^2}.
$$
按[梯度分解](heat.md#梯度的同一分解)的记号，给定 $p$ 与观测强度 $s$ 后 $A_s=C(s/(1+s))$。记 $A_s^{[r]}$ 只保留同一小方的矩阵块。

令 $s_0=r^{-1/2}, s_1=r^{1/2}$。定义 $S_{L,r}$ 为同一上确界，但把分子中的线性泛函换成
$$
      F\longmapsto
       \frac1{1+s_0}\int_{s_0}^{s_1}
        \mathbb E_p\!\left[
           (J A_s^{[r]}):\operatorname{Cov}
             (\nabla F,Y\mid Z_s^{\rm obs})\right] \frac{ds}{1+s},
          \qquad Z_s^{\rm obs}=sY+B_s .
$$
给定表和外界的期望包括这份新观测。则
$$
       \boxed{\qquad
          \mathbb E|\sqrt{S_L}-\sqrt{S_{L,r}}|^2
              \lesssim r^{-\delta/2}+
                              \frac{\log^6(2L)}{\sqrt r}.
          \qquad}                                                   \tag{3}
$$
确实 (3) 的被估量至多为两线性泛函之差的相应平方范数除以 $A$。在[分解 (3)](heat.md#梯度的同一分解)中第一项由[弱观测预测](probe.md)给出 $C r^{-\delta/2}$，那里有界两层系数换成当前两个向量不改证明。其余遗漏项由该页 (2) 对梯度的等距和 Cauchy，至多为
$$
       \frac C A\left(
          \int_{s_1/(1+s_1)}^1\mathbb E\|C(u)\|_{\rm HS}^2\,du+
          \int_{s_0/(1+s_0)}^1
                  \mathbb E\!\sum_{i,j\ \text{在不同小方}}
                                       \|C_{ij}(u)\|_{\rm HS}^2\,du
                           \right).
$$
代 (1) 得证。对固定任意 $0<\alpha<1$ 可取 $r\asymp L^\alpha$，两项都有幂节省。这里局部化的是矩阵的两个指标，条件律仍读整张记录。尚未控制同一小方上的收缩。特别 $\operatorname{Cov}(\nabla F,Y\mid Z_s^{\rm obs})$ 一般不对称，不能把它当成 Hessian 消去。
