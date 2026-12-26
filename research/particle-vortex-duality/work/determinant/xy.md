# 原格余弦 XY 的三向恒源与开盒流

**研究推导，待复核。** 固定 $0<\beta<\infty$，格距一，三维最近邻余弦 XY。取[真实 Fourier 净流](../lattice/cosine.md) $n$，向正方向计，$\partial n$ 为净出量。每条边用 $w(j)=I_j(\beta)$ 作权，$I_j$ 是修正 Bessel 系数。下文全部对数配分使用归一 Haar 测度，所以没有另加每边常数。只在最后一节要求有序。

## 开边与周期边

记 $Q_l=\{0,\ldots,l-1\}^3$，$E_l$ 为三个正方向起点在 $Q_l$ 的全部边。称只在所有相邻边都在 $E_l$ 的顶点查 $\partial n=0$ 为开边条件。取
$$
   Z_l^{\rm o}(h)=
       \sum_{\rm 开边}\prod_{e\in E_l}w(n_e)e^{h_{i(e)}n_e},
                   \qquad h\in\mathbb R^3 .
$$
$Z_l^{\rm p}$ 则将出边绕回成周期，在每站查散度零。$Z_l^{\rm f}(0)$ 在不绕回的同一 $E_l$ 上每个顶点都查散度零。则
$$
 \boxed{\qquad
    P(h)=\lim_l l^{-3}\log Z_l^{\rm o}(h)
        =\lim_l l^{-3}\log Z_l^{\rm p}(h),\qquad
    P(0)=\lim_l l^{-3}\log Z_l^{\rm f}(0).
       \qquad}                                                      \tag{1}
$$
前两份收敛对实紧集一致。$P$ 有限凸，记
$$
              G(h)=P(h)-P(0),\qquad A=G^*,\qquad
              H(s)=s\log(1+s),\qquad B(s)=s\log(2+s)
                 \quad(s\ge0).
$$
以下常数只依赖 $\beta$ 和所定紧集，另有依赖时写明。由[Bessel 级数](../lattice/cosine.md)和相邻项比值，
$$
 \begin{aligned}
       |\log w(j)|&\le K(1+B(|j|)),\qquad
       \sum_{j\in\mathbb Z} w(j)e^{a j+c B(|j|)}<\infty
                                    &&(a\in\mathbb R,\ c<1),\\
       |\log w(j+l)-\log w(j)|
            &\le |l|\big(K+\log(1+|j|+|l|)\big)
                \le \tau B(|j|)+K_\tau B(|l|)
                                    &&(\tau>0).
 \end{aligned}                                                       \tag{2}
$$
第二行先用 $w(j)$ 在 $j\ge0$ 时介于 $(\beta/2)^j/j!$ 和该量乘 $e^{\beta^2/4}$ 之间，再在 $|l|$ 小于或大于 $c_\tau |j|$ 两部分估计。

将大立方铺成边长 $b$ 的小立方，并留至多 $O_b(l^2)$ 站。大盒开边条件蕴含各小盒的开边条件，余站只用 $\sum_j w(j)e^{h_i j}=\exp(\beta\cosh h_i)$。故开边每点对数有极限，等于各边长值的下确界。零表给共同下界，局部一致收敛由凸性。边长比趋于一的长方盒亦然，反向只需用这些长方盒铺更大立方。

