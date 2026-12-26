# 半格记录允许温差一阶的加性损失

研究推导，待复核。把[只读一色](sublattice.md)的允许误差从温差平方提高到温差的一次方，同时保留有利方向。所用表只含偶点活动平方模及奇点周围的垂直和长度，不再用活动分量的邻域平方和。所得临界温标对这两类数字有统一的单调性和 Lipschitz 常数。证明在**实际的偶点表上平均**，不要求每张确定表都能扣去同样多的平方模。

## 记录

三维最近邻零场，固定 $N\ge3$，活动维数 $k=1$ 或 $2$，写
$$
       s_i=(X_i,p_i)\in\mathbb R^k\oplus\mathbb R^{N-k},\qquad
       q_i=|X_i|^2\quad(i\in E),\qquad
       a_j=\left|\sum_{i\sim j}p_i\right|\quad(j\in O).
$$
$E,O$ 分别为偶点、奇点。两类记录都只用偶点原自旋。取正紧温区间 $I=[b_0,b_1]$，逆温为 $b<b'$，$\delta=b'-b$。设 $O_R=O\cap Q_R$，$E_R$ 为 $O_R$ 的全部邻点，$V_R=|O_R|$。对两张原表定义
$$
  D_R(\eta)=\sum_{i\in E_R}(q_i-q_i'-\eta\delta)_+
                +\sum_{j\in O_R}(a_j'-a_j-\eta\delta)_+ .
$$

存在 $\eta>0$ 只依赖于 $N,I$，使以下结论成立。取两份实际原表的任意耦合，第二份按 $b'$ 的平移不变态抽样并且 $m_*(b')=0$。

* 取 $N=3,k=1$，$m_*(b)=0,\ b\in\mathcal D_3$，第一份按平移不变态抽样，则有
  $$
          \boxed{\quad \Pr\{D_R(\eta)\le c V_R\}
                                       \le C e^{-cV_R} .\quad}       \tag{1}
  $$
* 取任意 $N\ge3$ 和 $k=1,2$，$m_*(b)>0$，第一份按给定磁化方向的有序纯态抽样，则 $\Pr\{D_R(\eta)\le c V_R\}\to0$。可让磁化方向落在活动子空间中。

$c,C>0$ 可依赖两温。特别地两条结论都适用于
$\sum_{i\in E_R}(|p_i'-p_i|-\eta\delta/6)_+$ 代替 $D_R(\eta)$，只需改变常数。确实 $|q_i-q_i'|\le2|p_i-p_i'|$，奇点长度差至多为六个邻点差的和。不要求第二点发散，也没有假设从第一点至第二点的相。

## 半格图

对任意给定 $0\le q_i\le1,\ a_j\ge0$，在 $E_R$ 取活动自旋 $\sqrt{q_i}\,\sigma_i$，$\sigma_i$ 为均匀号或单位圆。在 $O_R$ 取单位球面先验，另加垂直场 $t a_j$ 沿垂直部分的首轴，活动变量为 $S_j=t X_j$。取作用
$$
              \sum_{j\in O_R}\sum_{i\sim j}
                  \sqrt{q_i}\,\sigma_i\cdot S_j
                      +h\sum_{j\in O_R} S_{j,1},\qquad 0\le h\le1.
$$
所有奇点均取满六个偶邻点。用 $F(t,q,a)$ 表示任一仅在奇点的活动单项矩，标量用普通幂，圆周用[允许的复单项式实部](../resample/disk.md#结论)。记外场增压为
$$
       P_R(t,q,a;h)=V_R^{-1}\log
             \left\langle e^{h\sum_{j\in O_R} S_{j,1}}\right\rangle_{h=0}.
$$
这是[半格方差试验](../resample/variance.md#两种条件试验)的一种缩放。$t=b$ 时，在整偶周期给定全部偶点 $p_i$，它就是活动部分的真实条件律。事实上每个奇点的垂直线性场只需其长度。对盒内的试验与全格的条件律比较，给定外部活动自旋后只需去掉 $O(R^2)$ 条出边，每条费用有界，故对增压的误差为 $O(1/R)$。这由原 DLR 乘积密度直接给出，无需指定条件态唯一。

对任意固定表，$F,P_R$ 随 $q$ 增大、$a$ 减小、$t$ 增大而不减。对 $q$ 的单调性用 Ginibre 比较。对另两项用[标量方差比较](../resample/moment.md#结论)及[平面版本](../resample/disk.md#结论)，支撑为 $t$，单轴方差为 $t^2 V_N(t a_j)$，其中 $V_N(u)=m_N(u)/u$，$m_N=(\log\Phi_N)'$，$\Phi_N$ 为球面单轴指数矩。增压用从零积分均值。

## 真实表的平均增益

存在 $\epsilon>0$ 只依赖 $N,I$。原表按任意 $b\in I$ 的零场 Gibbs 态抽取，或按偶周期抽取。模型参数 $t\in I$ 不必等于原参数。对任意 $s\le t$，$s\in I$，令
$$
               Q_i(t)=(q_i-\epsilon(t-s))_+,\qquad
               A_j(t)=a_j+\epsilon(t-s).
$$
则
$$
     \boxed{\quad
         \mathbb E F(t,Q(t),A(t))\ \ge\ \mathbb E F(s,q,a).
          \quad}                                                     \tag{2}
$$
同样比较 $P_R$。这条结论允许任意有限测试次数，常数不读盒子和外场。其余记录固定时把一个非常小的 $q_i$ 扣成零通常会降低相应的传递，(2) 没有作逐表断言。

### 确定表上的导数

取 $\epsilon$ 使 $\epsilon b_1\le1$。记 $D_j F$ 为保持垂直场 $H_j=t A_j$ 不变时对 $\log |S_j|$ 的尺度导数，即先将 $S_j$ 整体乘 $e^u$ 再对 $u$ 在零点求导。它也微分测试和外场作用。则
$$
   -\partial_{H_j}F\ \in\
       \left[0,\frac{1-\gamma_N(H_j)}{2H_j}D_j F\right],
     \qquad \gamma_N(v)=v m_N'(v)/m_N(v).
$$
这是保持方差的比较，见[高斯探测器 (3)](../resample/detector.md#记录较小时的逐点增益)，零点取连续值。沿 $A_j=a_j+\epsilon(t-s)$，有 $t H_j'=H_j+\epsilon t^2$。由 $\gamma_N>0$ 及 $0\le H_j\le7 b_1$，取 $\epsilon$ 充分小，固定 $Q$ 时
$$
       t\frac d{dt}F(t,Q,A(t))
           \ \ge\ \tfrac13\sum_j D_j F
           \ \ge\ \tfrac23\sum_i Q_i\partial_{Q_i}F .               \tag{3}
$$
后一步由每边恰有一个奇端，偶端变量的尺度只影响边，奇端的额外尺度项均非负。

### 在单个偶点付费

固定其它偶点原自旋，改变 $i$ 的原值。它只影响 $Q_i$ 和至多六个 $A_j$。先固定全部 $A_j$。将 $Q_i$ 写成 $u$，记半格配分为 $Z$。在 $0\le u\le1$ 上
$$
             Z(u)^2\partial_u F
                \quad\text{有非负系数的幂级数}.                      \tag{4}
$$
而改变这至多六个奇点的垂直场时，该级数的每一系数都在原值的固定倍数以内，正反皆是。为看清后一条，先用 $r=\sqrt u$ 作为变量，它只乘在本星的线性作用上。$Z^2\partial_r F$ 用两个独立副本写成测试之差与本星作用系数之差的积的积分，再乘 $1/2$。对各份带号半径用和差变量 $U,W$ 展开，角部分用[两个独立圆角](../resample/disk.md#用带号半径作两副本比较)，标量只用符号。角积分后只剩非负项，半径积分中只有 $U^{2m}W^{2n}$ 的矩。每个受影响的奇点改变垂直场时，两份半径的联合密度比在固定正数之间，故每个这种矩都在固定倍数内，不读 $m,n$。$r$ 次数分开也一样成立。因测试不读本点，反号给奇次幂，除以 $2r$ 得 (4)。在同一变动下 $Z$ 也在原值的固定倍数内，因为只改六条有界边及六个有界场。

所以若另一取值给出 $\widetilde Q_i\ge Q_i$，则
$$
              \partial_{Q_i}F\le C\,\widetilde{\partial_{Q_i}F}.
$$
原 Gibbs 律给定全部其它自旋后，$q_i\ge3/4$ 的条件概率有统一正下界，因单点场模长至多 $6b_1$。只给定其它偶点时也成立。令 $\epsilon b_1\le1/4$。在 $Q_i<1/2$ 时将上式右侧对 $q_i\ge3/4$ 的取值平均，那里 $\widetilde Q_i\ge1/2$。在 $Q_i\ge1/2$ 直接用本点的 $Q_i$。得到
$$
              \mathbb E\,\partial_{Q_i}F
                    \le C_0\mathbb E[Q_i\partial_{Q_i}F] .           \tag{5}
$$
这一步没有改变其余点的 $Q$。将 (5) 代入 (3)，微分 $Q_i(t)$ 的损失至多 $\epsilon t C_0\sum_i\mathbb E[Q_i\partial_{Q_i}F]$。取 $\epsilon b_1 C_0<2/3$，积分即得 (2)。固定有限图时各函数在 $Q_i=0$ 也有解析延拓，路径分段可微，故期望与积分交换无端点问题。

## 真实端点

对实际记录取 $t=b$。若 $m_*(b)=0$，有
$$
       \lim_{h\downarrow0}\limsup_{R\to\infty}
                    h^{-1}\mathbb E P_R(b,q,a;h)=0 .                 \tag{6}
$$
事实上对条件指数矩先去边再用 Jensen 将记录平均移到对数内，正外场只加奇点。对真实自旋的指数矩，用盒内 DLR 去边后，零场自由盒的正幂展开可把该场加到全盒，得到原压强差的常数倍加 $O(1/R)$。这里的正系数来自对每条点积作坐标展开后球面偶矩非负。最后用原压强右导数 $m_*(b)$。

在有序定向纯态，取活动空间首轴沿磁化向量在该空间上的投影，记该投影长度为 $m_X$。则
$$
              \mathbb E P_R(b,q,a;h)\ge b m_X h-C/R .              \tag{7}
$$
在真实条件指数矩上用 Jensen 再去边即可。若 $m_X=0$，将原自旋整体旋转 $\varphi>0$ 使投影长度为 $m_*(b)\sin\varphi$。两表间 $q$ 和 $a$ 的差分别至多 $2\varphi,6\varphi$。对给定 $v>b$ 取 $6\varphi\le\epsilon(v-b)$，则原表的 $(v,q,a)$ 试验支配旋转后从 $b$ 至 $v$ 的 (2) 左侧。对旋转后的真实态用 (2) 及 (7)，得
$$
            \mathbb E P_R(v,q,a;h)\ge c_v h-C/R,\qquad c_v>0 .       \tag{8}
$$
若 $m_X>0$，由 (7) 直接得到同一结论。

在 $N=3,k=1$，若 $m_*(b)=0$，则
$$
   \begin{aligned}
    v<b:\quad& \mathbb E P_R(v,q,a;h)\le C_v h^2,\\
    v>b,\ b\in\mathcal D_3:\quad&
                   \mathbb E P_R(v,q,a;h)\ge c_v h-C/R .
   \end{aligned}                                                      \tag{9}
$$
给出细节。比较 $(v,q,a)$ 的奇点先验与仍用垂直场 $b a_j$、改用尺度 $w=\sqrt{b v}$ 的中间先验。因为 $m_N$ 递增，
$v^2 V_N(v a_j)\ge b v V_N(b a_j)$ 在 $v>b$ 成立，在 $v<b$ 时反向。故由支撑及方差比较，奇点单项矩和增压均可按同一方向以中间试验估计。再给定奇点振幅 $r_j=|X_j|$，偶点取 $r_i=\sqrt{q_i}$，符号键强度为 $w r_i r_j$。

弱侧只需中间试验的零场二点。奇点振幅边缘在 $w$ 时被 $b$ 时的自由图支配，因为两者的基律相同，符号配分之比递增。将 $b$ 图扩充到原偶周期的条件图也只使振幅增大，按 Griffiths 比较配分对每个振幅的对数导数即可。因而记录平均的中间奇点二点受
$$
                  w^2\mathbb E_b[r_j r_l G^r_{jl}(w)]
$$
控制，其中 $G^r(w)$ 仍用盒内的自由符号图。固定盒送周期至无穷，用无磁化平移不变态的唯一性。按[真实振幅的弱侧衰减](../resample/decay.md#结论)，此界每行可和，且与盒子无关。对 $(v,q,a)$ 用[条件标量的 GHS](../disorder/tangle.md#模型与结论)即可，固定振幅的公平号可用球面单轴加正二次势趋于无穷来逼近。

强侧对中间试验的零场振幅平均使用对数 Jensen，故增压下界为给定振幅的符号增压的平均，奇点外场为 $h w r_j$。该符号增压随各振幅不减，由对场积分 Griffiths 比较即得。此时的振幅律支配 $b$ 时的自由图振幅律。为同真实条件律比较，可先在中间试验上把切断的边改为全正边界，代价 $C/R$，外振幅一，系数取 $w$。其振幅律支配 $b$ 时全正边界的振幅律，后者支配给定任意真实盒外自旋后的条件振幅律。最后一步用[混号外场相对最大场的配分比](../../../ising-to-o-n/work/phase-diagram/freeze.md#二从标量模型恢复纵磁化)，本图外边只接到已固定振幅的偶点。给定振幅的正边界符号增压至少为
$$
               \frac{h w}{V_R}\sum_{j\in O_R} r_j m_j^{r,+}(w),
$$
其中右侧用全格真实振幅表的正极限。由[强侧磁化](../resample/order.md#结论)其平均至少 $c_v h$。这就证明 (9)。

## 从平均到两温分离

取 $s=b+\delta/3,\ t=b+2\delta/3,\ \eta=\epsilon/3$，定义
$$
           \bar q_i=(q_i-\eta\delta)_+,\qquad
           \bar a_j=a_j+\eta\delta .
$$
由 (2)、(8) 或 (9)，第一份实际记录满足
$$
       \mathbb E P_R(t,\bar q,\bar a;h)\ge c_* h-C/R .
$$
第二份在 $(b',q',a')$ 用 (6)。而对任意两张表都有
$$
      P_R(b',q',a';h)
                 \ge P_R(t,\bar q,\bar a;h)-C D_R(\eta)/V_R.         \tag{10}
$$
确实先对记录用单调性，再支付超额。关于 $a_j$ 的两项对数配分均有有界导数。关于 $q_i$ 先积掉本点方向，局部因子为 $\Phi_k(\sqrt{q_i}|B|)$，$|B|\le6b_1$，其对数导数在 $q_i=0$ 也有界。

取充分小的固定 $h>0$ 使两边平均相隔固定正量。在无磁化参考律上，每个压强对单个原自旋的改动至多 $C/V_R$，故可用[固定正误差的体积集中](../sampling/sparse.md#使自旋完全相等)。于是 (10) 给出 (1)。若第一份取有序纯态，则对固定 $h$，第一份压强与其平均之差依概率趋零。事实上沿偶子格平移是遍历的，按 [Barez 定理 1、2](https://hexagonmath.org/pdf/2612.07648v1#page=1)，本题零场最近邻模型中有限指数子格不变态平移不变，故平移遍历的 Gibbs 态在偶子格下仍遍历。固定大盒平铺时两次对数配分的单位体积断边误差均至多为盒长倒数的常数倍，先对有限盒函数用遍历定理再送盒长至无穷即可。由此得第二条结论。

## 只用两类数字的单调温标

令 $N=3,k=1,\ m_*(b)=0$，取 $h_R=R^{-1/2}$。对任意记录 $x=(q,a)$，允许 $0\le a_j\le7$，置
$$
       \theta_R(x)=\inf\{t\in I:P_R(t,q,a;h_R)\ge h_R^{3/2}\},
$$
空集取 $b_1$。对 $y=(q^y,a^y)$ 定义
$$
 \begin{aligned}
   d(x,y)&=\max\left\{\max_i(q_i^y-q_i)_+,\max_j(a_j-a_j^y)_+\right\},\\
   \Theta_R(y)&=\sup_x\{\theta_R(x)-2d(x,y)/\epsilon\}.
 \end{aligned}
$$
$\Theta_R$ 随每个 $q_i$ 非增，随每个 $a_j$ 非降，联合最大范数的 Lipschitz 常数至多 $2/\epsilon$，与 $R$ 无关。并且
$$
     \boxed{\qquad
      \Pr\{\Theta_R(q,a)<b-\tau\}\longrightarrow0,\qquad
      b\in\mathcal D_3\ \Longrightarrow\
                 \Theta_R(q,a)\longrightarrow b\quad\text{依概率}. \qquad} \tag{11}
$$
第一条由 $\Theta_R\ge\theta_R$、(9) 弱侧与 Markov。为证第二条，给定固定 $b<t\le b_1$，从 $s=(t+b)/2$ 用 (2) 到 $t$，在
$$
        q_i^t=(q_i-\epsilon(t-b)/2)_+,\qquad
        a_j^t=a_j+\epsilon(t-b)/2
$$
上有平均增压至少 $c_t h-C/R$。该变换保持偶子格遍历性。由此其正极限零场均值的期望严格正。详细地，先用正边界，并把体积内各点场均值放大到固定小盒的正边界值，正边界的场增量与原自由增量相差至多 $C/R$。除以 $h$ 后依次送 $R\to\infty$、$h\downarrow0$、小盒趋于全格，即得正下界。反过来用正边界 Jensen、正极限作下界、再去边，由遍历定理知几乎处处最终有
$$
            P_R(t,q^t,a^t;h_R)\ge c_t' h_R .
$$
因此同时对所有 $d(x,(q,a))\le\epsilon(t-b)/2$ 都有 $\theta_R(x)\le t$。取 $[b,b_1]$ 的任意固定细分，从左到右对各非初始分点使用上句。按 $b+2d(x,(q,a))/\epsilon$ 落入的子区间取右端点，超过 $b_1$ 时直接用上界。故 $\Theta_R\le b+$ 最大网距最终几乎处处成立。令网距趋零即得 (11)。

若某开区间 $J\subset I$ 的每一点均满足无磁化且发散，取有限偶周期，记 $U_E$ 为总边能给定全部 $p_E$ 的条件均值。则对任意光滑紧支撑测试 $\psi$ 于 $J$，
$$
        \lim_{R\to\infty}\lim_{L\to\infty}\int_J
          \psi(b)\operatorname{Cov}_{b,L}(\Theta_R,U_E)\,db
                      =\int_J\psi(b)\,db .                           \tag{12}
$$
因为测试本身不含原温度，协方差就是均值导数，分部后用周期局部极限和 (11)。$U_E$ 还可换成给定 $(q,a)$ 的条件均值。与[再读邻域平方和时](sublattice.md#有限盒温标)相比，(12) 的温标对这两类记录有确定单调性。尚未证明此种响应不可能，也未要求发散集有内部。
