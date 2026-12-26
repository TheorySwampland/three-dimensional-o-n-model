# 一对整楔在一个非零剖面下不正交

**条件定理，研究推导待复核。** 三维自由 XY 在 $\beta_\chi$ 取 [W](../normalization.md)。记
$$
     \mathcal M=M(W_0),\qquad W_0=\{u>0,\ v<0\},\qquad
      H=P_u,\quad p=P_v,\quad U_f=e^{-iP_f},\quad Q=P_{y^2}.
$$
使用[光面测度](../action/moment.md)。本页给[正质量单点的排除](../modular/density.md)、[一次项的自伴性](../weakform/onto.md)和[两份正平移的分裂](../copy/remainder.md)同一个替代输入。前一项与后两项的证明相互独立。

## 输入和结论

给定 $a,b>0$，令 $D_{a,b}=e^{i(bp-aH)}$。对 $\mathcal M\otimes_{\max}\mathcal M'$ 取两种星表示和真空态，
$$
        \pi_f(X\otimes Y)=U_f X U_f^*\, D_{a,b}Y D_{a,b}^*,
        \qquad \omega_f(T)=\langle\Omega,\pi_f(T)\Omega\rangle .
$$
$0\le f\in C_c(\mathbb R)$，两因子对易。假设只存在**一对** $a,b$ 和**一份**这样的 $f\ne0$ 使
$$
                \boxed{\quad \|\omega_f-\omega_0\|<2 .\quad}       \tag{1}
