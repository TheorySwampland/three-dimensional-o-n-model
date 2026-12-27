# 完整物理空间的首层只有两枚磁态

**研究推导，待复核。** 取三维最近邻零场自由 XY 在 $\beta_\chi$ 的任一[伸缩不动磁聚点](../surplus/rigid.md#结论)，不要求全格距极限 W。取[完整物理共形表示](../fixed/group.md#结论)的空间 $\mathcal K$、真空 $\Omega$ 及径向能量 $D_{\rm p}$。磁空间 $\mathcal H\subset\mathcal K$ 上的两实色记为 $X,Y$，每色二点归一成 $|x|^{-2h}$，$h=\Delta$。在[磁球图](../stress/fusion.md#只假定共形子列时)记 $m_X=[X(0)],m_Y=[Y(0)]$，用[球面换图](../fixed/cayley.md#映射)认回 $\mathcal H$。

## 结论

设 $\eta>0$ 是[同层量子两片 (2)](../twoleg/matrix.md#结论)所用的统一指数，即 $d_R/d_r\lesssim(r/R)^\eta$，$d_r=b_r/a_r^2$ 为真二荷轴值平方根除以普通轴值。则
$$
 \boxed{\begin{aligned}
       \mathbf1_{[0,h+\eta/2)}(D_{\rm p})\mathcal K
          &=\mathbb C\Omega\ \oplus\ \mathbb C m_X\ \oplus\ \mathbb C m_Y,\\
           D_{\rm p}m_X&=h m_X,\qquad D_{\rm p}m_Y=h m_Y.
 \end{aligned}}                                                     \tag{1}
$$
特别地，[两个分离盘的投影 (6)](../hitting/separate.md#最低层上的两种可能)所需的整个物理 $h$ 层重数为二。没有假定 $\mathcal K=\mathcal H$，也未排除更高能量的物理荷。

## 全部荷上的四分之一模幂

写 $D=\{|y|<1\}$，$M=\mathcal R(D)$ 为物理盘代数，模对象记作 $\Delta_D,J_D$。以 $V(u)=e^{iuA}$ 表按长度 $e^u$ 伸缩的物理酉，$B=-(2\pi)^{-1}\log\Delta_D$。置
$$
            \mathcal J=\Delta_D^{1/4},\qquad
            T_s=V(\log s)\,T\,V(-\log s)\qquad(0<s\le1).
$$
则对 $T\in M$ 有
$$
 \boxed{\quad
       \mathcal J T_s\Omega=s^{D_{\rm p}}\mathcal J T\Omega ,
          \qquad \|\mathcal J T\Omega\|^2
                            \le\|T\Omega\|\,\|T^*\Omega\|.
      \quad}                                                        \tag{2}
$$

给出[磁图 (2)](../fixed/cayley.md#映射)在物理表示所需的论证。第二式是 Tomita 关系及谱 Cauchy。先取 $T$ 位于严格内盘，用物理共形群恒等元附近的光滑紧支核平均其共轭轨道，保持在严格内盘。由[局部几何作用](../fixed/group.md#表示与局部几何)，可使所得算子仍在 $M$ 中，而且群轨道在算子范数中光滑，因差商只需作用于平均核。下文先用平均后的 $T$，写 $x=T\Omega$。则 $x,iAx$ 均在 $M\Omega$，沿 $u\le0$ 的伸缩轨道每一点也有同样性质，且算子和伴随同时可微。

对实 $v$，在公共光滑向量上有
$$
      e^{ivB}iA x
       =\big(\cosh v\,iA-i\sinh v\,D_{\rm p}\big)e^{ivB}x .
                                                                    \tag{3}
$$
这是[物理生成元 (1)](../fixed/group.md#全部物理荷上的盘模量)的群伴随作用。具体地令 $H$ 为时间能量，$C$ 为反演后的时间能量，用 $B=(H-C)/2$、$D_{\rm p}=(H+C)/2$。伸缩使 $H,C$ 分别乘 $e^u,e^{-u}$，且 $[iH,iC]=-2iA$，后一式由该文的时间轴三维矩阵直接给出。因此 $\operatorname{ad}(iB)$ 将 $iA$ 送到 $-iD_{\rm p}$，再作用一次回到 $iA$。

把 (3) 同任一公共光滑向量配对，将右侧生成元移到测试侧。因 $x,iAx$ 属于 $\operatorname{Dom}\Delta_D^{1/2}$，两侧标量函数都在 $0<\operatorname{Im}v<\pi$ 全纯并连续到实边。用边值唯一性，取 $v=i\pi/2$ 得
$$
                   \mathcal J iA x=D_{\rm p}\mathcal J x .
$$
这里先得与全部光滑测试的弱等式，光滑向量为 $D_{\rm p}$ 的核心，故 $\mathcal J x$ 在右侧定义域。按 (2) 的范数上界，沿伸缩轨道可在 $\mathcal J$ 后求导。投到 $D_{\rm p}$ 的任意有限谱段，积分关于 $u$ 的有界生成元方程即得 (2) 首式。对任一 $T\in M$，用严格内盘的有界强星逼近，再让群平均核趋于恒等，真空及伴随真空两槽同时收敛。由第二式撤掉逼近。这里严格内盘生成 $M$ 用[物理平面发展](../armmotion/boost.md#水平投影与物理网)。

最后 $\mathcal J M\Omega$ 在 $\mathcal K$ 中稠密。事实上 $M\Omega$ 是 $\Delta_D^{1/2}$ 的图核心，截断 $\Delta_D$ 的大谱后亦为 $\Delta_D^{1/4}$ 的图核心，后者无核。

## 将两份模内积搬到同面小盘

内积在第二槽线性。取任意有限表 $T_1,\dots,T_m\in M$，减去真空均值，令 $x_i=\mathcal J T_i\Omega$。则
$$
 \begin{aligned}
    K_{ij}(s)&=\langle x_i,s^{2D_{\rm p}}x_j\rangle\\
       &=\langle\Delta_D^{1/2}T_{i,s}\Omega,T_{j,s}\Omega\rangle\\
       &=\omega\big((J_D T_{i,s}J_D)T_{j,s}\big).
 \end{aligned}                                                       \tag{4}
$$
这里 $J_D T_{i,s}J_D$ 依 $T_i$ 共轭线性。由[物理圆反演 (1)](../fixed/inversion.md#结论)，$J_D=I_{\rm p}\Theta$，时间反演 $\Theta$ 保留时零盘。故第一槽支在 $|y|>1/s$，第二槽支在 $|y|<s$。再对两槽同时作
$$
                       y\longmapsto \frac{y-e_1}{|y-e_1|^2}.
$$
这是平移后作单位圆反演，保持真空。$s<1/4$ 时第一槽落在以 $0$ 为心半径 $2s$ 的盘中，第二槽落在以 $-e_1$ 为心半径 $2s$ 的盘中。后一距离恰为 $|y|/|y-e_1|$。因此 (4) 成为中心距一的同面两片真空关联。

令 $n$ 为原格每物理单位的格数，先固定 $s$。由[真实因子内的强实现](../cofinal/exact.md#所有边界位置的对偶)，对两槽在各自半径 $r_n=\lceil 3sn\rceil$ 的坐标方片上选真实量子代表，在真空及伴随真空上强实现。对一般收缩以实虚部和酉线性组合做即可，范数只多绝对常数。两方片的中心取 $0,-ne_1$。代表的真空均值趋于零，乘积期望由两枚真空向量的内积给出。对充分小固定 $s$，中心距 $n\ge C_0r_n$ 沿格距趋零成立。

在每个格距对整个表用[联合约化的迹范数展开 (1)–(2)](../twoleg/matrix.md#结论)。去掉边缘平均之积后，主矩阵为两份列向量和行向量的外积之和，秩至多二，各项为 $O_T(a_n^2/a_{r_n}^2)$。每个余项的模至多
$$
                   C_T\frac{a_n^2}{a_{r_n}^2}
                                  \frac{d_n}{d_{r_n}} .
$$
由[原格轴值到物理二点](../surplus/coefficient.md#正时间的同一标记)，$a_n^2/a_{r_n}^2\to(3s)^{2h}$。有限矩阵中秩至多二是闭条件，故先取格距超滤便有
$$
  \boxed{\qquad
     K(s)=K_0(s)+E(s),\qquad
     \operatorname{rank}K_0(s)\le2,\qquad
     \|E(s)\|\le C_{T_1,\dots,T_m}s^{2h+\eta}.
        \qquad}                                                     \tag{5}
$$
不要求主矩阵在不同 $s$ 下由同一组列向量生成。

## 谱投影的秩

对任意 $L<h+\eta/2$，若 $\Omega^\perp$ 中 $D_{\rm p}\le L$ 的空间维数至少三，由 (2) 后的稠密性可取三枚中心化 $T_i$ 使相应 $x_i$ 在该谱带内的投影线性无关。该三元组投影后的 Gram 矩阵下界为某个 $cI$，故
$$
                              K(s)\ \ge\ c s^{2L} I .
$$
在 $K_0(s)$ 的任一单位核向量上，(5) 给出的上界与之矛盾。于是整个半开带内除去真空至多二维。由[磁球图的两枚中心态](../stress/fusion.md#只假定共形子列时)及物理 $D_{\rm p}$ 在磁空间的限制，已有两枚正交的能量 $h$ 的态，得 (1)。这一步没有预先使用完整物理谱的离散性。
