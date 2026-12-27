# 在三个不同时向的平面同时控制局部操作

**研究推导，待复核。** 用[真实选频上盖与平顶近基态](state.md)。记 $D=D_R=RH$、$\psi=\psi_{R,W}$，$\sigma=\omega_{R,W}$ 为近基态在正平顶中的[位置平均](stripe.md#将正平顶的近基态移到原点)。此处只取
$$
            E_R(\psi)\le C_0 W^2 ,
              \qquad \eta_W\le e^{-W},
$$
后者是 $K_{R,W}$ 的近基态谱带宽度。两项在每份 $R$ 上可同时选定。用 $J_R(h)$ 记三分量的厄米实时间磁通读数，空间时间都以 $R$ 为单位。法向分量是[一次读数](stripe.md#一次法向读数)的 $X_R$，切向用[同一带内式 (4)](../lattice/real.md#从空板撤去到有限能带)的 $-i A_{\rm E}^i$ 约定。以下将原来只控制法向的局部三半次矩扩展到这整个守恒向量。

## 操作与读数

在一个固定有界时空盒 $C$ 内取等距列 $V$。列标签空间 $\mathcal K$ 可取任意可分 Hilbert 空间，$V$ 把态空间送到 $\mathcal K$ 与原空间的张量积。每枚标签分量在 $\mathfrak F_R(C)$ 内。令
$$
   \partial V=(1\otimes D)V-VD,\qquad
            \|(\partial V)u\|\le L\|(1+D)^{1/2}u\| .               \tag{1}
$$
此式要求 $V$ 把 $\operatorname{Dom}D$ 送到 $\operatorname{Dom}(1\otimes D)$，在该域满足所列界。于是
$$
        \|(1\otimes(1+D)^{1/2})Vu\|
                         \le(1+L)\|(1+D)^{1/2}u\|
$$
由型估计和闭性得到。记
$$
             \mathcal W(V)=\sigma(V^*\partial V)
$$
为按原物理时间计算的平均能量差。在本页固定 $R$ 后允许 $L$ 很大。

取实光滑三分量测试 $h$，支在 $C$，$\|h\|_{C^8}\le1$。对任意作用于标签的有界自伴 $\xi$，令 $\Phi(s)=s^2+|s|^3$。则存在常数 $A$，只依赖固定参数、选频和能量上界、支撑盒以及平顶中的平均窗，满足
$$
 \boxed{\quad
 \left|\sigma\!\left(V^*(\xi\otimes J_R(h))V\right)\right|
    \le A\left(1+ \mathcal W(V)_+
             +\sigma\!\left(V^*(\Phi(\xi)\otimes1)V\right)\right)
                  +\mathcal R .
 \quad}                                                            \tag{2}
$$
这里 $\mathcal W(V)_+=\max\{\mathcal W(V),0\}$。可取
$$
    0\le\mathcal R\le C_R(1+W+L+\|\xi\|)^{12}e^{-W}.
                                                                    \tag{3}
$$
$C_R$ 可依赖该份物理模型，但不依赖 $V,h,W$。若先取 $R$，再令 $W$ 足够大，则对 $L,\|\xi\|$ 有界或只在 $W$ 上作固定幂增长，余项可任意小。

## 三份法向

除去水平面，固定沿两个坐标轴的两份小非零快度。取相应时向的单位法协向量并连同原法向，三者张成全空间。每个时向 $n$ 的空间平面在原坐标下形如
$$
                       y\mapsto z_n(y)=(v_n\cdot y,y).
$$
取 $|v_n|$ 充分小，使 $|v_n\cdot y|<c W$ 于 $y/W\in\operatorname{supp}\rho$，其中 $c$ 取自[平顶内演化 (5)](stripe.md#将正平顶的近基态移到原点)。只要求证明 (2) 在 $h=n h_0$ 时成立，$h_0$ 的导数界可增加固定倍数。

说明为何对 $n$ 的每一选择，存在同一类估计
$$
  \left|\sum_j s_j (u,\alpha_{z_n(y_j)}(J_R(n h_0))u)\right|
         \le C\left(E_R(u)+\|u\|^2\sum_j\Phi(s_j)\right).           \tag{4}
$$
各 $y_j$ 在原空间相距至少充分大的固定常数，$s_j$ 任意实数。原法向已由[所有荷扇区的法向估计 (2)](moment.md#实时间旋转的能量)给出。其余两向用[楔模群对中性观测的几何作用 (1)](../lattice/geometric.md#结论)和[真实平移的推进 (1)](../lattice/boost.md#楔区的实子空间)。

这两处原以有隙配平点表述，所用前提在此仍成立。确实楔场词的实标准空间使用的是两侧小开集循环性、类空交换和光锥谱。真空模群的几何作用、楔对偶及提升在[单侧真空的楔构造](../lattice/wedgeall.md#结论)中取得。将真空上的右乘传给全点词空间，只用上述提升、对侧场词的图交换、[实时间共同域](../lattice/fullmass.md#结论)及时间卷积，不须真空外能隙。故对每个所选方向，中性流在全部扇区由一枚共同酉作推进，其能量共轭由 $H\ge|\mathbf P|$ 界在 $C H$ 之下。不要求点单极本身按标量变换。推进把 $z_n(y)$ 变成同时平移，空间中心仍有共同间距。先取全时空 Gevrey 测试，将读数变到法向，再对光滑测试用固定 $R$ 的带内估计和时间分部积分逼近。具体固定盒上有
$$
             \|J_R(h)u\|\le C_R\|h\|_{C^8}\|(1+D)^{1/2}u\| .       \tag{5}
$$
这是[带内平方根界](../lattice/fullmass.md#两种线性场)配四次时间分部积分即可。故 (4) 对所有能量型域向量成立。

## 能量差的同时计算

在 $W\operatorname{supp}\rho$ 内取格距 $a$ 的有限平移网格，$a$ 大到既满足 (4)，又使平移 $z_j=z_n(y_j)$ 后的盒彼此严格类空且留有时间余量。令 $V_j=\alpha_{z_j}(V)$，$\mathbb V$ 为全部 $V_j$ 的乘积等距列，标签作张量积。由 (1)，
$$
 E_R(\mathbb V\psi)
    =E_R(\psi)+\sum_j
                (\psi,\alpha_{z_j}(V^*\partial V)\psi).
                                                                    \tag{6}
$$
能量在标签上作用恒等。说明无界导数的处理。在能量域上每个因子的实时间共轭可求强导数。计算
$\mathbb V^*\alpha_s(\mathbb V)$ 时，对充分小 $|s|$，不同盒的因子可交换，故恰为 $\prod_j V_j^*\alpha_s(V_j)$。可数标签先取有限部分，在强拓扑复原。右端作用到 $\operatorname{Dom}D$ 中向量时，用逐项差商，各未移位因子等于一，故得到 (6)。等式按 (1) 延至型域。

在 $\mathbb V\psi$ 上，按各标签上 $\xi$ 的联合谱分解使用 (4)，系数取相应本征值，亦即先用有限谱逼近 $\xi$。可同时用 (6) 计算右边的能量。对第 $j$ 份标签及第 $j$ 处的流，所有别处的操作都可以穿过该流相消，因[严格类空强交换](../lattice/wedgeall.md#结论)。先取流的有界谱截断，随后用 (5) 取极限。因此
$$
 \begin{aligned}
 \left|\sum_j(\psi,\alpha_{z_j}(F)\psi)\right|
       &\le C\left\{E_R(\psi)+
                  \sum_j(\psi,\alpha_{z_j}(P+T)\psi)\right\},\\
       F&=V^*(\xi\otimes J_R(nh_0))V,\qquad
       P=V^*\partial V,\quad T=V^*(\Phi(\xi)\otimes1)V .
 \end{aligned}                                                     \tag{7}
$$
注意 $P$ 使用**原来的**物理时间，(4) 已将移位后所有测量结果的代价统一估为原能量。

## 移回同一位置平均

在 (7) 中每个 $j$ 的平移可在取期望后改为 $(0,y_j)$，每处误差至多 (3)。具体地，$F,P,T$ 均为盒中局部算子的矩阵元极限。$T$ 本身有界，$F$ 用谱截断，$P$ 用 $V^*\alpha_s(V)$ 的一阶差商，每一步只需固定稍扩大盒。时间平移的共轭可由 $K_{R,W}$ 的平顶演化与内部旋转代替，内旋转在期望中消失，因为 $\psi$ 有确定荷，$K_{R,W}$ 保持所有荷。令
$$
      \psi'=e^{-i(v_n\cdot y_j)(K_{R,W}-\inf\operatorname{spec}K_{R,W})}\psi.
$$
则 $\|\psi'-\psi\|\le C W e^{-W}$，且该差仍在同一低谱带内。按[近基态能量 (4)](stripe.md#将正平顶的近基态移到原点)在整个带上一致的证明，
$$
          \|(1+D)^{1/2}(\psi'-\psi)\|\le C(1+W)^2e^{-W}.
$$
分别用 (1)、(5) 和 $\|T\|\le\Phi(\|\xi\|)$ 即有 (3)。以上按 $W$ 对固定 $R$ 充分大计算。

每格独立地以概率 $\rho(y_j/W)/\|\rho\|_\infty$ 保留，在保留子集上使用 (7)，再对删格和一胞内的格网平移积分。乘 $\|\rho\|_\infty W^{-2}$ 后，$E_R(\psi)$ 项至多 $C_0 a^2\|\rho\|_\infty$，其余各项均是同一 $\sigma$ 下的期望，误差合计仍在 (3) 内。三份方向相加证明 (2)。只使用 (6) 的非负性也有
$$
                  \mathcal W(V)\ge -C_0 a^2\|\rho\|_\infty
$$
取水平面即可，此处不必改动时间。