$$
没有要求某列小剖面上的变化趋零。由[整楔的交织算子](../copy/implement.md#除掉平均及已有的位移)，二进压强前缀均值有界足够给 (1)，取固定 $a,f$ 并让 $b$ 足够大即可。

* 只用 W 和 (1)，外楔交的零半径标签空间 $\ker R$ 有限维，且 $\ker R\subset\ker\mathsf M$，$R=\widehat R$，$\mathsf M$ 为物理质量。
* 若另有[反向曲率上界](../weakform/onto.md#取相反方向的等距半群) $\mathcal R\le H$，则角向一次项 $B/2$ 在形式域本质自伴，原等距半群满射，且有[两份正平移](../copy/remainder.md#结论)的全部分裂结论。
* 上述三项输入还给[主动与余项质量](../weakform/active.md)及[磁点的 Beta 混合](../weakform/beta.md)。若另有任意严格正的一阶下界 $\mathcal R\ge hH$，则余项为零，得到全阶磁共形。此处 $h$ 可小于 $d=\Delta-1/2$。

没有从 W 推出 (1) 或任一曲率符号。只假定 (1) 时，以下没有把[最后一排的互信息](../copy/row.md#左侧的同一张方窗)也换成同一条件。

## 一份非零真空交织

(1) 等价于存在收缩 $V$ 使
$$
       V\pi_0(T)=\pi_f(T)V,\qquad c=\langle\Omega,V\Omega\rangle\ne0 .
                                                                    \tag{2}
$$
确实由[两态的转移概率公式及共同表示](../copy/implement.md#共同表示和收缩交织)，若两态在共同表示中不能有非正交的实现向量，则有正可逆元 $A_n$ 使
$$
                      \omega_0(A_n)+\omega_f(A_n^{-1})\to0 .
$$
用效果 $(1+A_n)^{-1}$ 即得两态距离为二。故 (1) 给共同表示的非零内积。将两个循环子空间之间的正交投影压回原来的两份表示，得 (2)，因为 $\Omega$ 对 $\pi_0,\pi_f$ 均循环，第二因子已使之循环。反过来，若两态可用一列效果 $E_n$ 区分至 $\omega_0(E_n)\to1,\omega_f(E_n)\to0$，则 $\pi_0(E_n)\Omega\to\Omega,\ \pi_f(E_n)\Omega\to0$，与 (2) 矛盾。此处还可直接只用如下后果。若 $T_n=T_n^*$ 满足
$$
        \pi_0(T_n)\Omega\rightharpoonup c_0\Omega,\qquad
        \pi_f(T_n)\Omega\rightharpoonup c_f\Omega ,
$$
则 $c_0=c_f$，在 (2) 取真空配对即可，无需 $\|T_n\|$ 一致有界。

另一方面 $V$ 与 $D_{a,b}\mathcal M'D_{a,b}^*$ 对易，$U_f^*V$ 与 $\mathcal M$ 对易。因此
$$
        D_{a,b}X D_{a,b}^*=U_f Y,\qquad
        X\in\mathcal M,\quad Y\in\mathcal M',\quad
        \|X\|,\|Y\|\le1,\quad \langle\Omega,Y\Omega\rangle=c .       \tag{3}
$$
这一步只留下非零，没有估计它离一多远。

## 两个弱极限排除单点标签

设 $\ker R$ 不是有限维且质量为零的空间。由[零半径标签的伸缩](../modular/density.md#伸缩轨道)，可取单位标签 $w_n\in\ker R$，在楔共轭下为实，满足
$$
      w_n\rightharpoonup0,\qquad
      \|\mathbf1_{\{\mathsf M>\epsilon\}} w_n\|\longrightarrow0
                              \qquad(\epsilon>0).                    \tag{4}
$$
具体地，若有正质量投影非零的实标签，用物理伸缩使质量趋零，减去一份弱聚点后归一。弱聚点是零质量向量，原正质量部分的范数保持不变，故归一分母有正下界。若全为零质量且维数无穷，取实正交列。上述构造不需压强。

在单点空间 $\mathcal L=L^2(dp/p\,dY)\otimes\ker R$ 上，$U_f$ 的作用为第一因子的 $U^0_f=e^{-ip f(Y)}$。令 $D^0=e^{i(bp-k^2a/(4p))}$ 作用于同一因子，$k$ 是与 $Y$ 对偶的横向动量。固定一份右楔实波包 $h$ 及左楔实波包 $l$，使
$$
              \langle h,D^0 l\rangle\ne\langle U^0_f h,D^0 l\rangle.
                                                                    \tag{5}
$$
这里右、左实波包指楔模群与模共轭在 $(p,Y)$ 上确定的两份标准实空间，分别乘任一 $w_n$ 就给相应侧的单点实向量，见[模坐标与实波包](../modular/density.md#紧质量带中的标签)。两份实空间的复张成分别稠密；若 (5) 总不成立，必有 $U_f^0=1$，与连续非零 $f$ 矛盾。由 (4)，
$$
          \|D_{a,b}(l\otimes w_n)-(D^0 l)\otimes w_n\|\to0 .         \tag{6}
$$
在 $p$ 的正紧段一致用质量趋零，再撤去 $l$ 的 $p$ 截断即可。这里不要求 $\ker R$ 约化质量。

用[右楔单点高斯场](../modular/weyl.md)及其楔反射取自伴生成元 $A_n,B_n$，分别隶属 $\mathcal M,\mathcal M'$，满足
$$
                A_n\Omega=h\otimes w_n,\qquad
                B_n\Omega=l\otimes w_n .
$$
以 $[A]_L=\max(-L,\min(L,A))$ 截谱。取 $L_n\uparrow\infty$ 足够慢使 (6) 的范数乘 $L_n$ 仍趋零，置
$$
                       T_n=[A_n]_{L_n}\otimes[B_n]_{L_n}.
$$
对 $j=0,f$，$\pi_j(T_n)\Omega$ 与
$$
             \Phi(U_j^0 h\otimes w_n)((D^0 l)\otimes w_n)
                                                                    \tag{7}
$$
之差在范数上趋零。先去掉 $B_n$ 的截断，误差由真空高斯尾乘 $L_n$ 支付。再用 (6)，最后去掉右侧的截断。最后一步在[自然嵌入的 Fock 空间](dilation.md#从真空作用到整个高斯空间)中进行，右楔场在此空间是通常的创建加湮灭，$U_j$ 保持楔的相应单点实空间并给出[Weyl 协变性](../modular/weyl.md#结论)。在单位单粒子上该场平方的范数由 $C\|h\|^2$ 上盖，所以最后截断误差至多 $C\|l\|\|h\|^2/L_n$。未要求整份 $D_{a,b}$ 在多粒子上作自由传播。

(7) 的真空项为 $\langle U_j^0 h,D^0 l\rangle\Omega$，二粒子项因标签 $w_n\otimes w_n$ 弱趋零而弱趋零。这两个真空系数必为实数，也由 $T_n$ 自伴可见。由 (5) 与 (2) 的弱极限后果矛盾，证明第一项结论。

## 一次平均后的非零常数

以下另设 $\mathcal R\le H$。用[反向等距半群](../weakform/onto.md#取相反方向的等距半群)的记号。$W=W_1$ 保真空并在 $\mathcal M,\mathcal M'$ 两侧实现端同态，与光面读数、楔推进、横移及物理伸缩交换，且 $H[W\xi]\le H[\xi]$。采用[归纳极限](../weakform/onto.md#归纳极限中的固定元)的
$$
     i_j,\quad \widetilde{\mathcal H},\quad
     \widetilde\Omega,\quad \widetilde{\mathcal M},\quad
     \widetilde{\mathcal N},\quad D i_j=i_{j+1},\quad
     \widetilde H,\quad\widetilde p,\quad\widetilde U_f .
$$
$D$ 是层间位移，与原间距酉 $D_{a,b}$ 区分。记
$$
 \begin{aligned}
       \widetilde{\mathcal A}
          &=\bigvee_{s\in\mathbb R}e^{is\widetilde p}
                         \widetilde{\mathcal M}^{D} e^{-is\widetilde p},\\
       \widetilde{\mathcal A}_{-r}
          &= e^{-ir\widetilde H}\widetilde{\mathcal A}e^{ir\widetilde H}
                                                    \qquad(r>0).
 \end{aligned}
$$
[正时间保持](../weakform/onto.md#两份正向作用在固定代数上一致)给 $\widetilde{\mathcal A}_{-r}$ 随 $r$ 增大而增，且压到原层时 $\widetilde{\mathcal A}$ 正是
$\mathcal A=\bigvee_s e^{isp}\mathcal M^W e^{-isp}$，上标表示端同态固定。上述归纳极限结论只用单侧假设。

将 (3) 送入各层，按[逐层极限 (6)–(7)](../weakform/onto.md#逐层取交织的极限)的同一平均，得到
$$
 \begin{aligned}
   X_0&\in\widetilde{\mathcal M}^D,\qquad
   Y_0\in\widetilde{\mathcal N}^D,\qquad
                  \langle\widetilde\Omega,Y_0\widetilde\Omega\rangle=c,\\
   \widetilde U_f Y_0
     &=e^{i(b\widetilde p-a\widetilde H)}X_0
                     e^{-i(b\widetilde p-a\widetilde H)}
                              \in\widetilde{\mathcal A}_{-a}.
 \end{aligned}                                                     \tag{8}
$$
在这里从 (3) 直接开始，不需该文为取得一族交织所用的压强。具体用 $i_j D_{a,b}i_j^*$ 强星收敛及 $i_j i_j^*\to1$，对第 $j$ 层的 $X^{(j)},Y^{(j)}$ 作同一列 Cesàro 平均并取弱聚点，真空配对始终等于 $c$。

因 $\widetilde H$ 与 $\widetilde p$ 强交换，$\widetilde{\mathcal A}_{-a}$ 由 $\widetilde p$ 的实平移群双向保持。(8) 的左端用 $e^{ir\widetilde p}$ 共轭，$\widetilde U_f$ 不变。反楔的 $\widetilde{\mathcal N}$ 在 $r\ge0$ 被送入自身，逐层由原反楔包含即得。并且
$$
    e^{ir\widetilde p}Y_0 e^{-ir\widetilde p}
                      \rightharpoonup c\,1\qquad (r\to+\infty).
$$
事实上每层上 $p$ 在真空以外绝对连续，见[平移的谱坐标](../modular/fiber.md)。由各层并集稠密，真空向量上的弱极限为 $c\widetilde\Omega$，算子弱聚点由 $\widetilde\Omega$ 对 $\widetilde{\mathcal N}$ 的分离性唯一确定。也可只取 $r\ge0$ 的长区间均值，此时只需 $\ker\widetilde p=\mathbb C\widetilde\Omega$。因 $c\ne0$，得到
$$
                          \widetilde U_f\in\widetilde{\mathcal A}_{-a}.
                                                                    \tag{9}
$$

## 一份剖面生成全部位移

楔推进在每层与 $W$ 交换，故等距相容地作用于极限空间并保持 $\widetilde{\mathcal A}$。它将 $\widetilde H$ 和 $\widetilde P_f$ 分别乘 $e^t,e^{-t}$，前者按逐层平移强极限，后者按[光面位移缩放](../action/horizon.md)即可。因此由 (9)，固定任何 $r>0$，
$$
                    \widetilde U_{\lambda f}
                           \in\widetilde{\mathcal A}_{-a/\lambda}
                           \subset\widetilde{\mathcal A}_{-r}
                                   \qquad (\lambda\ge a/r).
$$
两份这样的倍率作差，可得任意实倍数，故 $\widetilde U_{\lambda f}\in\widetilde{\mathcal A}$ 对全部实 $\lambda$ 成立。最后一步因 $\bigcap_{r>0}\widetilde{\mathcal A}_{-r}=\widetilde{\mathcal A}$，只须将其中任一算子用 $e^{ir\widetilde H}$ 共轭再送 $r\downarrow0$。

压回原层，$U_{\lambda f}\in\mathcal A$。横移及物理伸缩均保持 $\mathcal A$，所以 $f$ 的任意横移和自变量的正倍缩放亦可用，乘上的常数已可任取。由 $f\ge0,\ f\ne0$，将之按积分归一、缩小支撑即为一族近似恒等。对任意连续紧支实函数 $g$ 先卷积，再用 Riemann 和一致逼近，使用光面测度的加性及强收敛得 $U_g\in\mathcal A$。对至多二次增长的连续 $g$ 用[光面测度的二阶矩](../action/moment.md#无穷远不留权)撤去远端截断。特别
$$
                   e^{itQ}\in\mathcal A\qquad(t\in\mathbb R).        \tag{10}
$$

由[倒振子的满射证明](../weakform/onto.md#从倒振子读出满射)，只用 (10)、$H$ 的正时共轭保持 $\mathcal A$、$W,W^*$ 与 $\mathcal A$ 交换，即得 $W_t$ 满射并恢复 $b$ 的自伴核心。因而可用 $Z_t$ 表双向的楔自同构群，$W_t=Z_{-t}$ 对 $t\ge0$。

## 两份平移

现在归纳极限等同原空间，$\widetilde H=H_\infty$ 是 $Z_t H Z_{-t}$ 的整数时刻极限，按形式单调性也是全实正时刻的极限，故受整个 $Z$ 群保持。$H,H_\infty$ 的正时共轭在 $\mathcal A$ 上相同，见[两份正向作用](../weakform/onto.md#两份正向作用在固定代数上一致)。这里 $\mathcal A$ 由时刻一的固定代数生成，这些结论已足够。令 $e^{itL}=G_t Z_t$ 为[物理伸缩与角向作用](../copy/remainder.md#在固定代数内产生伸缩)的乘积。用 (10) 及[倒振子极限](../weakform/onto.md#从倒振子读出满射)对每个 $t\ge0$ 得 $e^{-itL}=G_{-t}W_t\in\mathcal A$，取逆即有全群。$L$ 作用时 $Q$ 和 $H_\infty$ 的伸缩律与该文完全相同，因 $Z_t$ 全群已保持 $H_\infty$。

故[两份正平移的最后一步](../copy/remainder.md#两份正平移)原样给出强交换的
$$
       H=H_\infty+H_{\rm r},\qquad
       Z_t H Z_{-t}=H_\infty+e^{-2t}H_{\rm r},
$$
且 $H_{\rm r}$ 与全部光面读数及其物理平移强交换。该步只需要刚才的代数与缩放恒等式。结合已得的 $\ker R\subset\ker\mathsf M$，可用[两份径向质量和高斯分解](../weakform/active.md)及[原点标签的正自伴作用](../weakform/beta.md)的全部推导，它们所用的压强后果已在前面分别给出。

若另有 $\mathcal R\ge h H,\ h>0$，由[正时伸缩的能量界](../weakform/semigroup.md#结论)，$H[e^{itL}\xi]\le e^{-2ht} H[\xi]$ 对 $t\ge0$ 成立。径向部分用该处 (2)，横向动能按 $e^{-2t}$ 缩放，可先把 $h$ 降至至多一。但 $H_{\rm r}$ 与 $L$ 强交换，所以
$$
           H_{\rm r}[\xi]\le e^{-2ht}H[\xi]\qquad(t\ge0).
$$
于是 $H_{\rm r}=0$，由[全质量交换的推论](../modulus/criterion.md#回到一枚磁分量)得到全阶磁共形。
