# 全表弱高斯报告的相对熵，可按已给记录自选线性组合

**研究推导，待复核。** 直接用[支集的行估计](orderedrow.md)、[高于一次的支集总量](axispressure.md#两个阶数范围)和[分批相对熵](fractional.md#结论)。本页不使用场后验的比较，允许非线性的单点信号。

## 结论

三维最近邻，$m_*(\beta)=0$，$N\ge2$，$\mu$ 是原平移不变态。取 $n$ 个位置 $S$，给每点一个有界实向量函数 $h_i(s_i)$，要求模至多一，可有任意有限维数。用独立标准高斯作全表报告
$$
                    Y_i=\sqrt t\,h_i(s_i)+\xi_i,\qquad i\in S .
$$
则任意输入改权 $\nu$ 都满足
$$
 \boxed{\quad
          D(\nu_Y\Vert\mu_Y)
                    \le C_\gamma t n^{1-\gamma}D(\nu\Vert\mu).
        \quad}                                                      \tag{1}
$$
对任意单点函数取 $\gamma=1/3$。若全部分量都与一次球谐正交，则 $N\ge3$ 可取任意 $\gamma<97/277$，XY 可取任意 $\gamma<131/375$。包括测平面长度和二次型。也控制互信息及最大相关的平方，充分大的偶周期同样成立。

例如对 $N\ge3$，在每个位置读独立的平面长度加噪声，精度 $t\le n^{-13/20-\epsilon}$ 时有幂收缩，常数不依赖被检测事件的质量。若改读完整自旋，则在 $t\le n^{-2/3-\epsilon}$ 仍有幂收缩。这给[弱报告可恢复隔离信号](readout.md#隔离信号的必要条件)的反向限制，两个精度范围尚未接上。

## 每个支集只算一次

记 $H_E^{(d)}$ 为 $E$ 上的自旋密度逐点投影到次数至少 $d$ 的球谐后的二阶范数，取 $d=1,2$。有
$$
           \sum_{E\subset S,\ |E|=m}(H_E^{(d)})^2
                             \le (C_\gamma n^{1-\gamma})^m,\quad m\ge1 .
                                                                    \tag{2}
$$
$d=2$ 是[支集总量 (3)](axispressure.md#两个阶数范围)。$d=1$ 时[整行估计 (1)](orderedrow.md#一个支集的截断)的证明中改为从一次谐波开始相加，即得
$$
     (H_E^{(1)})^2\le C^{|E|}\prod_{i\in E} b_i(E),\qquad
                   b_i(E)=\sum_{j\in E,\ j\ne i}G_{ij}.
$$
还可以保留每行与一取小。这里直接随机排序 $E$，以 $X_i$ 表排在 $i$ 之前的各点对该行的贡献。若 $b_i(E)>0$，由反转次序，至少一半概率有 $X_i\ge b_i(E)/2$。取 $b=m n^{-1/3}$，同一对数 Jensen 给
$$
           \prod_{i\in E} b_i(E)/b
               \le E_{\rm 排序}\prod_{i\in E}(1+4 X_i^2/b^2).
$$
从任一固定前缀出发，对下一点求和有 $\sum_i X_i^2\le C m^2 n^{1/3}$，由三维点值二点每列平方和至多 $C n^{1/3}$。故每个因子的和至多 $Cn$。依次求和再除以 $m!$ 即得 (2)。

平移报告并把 $t$ 增大至四倍后可设 $h_i$ 单点球面均值为零，仍有模至多一。令 $\Gamma$ 是独立标准高斯的乘积，$f_t=d\mu_Y/d\Gamma$。对小的 $t n^{1-\gamma}$ 有
$$
                         \int f_t^2 d\Gamma\le e^{C t n^{1-\gamma}}. \tag{3}
$$
为见此，用独立副本 $s'$，
$$
 \begin{aligned}
 \int f_t^2 d\Gamma
   &=E\exp\left(t\sum_{i\in S}h_i(s_i)\cdot h_i(s_i')\right)\\
   &\le e^{C n t^2}
       \sum_{E\subset S} t^{|E|}
                   \left\|\mu\bigotimes_{i\in E}h_i(s_i)\right\|^2 .
 \end{aligned}
$$
逐点用 $e^{t x}\le(1+t x)e^{C t^2}$ 于 $|x|\le1$、$t\le1/2$，右边乘积各因子非负。每个非空项的张量平方至多 $(H_E^{(d)})^2$。确实 $h_i$ 的分量都在相应投影内，对任一输入用 $h_i$ 积分的算子范数至多一，因为 $\sigma |h_i|^2\le1$。代 (2) 后求几何级数，$n t^2\le C t n^{1-\gamma}$，即得 (3)。

## 密度负矩和独立副本

当 $4t n^{1-\gamma}$ 足够小时，
$$
                       \int f_t^{-3/5}d\Gamma\le e^{C t n^{1-\gamma}}. \tag{4}
$$
确实令 $P_v$ 是标准高斯的 Ornstein–Uhlenbeck 半群，相关系数 $e^{-v}$，则 $f_t=P_{\log2}f_{4t}$。取 $q(v)=1-(2/5)e^{2v}$，$u=P_v g$。对正光滑函数，求导得
$$
       \frac{d}{dv}\log\|u\|_{q(v)}
         =\frac{q'}{q^2}\frac{\operatorname{Ent}_\Gamma(u^q)}{\Gamma u^q}
                        +(1-q)\frac{\Gamma[u^{q-2}|\nabla u|^2]}{\Gamma u^q}
            \ge0 .
$$
此处 $\|u\|_q=(\Gamma u^q)^{1/q}$，在零点用几何平均。最后用高斯对数 Sobolev
$\operatorname{Ent}_\Gamma w\le\tfrac12\Gamma(|\nabla w|^2/w)$ 于 $w=u^q$，以及 $q'=2(q-1)$。该不等式直接沿 $P_v w$ 的熵求导积分，负导数为 $\Gamma(|\nabla P_v w|^2/P_v w)$，用 $\nabla P_v=e^{-v}P_v\nabla$ 和 Cauchy 即得。这里只用于有界平移的高斯混合密度，函数及倒数都至多指数线性增长，所需分部和连续性成立。于是
$$
       \Gamma f_t^{-3/5}\le1/(\Gamma f_{4t}^{3/5})
                                 \le(\Gamma f_{4t}^2)^{2/5},
$$
后式用 Hölder 和密度一次矩为一，得 (4)。

在同一份输入上独立读 $L$ 份这样的报告，令 $P$ 为其联合律，$Q$ 为各自真实边缘的乘积。相对 $\Gamma^{\otimes L}$，联合密度只读归一和，等于该处的 $f_{Lt}$，由正交变换观测噪声可见。取 $L=\lfloor c/(t n^{1-\gamma})\rfloor$，只须 $t n^{1-\gamma}>0$ 充分小时使用。取 $\epsilon=3/13$，则 $2\epsilon/(1-\epsilon)=3/5$。由 (3)、(4)，
$$
    \int (dP/dQ)^{1+\epsilon}dQ
       \le(\Gamma f_{Lt}^2)^{(1+\epsilon)/2}
          (\Gamma f_t^{-3/5})^{L(1-\epsilon)/2}
       \le C .
$$
按[分批熵 (1)](fractional.md#结论)和输入数据处理，$L D(\nu_Y\Vert\mu_Y)\le C D(\nu\Vert\mu)$，即得 (1)。

## 按先前记录选择读法

把所有 $h_i$ 拼成 $h$。给出以下一列观测，第 $j$ 个矩阵只读先前记录和独立辅助随机性，
$$
               U_j=A_j h+\zeta_j,\qquad
               \sum_j A_j^{\mathsf T}A_j\preceq t I .
$$
噪声各自为新标准高斯，约束对每条实际历史成立。矩阵可混合任意位置及其不同分量。则将 (1) 的 $Y$ 换成整份自适应报告仍成立。

说明从原报告的模拟。令 $X=\sqrt t\,h$，$D_j=A_j/\sqrt t$。在每一步前保留一份余量 $Z$，条件于真信号和已给历史，其律为均值 $R X$、协方差 $R$ 的高斯，初始 $Z=Y,R=I$。取 $D=D_j$，
$$
       U_j=D R^\dagger Z+(I-D R^\dagger D^{\mathsf T})^{1/2}\eta_j,
          \qquad Z_{\rm 新}=Z-D^{\mathsf T}U_j,\quad R_{\rm 新}=R-D^{\mathsf T}D .
$$
$\eta_j$ 为额外独立高斯，$R^\dagger$ 为广义逆。由 $D^{\mathsf T}D\preceq R$，根号有意义且 $D R^\dagger R=D$。直接计算 $U_j$ 均值为 $D X$、协方差为单位阵，$Z_{\rm 新}$ 与它条件不相关，因高斯即条件独立，并有下一步所需的均值和协方差。故全流程只是 $Y$ 的后处理。可数多步由有限前缀上相对熵单调收敛。同样适用于一个按时刻分段选择速率的高斯记录，在每段内只需终值，其余轨迹用独立布朗桥补齐。
