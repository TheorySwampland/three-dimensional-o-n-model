# 测一侧逐层线性预测的反射范数

**条件推导，待复核。** 三维最近邻自由 XY 取磁化率阈值 $\beta_\chi$。思路出自[横向逆核的分离块](../../../ising-to-o-n/work/xy-cft/axis/dilute.md#横向二点的有限图公式)。这里只用完整横向周期柱，先丢掉中间一半柱子上的读数，在一侧取一次逆矩阵。判据只看前缀指示的反射平方范数，左右两侧始终相隔宏观距离。它在用真空逆核及相同时间间隙构造的参照模型中成立。实际的硬端面比较尚未证明。

## 一个反射平方

记 $G(x)=\langle z_0\bar z_x\rangle_\infty$、$X_R=\sum_{Q_R}G$、$a_R^2=X_R/R^3$。在[标准柱](../../../ising-to-o-n/work/os/vector/twist.md#把三维环带压到一个标准柱体)补上横向两组周期边，端面编号 $0,H=2R+2$，均固定第一轴正向。横截面点数 $B=(8R+1)^2$。令 $l=\lfloor H/4\rfloor$，$I=\{1,\ldots,l\}$，$\vartheta i=H-i$。对 $i,j\in I$ 取
$$
 \begin{aligned}
   Y_i&=B^{-1/2}\sum_z\sin\theta_{i,z},\qquad m_i=\langle\cos\theta_{i,0}\rangle,\\
   A_{ij}&=\langle Y_iY_j\rangle,\qquad
   C_{ij}=\langle Y_iY_{\vartheta j}\rangle,\qquad
   D=A^{-1} C A^{-1}.
 \end{aligned}
$$
$A$ 严格正定，因有限图密度处处正。又 $0\preceq C\prec A$，用过中面的反射正性及两张表的联合正定性。对 $\mathcal F_*$ 为中面全部角所生成的资料，有
$$
    f^\mathsf TD f=
        \left\|\mathbb E\left[\sum_{i\in I}(A^{-1}f)_iY_i
                                  \ \middle|\ \mathcal F_*\right]\right\|_2^2 .
                                                                    \tag{1}
$$
确实给定中面两侧独立同律。故只反演 $A$ 即可测量判据。

原自由侧壁、横向周期的柱曲率分别写 $T_R,\widehat T_R$。有限图上有两面界
$$
     \boxed{\qquad
         T_R\le\widehat T_R\le B m^\mathsf T D m\le 4\widehat T_R .
           \qquad}                                                 \tag{2}
$$
第一步是[两端角相位的单调性](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)。整体旋转及横向平移给
$$
      m=\beta_\chi(A+C)e_1,\qquad
                 \widehat T_R=B\beta_\chi^2 e_1^\mathsf T C e_1 .
$$
写 $P=A^{-1/2} C A^{-1/2}$，在 $A^{1/2}e_1$ 上用 $P\preceq P(1+P)^2\preceq 4P$ 即证。没有要求 $P$ 一致远离一。也可任意选取时间层子集，只须保留第一层、保持反射和两边不交。

## 前缀判据

假设[非零全格距磁极限](../../../ising-to-o-n/work/xy-cft/normalization.md)，取[磁维数](../../../ising-to-o-n/work/xy-cft/endpoint/strict.md) $\Delta<\nu<1$。记 $e^{(k)}=\mathbf1_{[1,k]}$，
$$
       L_R=1+\frac{X_R}{R}\max_{1\le k\le l}
             (R/k)^{2\nu}\,(e^{(k)})^\mathsf T D e^{(k)} .
                                                                    \tag{3}
$$
下列两种检验各自足够。

* 若 $L_{2^j}$ 一致有界，则 $T_R$ 在全部半径一致有界。
* 只要存在常数 $K<\infty$ 使
$$
      \limsup_{n\to\infty} n^{-1}
              \#\{1\le j\le n:L_{2^j}\le K\}>\Delta/\nu ,          \tag{4}
$$
  就有正上密度的好柱，且可保持磁场可见，见[同一批步上的选列](../shell/banach.md#条件)。例如只知道前缀上 $L$ 的某个正矩或 $\log(1+L)$ 的均值的下极限有限，就能用 (4)。若在全部充分长前缀上有相同的比例裕量，也得到正下密度。

这两项同样适用于预先只读第一层及 $I$ 中所有二进时间，或任意固定比例的几何网格。此时 (3) 用网格上的初段，$k$ 是末点的实际时间，因而矩阵阶数可取 $O(\log R)$。末节的参照估计使用完整的 $I$。

## 真层的单调性与一次回代

把原柱的两个固定端识别为同一层，得到时间周期 $H$ 的图，先在第零层施一个有限共同纵场，再送到正钉。对 $1\le i<j\le H/2$，取 $t\mapsto i+j-t\bmod H$ 的反射。第零层和 $i$ 在同侧。按[单侧磁场的折叠](../../../ising-to-o-n/work/xy-cft/arm/spread.md#单侧磁场的镜向移动)，$m_i\ge m_j$。这里有两道反射缝，因为 $H$ 为偶数，它们都是过格点层，或都是过相邻层中间。前者只需各自把面内作用平分，后者的跨缝边均为自镜像边，所引坐标展开不变。另有
$$
                     m_i\le W_{i-1},
$$
$W_d$ 为半径 $d$ 立方盒外正钉时的中心纵磁化。先把以该点为心的盒外固定到零角，盒内没有周期重合。$W_0$ 可替换为一。

令 $m_{l+1}=0$ 仅用于截断。由 (2)、(3) 及 $D$ 半范数的三角不等式，
$$
 \sqrt{T_R}\le C\sqrt{L_R}
       \sum_{k=1}^l(k/R)^\nu\frac{m_k-m_{k+1}}{a_R}
   \le C'\sqrt{L_R}\left[\frac{R^{-\nu}}{a_R}
       +\sum_{j:\,2^j<l}
             (2^j/R)^\nu\frac{W_{2^j}}{a_R}\right].                \tag{5}
$$
第二步按 $2^j< k\le 2^{j+1}$ 对磁化差求和。对稀疏时间子集用下一个保留时间替代 $k+1$ 即可。

取 $R=2^n$，固定 $\Delta<\nu'<\nu$，置
$$
  b_n=\frac1{a_{2^n}}
       \max\left\{2^{-\nu' n},\
           \max_{0\le j\le n}2^{-\nu'(n-j)} W_{2^j}\right\}.
$$
由 $W$ 不增，$b_n\le(a_{2^{n-1}}/a_{2^n}) b_{n-1}$，而 (5) 中方括号的一整列至多为 $C b_{n-1}$，用 $\nu-\nu'>0$ 求和。由[同柱磁化界 (2)](../shell/same.md#中面的一臂单位)，有固定 $\theta<1/2$ 满足
$$
 b_n\le\max\left\{
     2^{-\nu'}\frac{a_{2^{n-1}}}{a_{2^n}} b_{n-1},\
                  C L_{2^n}^\theta (1+b_{n-1})^{2\theta}
                              \right\}.                            \tag{6}
$$
所引磁单位为轴值的平方根，和本页 $a$ 可比。$\nu'>\Delta$ 使第一项的线性系数最终严格小于一。如果 $L_{2^n}$ 有界，则 $b_n$ 也有界，回到 (5) 得二进柱界。一般 $R$ 可选 $R/32\le r\le R/16$ 的二进半径，把一侧固定面用有界多个半径 $r$ 的小片覆盖，每片外四倍盒之外都可接到另一端，按[串联与分片](../../../ising-to-o-n/work/lee/series.md#串联与分片)及[标准柱比较](../../../ising-to-o-n/work/os/vector/twist.md#把三维环带压到一个标准柱体)至多付 $CT_r$。

再取 $\Delta<\sigma<\nu'$。在一切充分大 $n$，$c_n=\log_2\max(1,b_n)$ 每步至多增长 $\sigma$。固定 $K$，由 (6) 若 $L_{2^n}\le K$ 且 $b_{n-1}>A(K,\sigma)$，则 $c_n-c_{n-1}\le-(\nu'-\sigma)$。其余满足 $L_{2^n}\le K$ 的步上有 $T_{2^n}\le C(K,\sigma)$。故对每个前缀
$$
   \#\{j\le n:T_{2^j}\le C(K,\sigma)\}
       \ge \#\{j\le n:L_{2^j}\le K\}
                 -(\sigma/\nu')n-O_{K,\sigma,\nu'}(1).
$$
令 $\sigma,\nu'$ 分别足够靠近 $\Delta,\nu$ 即得 (4) 的推论。因 $X_{2^{j+1}}/X_{2^j}\to2^{3-2\Delta}$，可用同一比例取磁场可见的步。这部分只用前缀，不对任意平移后的长区间假定初始 $b$ 已经有界。

## 保持中间空隙的真空参照

仍假设非零全格距磁极限。令 $q(i-j)$ 为全格零场点积逆核在横截面上的和乘二，即一维乘子
$$
              \widehat q(t)=2/\widehat G(t,0,0),\qquad \widehat q(0)=0 .
$$
用[整层差的谱表示](../../../ising-to-o-n/work/xy-cft/kelvin/yukawa.md#层差与轴向乘子)定义非零频率，乘二因为 $Y$ 是一个实分量。先取无限格逆核，再把 $q$ 限制到 $J=\{1,\ldots,H-1\}$。取 $q_{JJ}^{-1}$ 在 $I\cup\vartheta I$ 上的子矩阵，得到参照 $A_0,C_0$，记 $D_0=A_0^{-1}C_0 A_0^{-1}$。则
$$
   0\le(e^{(k)})^\mathsf T D_0 e^{(k)}
           \le C \frac R{X_R}\left(\frac{k}R\right)^2
                   \qquad(1\le k\le l).                            \tag{7}
$$
因此在 (3) 可只取 $(e^{(k)})^\mathsf T(D-D_0)e^{(k)}$ 的正部。这里 $q_{JJ}$ 是有限区间外杀死的跳跃核。没有把其逆等同于真硬柱的横向核。

由[全格逆核分解](../../../ising-to-o-n/work/xy-cft/kelvin/inverse.md#结论)，$\widehat q(t)=2\Psi(2-2\cos t)$，$\Psi$ 是在零点取零的完全 Bernstein 函数。于是 $b(j)=-q(j)$ 在 $j\ge1$ 非负且不增。确实将 $\Psi$ 写成非负线性项及 $s/(s+\lambda)$ 的正混合；一维 $(\lambda+2-2\cos t)^{-1}$ 的 Fourier 系数为 $c_\lambda e^{-\kappa_\lambda|j|}$，其中 $2\cosh\kappa_\lambda=2+\lambda$。故
$$
           r b(r)\lesssim \widehat q(1/r)\asymp X_r^{-1}.           \tag{8}
$$
首步将 $j\in[r/2,r]$ 的跳率求和，后一步由[截断逆能量](../../../ising-to-o-n/work/large-charge/boxcapacity.md#以可截断的二次型比较逆能量)所用的全格乘子比较。也可直接用上引层差的 Yukawa 表示。按球壳求和，主项可比于 $\int\min(r^2,a^{-2})\,d\mu(a)$，这又与 $1+\widehat G(1/r,0,0)$ 在加一后可比，余项为 $O_\epsilon(r^\epsilon)$，因 $X_r=r^{3-2\Delta+o(1)}$ 可吸收。

对 $J$ 上任意向量，延零后的 Fourier 平方在 $|t|\le c/R$ 内至多占一半，只须 $c$ 充分小并用 Cauchy。故 $q_{JJ}\succeq (c'/X_R)\mathbf1$，此处 $\mathbf1$ 表单位矩阵。$q_{JJ}^{-1}$ 的跨中面块按反射编号为半正定：在 $q$ 上左半与反射右半之间的块取负后是半正定，因为 $b(H-i-j)$ 为正指数混合且 $H-i-j\ge2$。消去中层只再加一个正的秩一项。然后用对称、反对称两块的逆序即得。故 $0\preceq C_0\prec A_0$。

写 $Z=J\setminus(I\cup\vartheta I)$，从 $q_{JJ}$ 中消去 $Z$ 后的矩阵记作 $Q_*$。令 $B_*$ 为 $Q_*$ 左右跨块的负号，仍按反射编号。由 Schur 公式它逐项非负，因为 $q_{ZZ}^{-1}$ 逐项非负，后者可按跳跃矩阵的几何级数展开。另一方面用 $P_0=A_0^{-1/2}C_0 A_0^{-1/2}$ 有
$$
      B_*=A_0^{-1/2}P_0(1-P_0^2)^{-1} A_0^{-1/2}\succeq D_0 .
$$
当 $k\le l/2$ 时，每个前缀点到 $Z$ 及反射前缀的距离至少 $c R$。直接项的前缀和由 (8) 至多 $C k^2/(R X_R)$，经 $Z$ 的项至多
$$
             \|q_{ZZ}^{-1}\|_{\rm op}\,|Z|
                 \left(\frac{Ck}{R X_R}\right)^2
                           \le C k^2/(R X_R).
$$

对更长前缀，用 $B_*$ 的逐项非负性只须估全前缀。设 $\kappa_i=\sum_{j\notin J} b(|i-j|)$。令 $g$ 在 $I$ 上为零，在 $\vartheta I$ 上为一，在 $Z$ 上线性插值。由消元最小能量及 $Q_*$ 的行和至少为原来保留位置上的 $\kappa_i$，
$$
  \mathbf1^\mathsf T B_* \mathbf1
       \le g^\mathsf T q_{JJ}g-\sum_{i\in\vartheta I}\kappa_i
       \le C R \sum_{j\ge1} b(j)\min\{1,(j/R)^2\}
       \lesssim R/X_R .
$$
这里 $\mathbf1$ 是全一列向量。行和不减是因为被消去部分的行和非负、交叉块非正、消去部分的逆逐项非负。减掉的项正好扣除右端直接出界；余下的出界只来自 $Z$，每次跳距至少 $cR$。末步对 (8) 分壳，用 $0<3-2\Delta<2$。这证明 (7)。

即使知道体内正场二点接近零场，取逆和消去中间层也可能放大误差。这里还需控制真实 $D$ 对上述参照的单侧超出量。
