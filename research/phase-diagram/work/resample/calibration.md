# 用一张含噪表估计无磁化发散点

研究推导，待复核。三维最近邻三分量，活动轴一根。用[逐份温度余量](margin.md)把两温差距转为同一个有限盒读数。该读数不需要预先选择一对待区分的温度，且对输入的最大范数有显式常数。最后给出一项真实的温度协方差下界，那里仅对实际包含在发散集中的区间作推论。

## 有限盒读数

取 $D=63/4,\ L_*=\sqrt{0.759}$。在 $Q_R$ 中给定任一非负表 $z$。令 $0<l\le L_*$，在[活动标量核](margin.md#条件核的比较)取
$$
         w_i=l^2,\qquad H_i=l z_i,\qquad
                 \mathcal A(S)=\sum_{ij\subset Q_R} S_i S_j .
$$
$V=|Q_R|$，置
$$
      P_R(l,z;h)=V^{-1}\log\left\langle
                         e^{h\sum_{i\in Q_R}S_i}\right\rangle ,
          \quad P_R(0,z;h)=0 .
$$
取 $h_R=R^{-1/2}$，定义
$$
      \theta_R(z)=\inf\left\{l\in[0,L_*]:
                         P_R(l,z;h_R)\ge h_R^{3/2}\right\}.
$$
空集取 $L_*$。由对场从零积分均值，$P_R$ 随 $z$ 递减，随 $l$ 递增。更具体地，若 $z_i'\le z_i+D(l'-l)$ 在每点成立，$l'\ge l$，则 $P_R(l',z';h)\ge P_R(l,z;h)$，见[逐份比较 (2)](margin.md#条件核的比较)。因而
$$
       \boxed{\quad \theta_R(z')-\theta_R(z)
                        \le\frac1D\max_i (z_i'-z_i)_+ .\quad}         \tag{1}
$$

取任一 $b>0$ 使 $m_*(b)=0$，写 $\lambda=\sqrt b$，其上界 $\lambda<L_*$ 由[格林常数估计](../../../ising-to-o-n/work/phase-diagram/direction.md)及通常的红外界。按平移不变态 $\pi_b$ 抽真实自旋 $(x_i,u_i)$，$u_i$ 为两根垂直轴。取独立于自旋的独立标准二维边高斯 $\xi$，置
$$
        P_i=6u_i+\sum_{j\sim i}u_j,\qquad
           g_i=\sum_{j\sim i}\xi_{ij},\qquad z_i=|\lambda P_i+g_i|.
$$
在此抽样下，对每个 $\epsilon>0$，
$$
 \boxed{\qquad
       \Pr(\theta_R(z)<\lambda-\epsilon)\longrightarrow0,\qquad
       b\in\mathcal D_3\ \Longrightarrow\
                         \theta_R(z)\longrightarrow\lambda
                                     \quad\text{依概率} .
          \qquad}                                                    \tag{2}
$$

甚至可以从原表和噪声消去生成报告时的参数。取任意 $|P_i|\le12$ 和任意 $g$，令 $\Theta_R(P,g)$ 为 $[0,L_*]$ 内下式的解，
$$
                  l=\theta_R\big((|lP_i+g_i|)_i\big).
$$
由 (1)，右边作为 $l$ 的函数是收缩映射，常数至多 $12/D$。故解唯一，且严格为正，因为 $P_R(l,z;h_R)\le l h_R$。将 (1) 用于两解，左侧取较大解减较小解，可以在右侧先提出较小解乘 $\|P-P'\|_\infty$。由此
$$
          |\log\Theta_R(P,g)-\log\Theta_R(P',g)|
                            \le \frac4{15}\|P-P'\|_\infty .          \tag{3}
$$
(2) 对 $\Theta_R(P,g)$ 也成立，直接比较 $\lambda$ 和解处的差即可。特别在无磁化发散点，从已知方向的原表、另加噪声后，可用同一函数一致地定义读数；每个这样的温度下它依概率收敛。在其它无磁化温度上目前只取单侧。

## 冻结温度的两侧

固定 $0<l\le L_*$ 且 $l\ne\lambda$。在连接 $\lambda$ 与 $l$ 的一段上，取充分小 $c'\in(0,1/500]$ 使
$$
      w(v)=v^2(l/v)^{2c'}\ge0.99v^2,\qquad
                         H_i(v)=v z_i
$$
沿段成立。由[单点斜率 (1)](margin.md#条件核的比较)，增压沿 $v$ 不减。因此只需看 $v=\lambda$ 的核，即保持**真实的** $H_i=\lambda z_i$ 和其抽样律，仅将活动尺度平方由 $b$ 改为 $w_0=b(l/\lambda)^{2c'}$。

若 $l<\lambda$，有 $w_0<b$。由[弱侧比较](detector.md#中间核与原记录)及[符号弱侧衰减](decay.md#结论)，此核自由零场二点的每行和在记录平均后有一致上界。这里保持 $H$ 固定，因而只需该处直接的条件振幅比较，无须标记大记录。再由[条件标量的 GHS](../disorder/tangle.md#模型与结论)，
$$
                 \mathbb E P_R(l,z;h)\le C_l h^2 .
$$
取 $h=h_R$，用 Markov 即得 (2) 的第一部分。

若 $l>\lambda,\ b\in\mathcal D_3$，有 $w_0>b$。在 $w_0$ 上取正外边界，外活动尺度可取 $\sqrt b$。同一[强侧比较](detector.md#中间核与原记录)和[真实符号的强侧磁化](order.md#结论)给出全格正极限的单点均值 $m_i^+(z)$ 满足 $\mathbb E m_0^+(z)>0$。为使用标准正极限，也可把外活动尺度再增至 $\sqrt{w_0}$。此时有限盒正边界支配正极限。用 Jensen 和两次断边，
$$
             P_R(l,z;h)\ge hV^{-1}\sum_{i\in Q_R}m_i^+(z)-C_l/R .
$$
报告律遍历，见[固定报告的端点](detector.md#中间核与原记录)。故取 $h=h_R$ 后，右侧几乎处处最终大于 $h_R^{3/2}$。这证明 (2) 的另一部分。两边的 $c'$ 还可减小，保证所有严格强弱比较都只使用充分小的温差。

## 固定两温时的体积代价

取 $b\in\mathcal D_3,\ m_*(b)=m_*(b')=0,\ b<b'$。写 $\lambda=\sqrt b,\ \lambda'=\sqrt{b'}$。对相应两张真实含噪表的任意耦合，以及两张原表的任意耦合，分别有
$$
 \boxed{\begin{aligned}
     \Pr\!\left(\sum_{Q_R}
           (z_i'-z_i-D(\lambda'-\lambda))_+\le c V\right)
                                  &\le C e^{-cV},\\
     \Pr\!\left(\sum_{Q_R}
           (|\lambda'P_i'-\lambda P_i|-D(\lambda'-\lambda))_+\le cV\right)
                                  &\le C e^{-cV}.
 \end{aligned}}                                                      \tag{4}
$$
常数允许依赖两温。没有要求 $b'$ 也发散。与[共同噪声下的分离](smear.md)相比，允许的差距是显式的，且两温无须接近。

事实上仍用 $w(v)$ 的比较，这次在两端固定 $v=\lambda,\lambda'$，分别取
$$
        w=b(\lambda'/\lambda)^{c'},\qquad
        w'=b'(\lambda/\lambda')^{c'} .
$$
$w'=w(b'/b)^{1-c'}$，$c'>0$ 足够小。若 $z_i'\le z_i+D(\lambda'-\lambda)$，新核增压支配旧核。一般先将 $z_i'$ 降到与该上界的较小者，增压误差至多
$2\lambda' V^{-1}\sum(z_i'-z_i-D(\lambda'-\lambda))_+$。取固定充分小的 $h>0$，前节给旧核增压均值至少 $c_0h-C/R$，新核至多 $C_0h^2$。两边依[固定正误差的体积集中](smear.md#体积集中与小损失)，即得第一行。用两端完全相同的额外噪声得第二行。

## 温度区间上的代价

假设某个开区间 $I$ 的每个 $\lambda$ 都满足 $\lambda^2\in\mathcal D_3,\ m_*(\lambda^2)=0$。在有限偶周期 $L$ 上以 $\lambda^2$ 抽真实自旋，记 $E_L=\sum_{ij}s_i\cdot s_j$，全边求和。读 $Q_R$ 中 $f_{\lambda,R}(s,\xi)=\theta_R((|\lambda P_i+g_i|)_i)$，令周期足够大。对任意非负光滑紧支测试 $\varphi$ 支于 $I$，有
$$
 \boxed{\quad
   \liminf_{R\to\infty}\liminf_{L\to\infty}
      \int_I 2\lambda\varphi(\lambda)
                \operatorname{Cov}_{\lambda^2,L}(f_{\lambda,R},E_L)\,d\lambda
                      \ \ge\ \frac5{21}\int_I\varphi(\lambda)\,d\lambda .
     \quad}                                                         \tag{5}
$$
确实在给定自旋和噪声时，(1) 使 $f_{\lambda,R}$ 关于 $\lambda$ 的 Lipschitz 常数至多 $12/D=16/21$。把有限周期平均的总导数拆成固定样本导数及协方差，前一项只用这一绝对值上界。总导数对 $\varphi$ 分部，先送周期趋于无穷取局部极限，再用 (2) 和有界收敛，总量趋于 $\int_I\varphi$。这就得 (5)。

因此若存在这样的温带，则真实抽样律的改变在这组局部读数上必须承担固定比例。该项尚无足以排除此情形的上界。
