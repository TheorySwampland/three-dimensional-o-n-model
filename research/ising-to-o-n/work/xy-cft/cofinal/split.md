# 规范分裂向量与两场在同一批局部因子上的距离

**研究推导，待复核。** 取[跨磁聚点的物理空间](family.md)及共同等距 $J$。本页比较一份纯态上的所有分槽。各槽取自[有界区域与完整外部的互信息](arc.md)，内外有正间隙。先把规范分裂的酉也放入同一极限，再逐个分出有限多只小方片。

## 一只小窗的规范酉

取 $U\Subset V$ 为有界开方片，令
$$
          M=\mathcal R_P(U),\qquad N=\mathcal R_P(\overline V^{\,c}).
$$
更一般可取[精确对偶](exact.md#所有边界位置的对偶)及[因子性](conditional.md#平面曲线的拼合)适用的两份有界区域，$U$、$V$ 间有非空开盒。由[两道边界的分裂](../pulserow/annular.md#两个严格分开的边界)，乘法
$\pi:M\bar\otimes N\to M\vee N$ 是正规同构。两端及其并均有真空循环分离。令
$$
         f=\omega\circ\pi,\qquad g=\omega|_M\otimes\omega|_N,\qquad
                               e=\Omega\otimes\Omega .
$$
在 $\mathcal K_P\otimes\mathcal K_P$ 上，$e$ 是 $g$ 的标准向量，$\eta$ 是同一自然正锥中 $f$ 的单位向量。两态忠实。定义
$$
                W_P\pi(Z)\Omega=Z\eta\qquad(Z\in M\bar\otimes N).
$$
两边的内积一致，且循环性给出满酉。它交织 $M,N$ 与分别在第一、第二槽的原表示。由精确对偶，
$$
              M\subset W_P^*(\mathcal B(\mathcal K_P)\otimes1)W_P
                                           \subset\mathcal R_P(V).   \tag{1}
$$

令 $P_i\to P$，在任一外层超滤上取[共同嵌入 (1)](family.md#一个共同的嵌入)。记 $J^{(k)}$ 是将 $k$ 份张量向量送到逐项张量后超积的等距。则
$$
                  \boxed{\qquad [W_{P_i}]J=J^{(2)}W_P .\qquad}      \tag{2}
$$
同样对 $J^{(2)}$ 像上的伴随成立。这里 $J^{(k)}$ 只作用于有限个张量槽的 Hilbert 空间，并非把整个超积同张量积交换。

## 从独立真空的一侧逼近自然向量

由[完整外部的物理极限 (1)](arc.md#结论)，$D(f_i\Vert g_i)\to D(f\Vert g)<\infty$。这里也可用紧内外部的穷竭及正规态有限逼近。两端都有[有限表强星实现](family.md#内支撑的强实现和外支撑的弱上界)，故每个 $u>0$ 的[相对熵二次式 (2)](transfer.md#大参数的一阶变分)取等传递。

在两份独立空间上取相对模算子 $A=\Delta_{f,g}$。按标准形式的相对 Tomita 图，$Ze\mapsto Z^*\eta$ 给 $A^{1/2}$ 的范数图核心，且 $A^{1/2}e=\eta$。因此
$$
 \begin{aligned}
     q_u(Z)&=2\operatorname{Re}f(Z)-f(ZZ^*)-u g(Z^*Z)\\
           &=1-\|A^{1/2}(Ze-e)\|^2-u\|Ze\|^2,\\
     Q_u-q_u(Z)&=\|(A+u)^{1/2}
                       (Ze-A(A+u)^{-1}e)\|^2 .
 \end{aligned}                                                       \tag{3}
$$
第二行用正锥向量固定于模共轭，末行由谱演算配方及核心稠密性。这里比较的是 $Ze$，与[在物理侧读出 $Z^*\Omega$](score.md#同一份预解读数)互补。

取有限张量和 $Z$ 距上确界误差至多 $\epsilon^2$，其因子选自紧内生成元的星代数。由有界强星稠密性可如此取。对该有限表作强星实现 $Z_i$。则 $[Z_i e_i]=J^{(2)}Ze$，同时 $q_{u,i}(Z_i)\to q_u(Z)$。第二项中的 $f_i$ 用物理乘积 $\pi_i(Z_i)$ 及其伴随在 $\Omega_i$ 上读取，故同样成立。由 (3) 及上确界收敛，两端预解向量之差至多 $2\epsilon/\sqrt u$，即
$$
              [A_i(A_i+u)^{-1}e_i]
                           =J^{(2)}A(A+u)^{-1}e .
$$
线性组合、预解恒等式及一致逼近，给 $[0,\infty]$ 上一切连续函数的向量式。为取平方根，先截在 $\sqrt L$。高端在第 $i$ 份的范数平方误差至多
$$
             1-\langle e_i,(A_i\wedge L)e_i\rangle ,
$$
因为 $\|A_i^{1/2}e_i\|^2=1$。固定 $L$ 后右边趋于无下标版本，随后令 $L\to\infty$ 得零。故 $[\eta_i]=J^{(2)}\eta$。再用紧内有限张量和的强星实现，$[Z_i\eta_i]=J^{(2)}Z\eta$，由 $\pi(Z)\Omega$ 的稠密性证得 (2)。

## 一份有限分槽

给 $k$ 只开方片 $U_a\Subset V_a$，$\overline V_a$ 两两正离。按上述构造分别取 $W_{P,a}$，固定一份顺序。依次在上一步留下的**末槽**作下一份 $W_{P,a}$，得到
$$
       \mathcal W_P:\mathcal K_P\to\mathcal K_P^{\otimes(k+1)},
              \qquad \Psi_P=\mathcal W_P\Omega_P .
$$
令 $F_{P,a}$ 为第 $a$ 槽的全矩阵代数拉回后的 I 型因子。则
$$
   \mathcal R_P(U_a)\subset F_{P,a}\subset\mathcal R_P(V_a),\qquad
              [\mathcal W_{P_i}]J=J^{(k+1)}\mathcal W_P.             \tag{4}
$$
确实在处理第 $a$ 槽以前，$\mathcal R_P(V_a)$ 属于每份已处理窗口的整外部，因而仍原样作用在末槽。处理后它里面由 (1) 选出的因子就是新的第一槽，后续一直不动。交织由 (2) 在每一步的有限张量上给出，再按稠密性完成。保留末槽作为共同辅助，这里并不把末槽当作某处局部代数。

对这份分槽 $\mathcal T$ 定义
$$
       d_{\mathcal T}(P,Q)
         =\inf_{\{L_a\}}
                \left\|\left(\bigotimes_{a=1}^{k+1} L_a\right)
                                         \Psi_Q-\Psi_P\right\| ,
                                                                    \tag{5}
$$
其中 $L_a$ 为任一从 $\mathcal K_Q$ 到 $\mathcal K_P$ 的酉，各槽独立，包括末槽。这是**连续伪距离**。三角不等式与对称性直接由酉给出。说明趋于零一项。给 $P_i\to P$，在任一超滤上用 (4)。在 $\Psi_P$ 的一份有限张量近似中取每槽所涉向量的有限正交基。这些向量在相应 $J$ 像中的代表的 Gram 矩阵在超滤下趋于恒等，可逐份略调至精确正交，再用酉送回所选基。补空间均为可分无穷维，故可以延为满酉。有限近似误差可任意小，得 $d_{\mathcal T}(P_i,P)\to0$。由于超滤任意，得到普通连续性。若用同一 $\mathcal T$ 对应的两场的不同格距实现，[内在酉](intrinsic.md#结论)交织式 (3) 的两份图，故定义与实现无关。

式 (5) 在**整个纯化**上比较，因而可同时控制一份有正号又有负号的读数表。固定有限分槽时自动有小距离。这里没有给出窗口数增长、余量趋零或框域扩张时的统一模量。