在零源把开边表按剩余顶点的整数散度分组。每个指定表的权不超过 $Z_l^{\rm f}(0)$，由[角积分取模](../thermal/character.md#保留单个扇区增边)。按 (2)，$\sum |n_e|>K l^3$ 的总权在 $K$ 足够大时比零表小指数阶，其余只含 $\exp(O(l^2\log(2+l)))$ 种散度表。故 (1) 的零源式成立。

## 可微倾斜下的局部样本

固定 $P$ 的可微点 $h$，$a=\nabla P(h)$。在 $Z_l^{\rm o}(h)$ 的归一权下，令 $N_l$ 把每个起点的三向净量插为 $[0,1]^3$ 上边长 $1/l$ 的分胞常数。则 $N_l\,dx$ 依概率弱星趋于 $a\,dx$。此外有固定 $K_h<\infty$ 使下列选取成立。任意固定 $0<\delta<1/10$，以 $D_\delta$ 为距边界小于 $\delta$ 的带。有一族样本使
$$
 \begin{gathered}
      N_l\,dx\rightharpoonup a\,dx,\qquad
      \int B(|N_l|)\le K_h,\qquad
      \int_{D_\delta} B(|N_l|)\le K_h\delta,\\
      \liminf_l l^{-3}\log
                 \sum_{\rm 样本}\prod_e w(n_e)
                                \ge P(0)-A(a).
 \end{gathered}                                                       \tag{3}
$$
第一项指这族样本中的任意选择列。$K_h$ 可对 $h$ 的固定紧集共用。

确实在单位立方的固定轴向小盒内把倾斜改为 $h+z$。按开边切分及剩余区域分块，额外对数矩除以 $l^3$ 的上极限至多为该盒体积乘 $P(h+z)-P(h)$。可先取有理端点按统一网格切分，边缘只多 $O(l^2)$ 个自由站。以各轴向小 $z$ 做指数 Markov，给该盒流量的概率收敛。以 (2) 在 $D_\delta$ 付 $\exp(c\sum B)$，在其余长方盒仍用开边压强。前者逐边求和，故
$$
       \limsup_l l^{-3}\log E_h
           \exp\left(c l^3\int_{D_\delta} B(|N_l|)\right)
                                      \le K'_h\delta
$$
对某个 $c>0$ 成立，全盒同理。于是两份大小限制以概率趋于一成立，并有共同一次积分界。依次保留趋于无穷但增长足够慢的有限批有理小盒读数，取得第一行且总概率至少 $1/2$。在这些表上去掉倾斜因子，因 $P(h)-h\cdot a=P(0)-A(a)$，即得 (3)。

## 壳内的无散修正

以下证明对 (3) 中任何样本有一份支在开立方内部的实边表 $r_l$，散度精确为零，且
$$
 \begin{aligned}
     r_l(e)&=n_e-a_{i(e)}
               &&\text{若起点离壁至少 }\delta l,\\
     \limsup_l l^{-3}
          \sum_{x/l\in D_\delta}\sum_i B(|r_l(x,i)|)
                   &\le K'_h\delta .
 \end{aligned}                                                       \tag{4}
$$
这个版本需要 $L^1$ 的弱收敛，不使用样本的平方矩。以下限制 $\delta<1/20$，取 (3) 的边带宽度为 $2\delta$，更窄处只减小上界。将 $n-a$ 视为对偶格闭二形式，沿坐标按 $1/l$ 缩放。每个以原站为中心的格立方中，同一分量的两相对面值沿法向线性插值、切向取常值，得二形式 $\omega_l$。于离壁 $3/l$ 以上处闭，因为每个原内站散度为零，相邻立方的切向迹相合。每张对偶小面的积分为相应边的 $(n_e-a_{i(e)})/l^2$。在内域的紧支连续测试上，$\omega_l$ 弱趋于零，由 (3) 及一格平移只改连续测试的模量得到。

取一份支在中心半径 $1/10$ 内的光滑概率核 $\zeta$，于距壁至少 $\delta/8$ 的域中作平均同伦，
$$
      \alpha_l(x)=\int\zeta(p)\int_0^1 t\,
           \iota_{x-p}\omega_l(p+t(x-p))\,dt\,dp,\qquad
                      d\alpha_l=\omega_l .
$$
$\iota$ 为向量内乘。对光滑形式，等式由把 $p+t(x-p)$ 的拉回对 $t$ 微分再积分得到。此处可先将 $\omega_l$ 按远小于格距的半径磨光。同伦积分核在 $y\ne x$ 光滑且模至多 $K|x-y|^{-2}$，因为令 $y=p+t(x-p)$ 后 Jacobian 为 $(1-t)^{-3}$，被积部分只在 $1-t\ge c|x-y|$ 非零，$|x-p|$ 有界。对每个固定格距送磨光宽度至零，可按该核和当前有限上界传递所有线积分，面的积分由切向迹相合传递。故下文的格外差分等式精确成立。

在任一距壁固定正距的相关格键集上，$1<p<3/2$ 时有
$$
                     l^{-3}\sum_e
                        \left|l\int_e \alpha_l\right|^p\to0 .       \tag{5}
$$
这里 $e$ 是长 $1/l$ 的对偶键。将核以光滑切口在半径 $\eta$ 附近分开。远部对 $x$ 所给测试是紧支连续函数的紧族，故趋零一致。近部按对偶立方 $Q$ 分组，记 $m_Q=l^{-3}\sup_Q|\omega_l|$，则 $\sum_Q m_Q\le K_h$。每枚 $Q$ 对该键平均的贡献至多
$$
       K m_Q (\operatorname{dist}(Q,e)+1/l)^{-2}
              \mathbf1_{\operatorname{dist}(Q,e)\le 2\eta}.
$$
距离小于一格时直接在该小立方内积分核。按格尺度求 $p$ 次和并开根，每一项至多 $K m_Q(\eta+1/l)^{3/p-2}$。由三角不等式求和再送 $\eta\downarrow0$ 得 (5)。

取光滑切口 $\chi$ 在离壁 $\delta/3$ 内为零，离壁 $2\delta/3$ 以上为一，导数至多 $K/\delta$。在对偶键上以起点取 $\chi$，置
$$
             *^{-1}r_l=d_{\rm lat}
                           \left(l^2\chi\int_e\alpha_l\right),
$$
键表在支撑外置零，方向约定使 $\omega_l$ 代表 $*^{-1}(n-a)$。此处按对偶面作外微分。散度严格为零，内部有 (4) 的第一式。带内由乘积差分，每面值的模至多为原值的模加上邻键上 $K\delta^{-1}|l\int_e\alpha_l|$ 之和，(3)、(5) 及 $B(u)\le K_p(u+u^p)$ 得第二式。证明沿任意满足 (3) 的选择列成立，故其上极限对这批样本一致。

## 保持散度的整数化

在有限图上，给定实流 $b$，每站散度是整数。存在随机整数表 $\widehat b$，散度不变，逐边为原值的向上或向下取整，且 $E\widehat b=b$。沿[非整数边回路](../insertion/repair.md#整数化与费用)，向正负两边分别推到首个整数。以使当前流不变于平均的两概率随机选择方向，每轮至少减少一个非整数边，得到断言。因此对任意给定整数表 $u$，
$$
           E\sum_e B(|\widehat b_e-u_e|)
                        \le K\sum_e B(|b_e-u_e|).
                                                                    \tag{6}
$$
逐边差不足一时由平均性，超过一时由 $B(2s)\le4B(s)$。

再记一条计数和配分比较。若边数至多 $K_0 l^3$，每个样本 $u$ 送到一个整数表 $\widehat b$，且
$$
       l^{-3}\sum_e B(|u_e|)\le K_1,\qquad
       l^{-3}\sum_e B(|\widehat b_e-u_e|)\le\gamma,
$$
则由 (2)，对每个固定 $\tau>0$，
$$
 l^{-3}\log\frac{\prod_e w(\widehat b_e)}{\prod_e w(u_e)}
                         \ge-\tau K_1-K_\tau\gamma .
$$
每个像的可能原像数不超过
$$
       \exp\{l^3[a\gamma+K_0\log\sum_{j\in\mathbb Z}
                                          e^{-aB(|j|)}]\}.
$$
这是对整数差表给独立权得到。先送 $\gamma\to0$，再送 $a\to\infty,\ \tau\to0$，均不损失体积率。恒源配对的误差只需 $K_h\gamma$。当 $l^3$ 改为任一趋于无穷的尺度体积，论证不变。

将 (4) 的表 $a+r_l$ 卷回 $l$ 周期，$a$ 是三向常数表，散度零。按 (6) 在每个样本上选择一次整数化，使到 $n$ 的差代价至多 (6) 的右端。由 (4)、(3) 该值除以 $l^3$ 至多 $K_h\delta+o(1)$。应用上述配分比较，先送 $l$ 再送 $\delta\downarrow0$，得
$$
        \liminf_l l^{-3}\log Z_l^{\rm p}(h)
                     \ge P(0)-A(a)+h\cdot a=P(h).
$$
反向因周期表自动满足开边约束而成立。可微点在全空间稠密，各候选的单位体积对数在紧集上有共同振幅界且凸，因此 (1) 对所有实源成立。

## 方向和二次系数

周期式使 $G,A$ 都关于坐标置换和独立反号不变。由[共同无向图 (1)](../../../ising-to-o-n/work/continuity/cumulant.md#共同无向图)，每个环面上有
$$
              G(h+k)+G(h-k)\ge2G(h)+2G(k)
$$
的有限体积式，取极限亦然。另有
$$
 \begin{aligned}
      c_\beta e^{|h|_\infty}-K_\beta
             &\le G(h)\le\beta\sum_{i=1}^3(\cosh h_i-1),\\
       c_\beta H(|v|)&\le A(v)\le K_\beta B(|v|).
 \end{aligned}                                                       \tag{7}
$$
上式右端对角积分中的纯虚偏移逐边取模。左端只保留一份固定的常整数流，在最大分量上取同号、大小 $\lfloor c e^{|h|_\infty}\rfloor$，其余取零，$c$ 取小于 $\beta/4$ 的正数。由 Bessel 级数每份贡献给出下界。下行按共轭取值，大密度用第一行，零附近左侧用小源二次上界，右侧用有限凸函数过原点。尤其整个原格的三向代价在大密度是一次乘对数的阶。

现在要求最大磁化严格正，$\rho_\beta$ 为[自旋刚度](../../../ising-to-o-n/work/continuity/pressure-stiffness.md#结论)。则
$$
 \boxed{\begin{aligned}
   G(h)&\ge\rho_\beta |h|^2/2,\quad
          G(h)=\rho_\beta |h|^2/2+o(|h|^2)\quad(h\to0),\\
   A(v)&\le |v|^2/(2\rho_\beta),\quad
          A(v)=|v|^2/(2\rho_\beta)+o(|v|^2)\quad(v\to0),\\
   \operatorname{Lip}(\nabla A)&\le \rho_\beta^{-1}.
 \end{aligned}}                                                       \tag{8}
$$

为识别轴向，取时间周期也为 $l$。按[体电荷能量的传递 (1)](../../../ising-to-o-n/work/continuity/density-energy.md#结论)，此时 $Z_l^{\rm p}(\mu e_1)$ 是正迹类转移 $K_\mu$ 的 $l$ 次幂迹，横面周期边长 $l$。它介于 $\|K_\mu\|^l$ 与 $\|K_\mu\|^{l-1}\operatorname{Tr}K_\mu$ 之间。迹的对数至多 $C_\mu l^2$，直接在对角核积分取模即可，范数下界由零荷扇区给出。所以 $G(\mu e_1)=g_\beta(\mu)$，由[有序温度的轴向二次项 (2)](../../../ising-to-o-n/work/continuity/pressure-stiffness.md#结论)，$2G(\mu e_1)/\mu^2\to\rho_\beta$。

对任意 $h$，二阶差分不等式沿整数步归纳得 $G(nh)\ge n^2G(h)$。固定 $t>0$，取 $n=\lfloor t/r\rfloor$，因射线上的值随长度不减，
$$
             \lim_{r\downarrow0} 2r^{-2}G(rh)
                       =\inf_{t>0}2t^{-2}G(th).
$$
收敛局部一致，由 (7) 和凸性即可。极限二次齐次，仍满足同一差分式，将 $h,k$ 换成 $(h+k)/2,(h-k)/2$ 得反向式，故为二次型。立方对称及轴向值确定为 $\rho_\beta |h|^2$。由原差分式，$G-\rho_\beta|\cdot|^2/2$ 凸。故 $A$ 处处可微且梯度 Lipschitz，取共轭时最优源至多 $2|v|/\rho_\beta$，由局部一致性得 (8)。
