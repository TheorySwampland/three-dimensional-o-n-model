# 双角平方与最低中性偶标量的单重性

**条件定理，研究推导待复核。** 取三维自由 XY 在 $\beta_\chi$ 的共形磁极限，复磁场 $Z$ 定标为 $\langle Z(x)\bar Z(y)\rangle=|x-y|^{-2\Delta}$。本页只需一列，假定

* $1/2<\Delta<3/4$，普通磁词在互异点收敛，原格磁二点平方在局部无对角损失。
* 磁词的径向空间中每个有界能带有限维。例如有[标准柱曲率界](../../../ising-to-o-n/work/xy-cft/stress/volume.md)即可。

第一项在[非零全格距磁极限](../../../ising-to-o-n/work/xy-cft/normalization.md)及共形律下自动成立。记 $D$ 为径向能量，$\mathcal H_{0,+}$ 为内部 $O(2)$ 不变部，$\Omega$ 为真空。设
$$
             d=\inf\sigma(D|_{\mathcal H_{0,+}\ominus\mathbb C\Omega})<2.
$$
则
$$
          \boxed{\dim E_D(\{d\})\mathcal H_{0,+}=1.}                  \tag{1}
$$
这一步没有假设最近邻能量对该层有投影，也没有假设两枚磁点看得见这一层。下文的另一个结论是，在同一个实基底下，任意两张中性磁点词投到此层的系数同号或为零。

