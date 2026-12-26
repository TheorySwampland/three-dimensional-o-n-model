# 从紧支热表到真实整空间升温

**条件推导，待复核。** 取[体形变的输入](volume.md#尺度与输入)。沿原磁列允许任意一致有界的表 $-B\le b_R(e)\le0$，只要求
$$
             R^{-3}\sum_e b_R(e)\delta_{x(e)/R}
                      \rightharpoonup b(q)\,d^3q
$$
对紧支连续测试成立。取 $B_e=\beta_c+\lambda_R R^{-3} b_R(e)$ 的自由态。此处不需在任意外角下证明 Gibbs 态唯一。[Ising 热截断](https://github.com/TheorySwampland/research-atlas-cache/blob/dc8761a63bb01d48126b29ed0339e6cfc98ef2c3/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/hot.md)的正负边界耦合改为控制离开内盒的磁开迹。

## 同一原列的结论

记 $\mathbb P^{b}$ 为改温磁律。取格距趋零后有整份场律及全部 Schwartz 矩收敛，且
$$
                \boxed{\quad
      \mathbb P^{b}=\lim_{M\to\infty}
               \mathbb P^{b\mathbf1_{[-M,M]^3}} .\quad}             \tag{1}
$$
特别，三个方向都用 $b_R(e)=-t/3$ 时，$\beta_R(t)=\beta_c-t\lambda_R/(3R^3)$ 给出平移不变、内部 $O(2)$ 不变、坐标反射正的极限 $\mathbb P^{-t}$，磁单位仍然是临界 $z_R$。对任意 $t_R\to t\ge0$ 同样成立。若 $\Phi$ 和分离热核对欧氏运动协变，极限保留欧氏对称。旋转时可更换外盒的形状。

只用前两项尺度和局部预测，不需 (3) 的分离极限，已有真实格点估计。对全格任意上述表、任意固定 $L<\infty$，
$$
 \boxed{\quad
      G_{B}(x,y)\asymp_{B,L} v_{1\vee|x-y|}^2
                  \quad (|x-y|\le LR).
 \quad}                                                           \tag{2}
$$
均匀最大升温 $b_R(e)=-B$ 的轴向指数衰减率至多 $C_B/R$。此处还没有相反方向的质量下界。所有 (1) 的极限都有非零分离磁协方差。齐次情形使用[单键 Ward](../../../ising-to-o-n/work/ising-iii/current.md)即可在再选列上得到非零的单位电荷单流。紧支温变和整空间单流本身的同列判据另给出。

## 核外改变的开迹代价

先取任意两张 $0\le J_e,J'_e\le\beta_c$ 的自由图，在 $Q_{MR}$ 内部键一致，磁端点均在 $Q_{LR}$，$M\ge4L+4$。$Q_s$ 是最大范数格盒。取 $D=Q_{MR/2}$，$S$ 为其外顶点边界。对任一张图，记 $\mu^J_{xy}$ 为普通单桥，$M_\gamma$ 为访问点集。由[共同观测集的空轴预测 (1)](../../../ising-to-o-n/work/continuity/predict-ward.md#一任意共同的观测集)，
$$
 \begin{aligned}
       \mu^J_{xy}\{M_\gamma\cap S\ne\varnothing\}
          &\le 2\,\mathbb E_J\big[
               \mathbb E_J(s^1_x\mid s_S)\mathbb E_J(s^1_y\mid s_S)\big] \\
          &\le 2 W_{\lfloor MR/5\rfloor}^2
           \lesssim v_{MR}^2\lesssim M^{-1} v_R^2 .                 \tag{3}
 \end{aligned}
$$
第一行的实单色路径换成有向复路径时质量乘二，可直接用[同一条步列的权](../../../ising-to-o-n/work/xy-cft/drift/image.md#不损失的方向)。第二行先用[任意外角上界](../../../ising-to-o-n/work/xy-cft/separated/outer.md#首次到达共同外点)，再把正边界移到以该端点为心的小盒，增内边至临界。后两步可将正边界接共同鬼点，用 Ginibre 增边或给出小盒外角。最后一步是滑动红外。这一步不用上面三项输入中的任何热场条件，磁性输入只需 $W_l\lesssim v_l$。

对带标签的中性磁字 $D_0$，以 $\mathcal M_J$ 记全部开迹的步列测度，真空圈已积掉。把任一张图改为内图 $D$。保留步列的权只增，舍弃步列中至少一条碰 $S$。按[指定一条迹的证明](window.md#多端路径上的删减)及总质量单调，
$$
 \|\mathcal M_J-\mathcal M_{J'}\|_{\rm TV}
  \lesssim \frac{v_R^2}{M}
       \sum_{i\in D_{0,+},\,j\in D_{0,-}}
                          C_c(D_0\setminus\{i,j\}).                 \tag{4}
$$
这里先分别与同一内图比较，适用于两表不可逐项排序的情形。极限只需先取有限自由图，(3) 与 (4) 均可直接使用。步列紧性见[远面费用](window.md#一条迹在远面和内盒的费用)。乘各端 $z_R R^{-3}$ 和有界窗后，由磁 Wick 配对，(4) 的绝对值积分为 $O_{L,k}(M^{-1})$。不用开迹时，也可在同一内图的自由态和全对齐外角间夹住真实余弦矩，用[中性词至少两枚单点](../../../ising-to-o-n/work/xy-cft/separated/outer.md#首次到达共同外点)得同一结论。

把原表只保留起点在 $Q_{MR}$ 的部分。截断表满足[紧支条件](volume.md#体扰动)，因边界 Lebesgue 零测且有一致格胞密度界。由 (4) 截断磁矩误差一致 $O_{L,k}(M^{-1})$。取固定 $M$ 的极限后再送 $M\to\infty$ 得 (1)，允许多个收敛参数同时改变。格点 Wick 和 Ginibre 上盖至临界磁窗，得 Schwartz 尾部、紧性和矩确定性。坐标反射正性沿齐次列传递，反射面可取过格点且只用严格正时间的窗。若输入核对欧氏变换协变，任意一串包住越来越大同心球的旋转盒在 (4) 下给同一极限，于是传递给全空间。

## 小窗定量稳定性

取 $1\le S\le R$。小窗磁单位用 $v_S^{-1}$，各窗支在半径 $L$ 的物理盒中，固定 $k$ 个，取格距 $1/S$，并允许任意格点平移。记乘积为 $F_S$。则有 $\alpha_k>0$ 使
$$
     |\mathbb E_{B}F_S-\mathbb E_c F_S|
                    \le C_{B,k,L}(S/R)^{\alpha_k}.                 \tag{5}
$$
两边所有固定阶均有统一上界。取 $K\ge4L+4$，先只在该窗同心半径 $KS$ 内升温，由 (4) 至多损失 $C/K$。若 $KS\le R$，该紧支表在参考尺度 $KS$ 上的幅度至多
$$
              C B (KS/R)^3\lambda_R/\lambda_{KS}
                    \le C' B (KS/R)^{3-d_0}.
$$
在同一参考尺度上每个磁窗幅度至多增大 $C K^3 v_{KS}/v_S\lesssim K^{5/2}$ 倍。由[体系数 (8)](volume.md#只需处理近邻的一对)的小表界，改动至多 $C K^{5k/2}(KS/R)^{3-d_0}$，只须表幅度小于固定常数。令
$$
    \alpha_k=\frac{3-d_0}{1+5k/2+3-d_0},\qquad
    K\asymp (R/S)^{\alpha_k}
$$
即得。$S/R$ 离零时直接用有界性。全程不用分离极限，取整可由尺度比较吸收。

为证 (2)，由 (1) 的磁尺度条件，即[体形变 (1)](volume.md#尺度与输入)，有 $X_s/X_l\lesssim (s/l)^{3-2\Delta_*}$。因此删去足够小的同心内盒后仍有固定比例的临界磁质量。位置压缩再用轴向对数凸性，得每个固定倍数轴值均与 $v_l^2$ 可比。于是两枚归一非负窗取在相距至少两单位的两个固定小盒内时，临界协方差有正下界。先对 $S\le c_B R$ 用 (5)，得齐次最大升温的同一协方差下界。按[位置压缩](../../../ising-to-o-n/work/infrared/scale.md#自由态与两个方向的反射)，其轴值 $g_{\rm hot}(S)\gtrsim v_S^2$。有界 $S$ 用有限路径下界。取 $S\asymp c_B R$，轴向对数凸性又给
$$
      g_{\rm hot}(l)\gtrsim_B v_R^2 e^{-C_B l/R}\quad(l\ge S).
$$
因为 $g_{\rm hot}(\lfloor S/2\rfloor)/g_{\rm hot}(S)$ 有统一上界。再将任意表夹在齐次最大升温与临界之间即得 (2) 和所述质量上界。

## 怎样确认是真形变

假设对某一对非负同色磁窗及某张非零非负紧支热表，[一阶热响应 (5)](volume.md#体扰动) 严格正。则任意 $t>0$ 的均匀升温使该磁二点严格变小。先在紧支子表上用实解析和严格性，再由 Ginibre 在其余区域减键即可。另一方面，由 (5) 在 $S=\ell R$ 处先取极限再令 $\ell\downarrow0$，小窗方差与临界之比趋一。这里任选一个非零非负连续小窗，临界方差在小窗自身单位有正下界，换回原单位时两边用同一因子。故两场无法只靠改变统一磁单位重合。若有任意小尺度上的分离四阶非高斯见证，且以 $v_S^{-1}$ 定标后亏损一致离开零，则由 (5) 将其送到每个有限 $t$，不需用 Ising 双流切换。全格距非零磁极限时可用[全列四窗结论](../../../ising-to-o-n/work/xy-cft/normalization.md#只需要哪一种唯一性)。

在附加的全格距且 $z_R,\lambda_R$ 分别按 $\Delta,d_{\rm th}$ 正则变化时，还有严格的尺度关系。令 $f_\ell(x)=\ell^{-3}f(x/\ell)$，则
$$
     \Phi_t(f_\ell)\ \overset{\rm law}=\,
             \ell^{-\Delta}\Phi_{t\ell^{3-d_{\rm th}}}(f),
             \qquad \Phi_t\sim\mathbb P^{-t},                        \tag{6}
$$
同一 $\ell$ 对所有窗联合成立。只须将齐次逆温在 $\ell R$ 的热单位中重写，再用 (1) 的移动参数版本。若 $0<t_1<t_2$ 给相同场律，(6) 使任意 $s>0$ 与 $s t_1/t_2$ 都给相同场律，迭代及 $t=0$ 处连续性与前述真形变矛盾。若有一个 $t=1$ 的磁谱下缘 $0<m_1<\infty$，同一关系给 $m_t=t^{1/(3-d_{\rm th})}m_1$。这一步不提供 $m_1>0$，也未把单一临界子列扩充为全部格距。