由[正能带及酉界](../../../ising-to-o-n/work/xy-cft/stress/radial.md)与[中性底界](../../../ising-to-o-n/work/xy-cft/stress/fusion.md)，$d\ge 2\Delta>1$，这一层全为自旋零初级。若有空间反演奇的标量，因其在任一坐标反射下为奇，[磁镜奇界](../../../ising-to-o-n/work/xy-cft/stress/energy.md#一圈的立方型)会给至少 $2\Delta+1$。以下只用 $SO(3)$。记 $V$ 为这层的实空间，取实中性磁词生成的实结构。另一条输入是[荷一底层的单重性](../../../ising-to-o-n/work/xy-cft/surface/simple.md)，且该底层恰为普通磁腿的能量 $\Delta$。

## 在两个中性端之间放有号的重叠

对任一中性点词 $X=\prod_i Z^{\sigma_i}(x_i)$，$Z^+=Z,\ Z^-=\bar Z$，写 $F_X=\Re X$。令 $v_X$ 为 $F_X$ 在 $V$ 上的投影，取点在单位球内互异且避开球心。这些向量实张成 $V$，由磁词稠密及内部群平均即知。两独立副本记作 $1,2$，用
$$
      J_v=(v\otimes\Omega-\Omega\otimes v)/\sqrt2
$$
标记交换奇的端。限制在各层分别内部 $O(2)$ 不变且两层交换奇的子空间，最低能量恰为 $d$，其投影 $\Pi$ 的像即 $J_V$。

对两份原格角作 $\theta^1=\alpha+\delta,\ \theta^2=\alpha-\delta$ 的 Haar 换元。对应 $F_X$ 的两份之差为 $-2\sin(q_X\alpha)\sin(q_X\delta)$ 乘正定标，$q_X$ 是带号位置表。两端各放一个差，中间每带任选一份有界实函数 $W_j$，插入 $W_j(\alpha)W_j(\delta)$。期望非负。事实上有限自由盒逐边展开
$$
              \prod_e \exp(2\beta_\chi\cos\nabla_e\alpha
                                      \cos\nabla_e\delta)
$$
后每项都是同一实积分的平方乘非负数。固定支撑先送体积。这是[双副本的实投影](../../../ising-to-o-n/work/xy-cft/pole/gap.md)中有号扰动的另一种用法。

在一张径向带中选定中性词类型 $X$，每个位置在自己的小球内取值，闭球两两分离，取任意实光滑紧支联合密度 $f$。在原格取
$$
 W(\alpha)=1+u\int f(X)\cos(2q_X\alpha)\,dX .
$$
公式中坐标积分在原格先作格胞平均，余弦带有两份对应磁词的全部正定标乘积。$W(\alpha)W(\delta)$ 在两层各自的内部群下不变，反射一层时两角仅交换或交换后反号。它亦在交换两副本时不变。一次项由和差公式给
$$
             2u\int f(X) F_X\otimes F_X\,dX .
$$
二次项有两个独立的位置表。最坏的对应点近对角只付两份二点的乘积。由逐层复 Wick 上界、位置球互离及二点平方的一致可积性，有限多个互相分离的带可共同取极限。每个带在两侧留正径向空隙后给有界算子。对二次项，把[同壳转移](../../../ising-to-o-n/work/xy-cft/surface/simple.md#同壳转移)的重复词估计用于两表，同带异号近对在每层每对至多付 $1+C|x_i-x'_i|^{-2\Delta}$，其余跨带行和有界。两层的乘积可积，因为 $4\Delta<3$。也可直接用[有号小剂量](../../../ising-to-o-n/work/xy-cft/pole/gap.md#任意符号的小剂量)的同带积分。

现把各带间的空隙以及两端空隙送至无穷，每个空隙除去最低能量的标量因子。径向半群强趋 $\Pi$。两端取 $F_X^1-F_X^2$ 及另一份 $F_Y^1-F_Y^2$ 的反演，故对任意有限个这种压缩矩阵的有序积都有
$$
              v_Y^t M_1\cdots M_k v_X\ge0 .                         \tag{2}
$$
每个 $M_j$ 再乘一个正标量把未扰动的值调为恒等。可用球心的零和无穷远来写其导数。若 $A_X$ 是 $F_X\otimes F_X$ 在 $J_V$ 中的矩阵，则
$$
               M(u)=1+2u\int f(X) A_X\,dX +O_f(u^2).
$$
这里 $A_X$ 不要求对称。取 $k$ 个相同带，$u=t/(2k)$，再令 $k\to\infty$。由 (2)，对 $A_X$ 的闭实线性包 $\mathcal L$ 中每个矩阵 $A$ 都有
$$
               \boxed{v_Y^t e^{t A}v_X\ge0\qquad(t\in\mathbb R).} \tag{3}
$$
具体先用一个模板的支撑缩到给定点表。多个模板可用分段重复的矩阵乘积公式取和，正负参数均可用。最后用有限维矩阵指数的连续性。取 $t=0$ 亦说明 (1) 成立时的同号性。

## 两个不同半径的带荷词

下一步证明 $\mathcal L$ 包含整个 $\operatorname{End}_{\mathbb R}V$。在一层的荷一径向空间里用实的点词基，矩阵元由实的整数荷期望给出。设 $P,Q$ 是单位球内避开原点、净荷各为一的点词，记
$$
          a_{P,v}=[P\,v(0)],\qquad a_{P,0}=[P] .
$$
下标 $0$ 表真空。取 $v$ 的初级态放在球心，$P$ 离球心和外球有正空隙，故可用带缓冲的有界点插入。所需的二端矩阵元也可以用[有限能量展开的磁模板](../../../ising-to-o-n/work/xy-cft/pole/gap.md#有限次能量展开的使用)取得。

$X$ 取 $P$ 整体旋转 $O\in SO(3)$ 后缩小 $s<1$，与 $Q$ 的反演共轭相乘，每腿包含伸缩或反演的正权。$O$ 在径向空间上的作用写 $U(O)$。对 $v,w\in V$，
$$
\begin{aligned}
       v^t A_X w
        &=\langle v|F_X|w\rangle\langle\Omega|F_X|\Omega\rangle
             -\langle v|F_X|\Omega\rangle\langle\Omega|F_X|w\rangle\\
        &=s^{-d}
          \left\langle
             a_{Q,v}\wedge a_{Q,0},\,
               (s^D U(O))^{\wedge2}
                         (a_{P,w}\wedge a_{P,0})
          \right\rangle .                                          \tag{4}
\end{aligned}
$$
外幂内积取二阶行列式。第一式直接展开两端的差。第二式中每份单层值可把 $F_X$ 换成 $X$，因为两端均在内部反射偶部。把内词连同球心态一起伸缩时，球心本应带 $s^d$，故保留原球心态须乘 $s^{-d}$。行列式每项恰含一份这样的因子。若必须把整个角带放入预先指定的径向区间，可选取足够宽的区间并再作共同伸缩，(3) 对每个固定 $s$ 先成立。

以 $z$ 表荷一单位底态。荷一空间中最低的自旋一恰是 $P_i z$，此处 $P_i$ 是平移生成元。其能量为 $\Delta+1$，三枚正交且范数相同非零，记单位化向量为 $z_i$。确实非零自旋初级能量至少二，标量的非零自旋后裔能量至少比其自身高一。因而上述外幂中含自旋一的最低层恰为
$$
                 z_i\wedge z,\qquad D_\wedge=2\Delta+1 .
$$
两份有不同能量的标量在外幂中仍是标量。记 $b_i(P)\in V$ 由下式定义，
$$
       w^t b_i(P)=
       \langle z_i,a_{P,w}\rangle\langle z,a_{P,0}\rangle
          -\langle z_i,a_{P,0}\rangle\langle z,a_{P,w}\rangle .
$$
在 (4) 对 $O$ 乘 $3O_{ij}$ 积 Haar 概率，按实正交表示的矩阵元正交性只留自旋一。乘 $s^{d-2\Delta-1}$ 后令 $s\downarrow0$，由强谱极限得
$$
                     b_i(Q)b_j(P)^t\in\mathcal L .                   \tag{5}
$$
该角投影使用了 (3) 对实线性包的结论，未将带号的角平均本身视作正量。

## 一个末端磁点的梯度

若 $w\in V$ 与全部 $b_i(P)$ 正交，对 (5) 定义中的单层配对作球反演。$z_i$ 变成原点处普通反荷腿的位置导数乘固定非零常数，$w$ 变成无穷远端。于是对球外任意净荷为一的点词 $R$ 有
$$
    \left.\nabla_x\frac{\langle w(\infty) R\bar Z(x)\rangle}
                            {\langle R\bar Z(x)\rangle}\right|_{x=0}=0.
                                                                    \tag{6}
$$
反演若反转全表荷号，同时作内部反射即可。分母严格正。例如先在原格把点分成异号对。由[双副本乘积下界](../../../ising-to-o-n/work/infrared/charged.md#证明)及展开两种取向的 Wick 上界归纳，任意固定互离表都有正下界。也可只在分母非零的开集上用交叉相乘。

无穷远端的标量初级在平移下不变，伸缩只多一个次数 $d$。故平移及放缩使 (6) 在任意互异位置都成立。内部反射允许把所动的腿改为正荷。对于任意非空的中性磁点词，带 $w(\infty)$ 的期望与原期望之比对每一腿的每个坐标的导数都为零，故在连通的互异构形空间中为常量。该比值的齐次次数是 $d>0$，常量只能为零。中性词稠密得 $w=0$。所以 $b_i(P)$ 实张成整个 $V$。

由 (5) 得 $\mathcal L=\operatorname{End}_{\mathbb R}V$。若 $\dim V>1$，取非零正交的 $u,w$，$A=u w^t$，则 $A^2=0$。在 (3) 中 $e^{tA}=1+tA$，而两端可分别取到 $v_Y^t u\ne0$ 和 $w^t v_X\ne0$，与全实轴上的非负矛盾。证得 (1)。
