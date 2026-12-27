# 分离双盘的真空差在乘积态上的首项

**研究推导，待复核。** 取[两盘分离极限](separate.md)的三维临界自由 XY、共形不动磁聚点及物理实现。使用[原格两量子片的迹范数展开](../twoleg/matrix.md#结论)及[完整物理空间的首层 (1) 和四分之一模幂 (2)](../screening/low.md#结论)。不假设全格距收敛 W。以下先得一项与第一色子网无关的全物理读数，再给排除该子网投影取零的一项条件。

令 $D$ 是时间零单位开盘，$M=\mathcal R(D)$，$\mathcal B=M\bar\otimes M$，$o=\Omega\otimes\Omega$，$e$ 为第一空间坐标单位向量。$\alpha_R$ 表沿 $Re$ 的平移。$R$ 只取充分大的正整数，足以用于[远移投影 (4)](separate.md#能量紧性及极限投影)。记
$$
     \pi_R(A\otimes B)=A\alpha_R(B),\qquad
     \omega_R=\omega\circ\pi_R,\qquad
     \ell_R=R^{2h}(\omega_R-\omega_\otimes),\qquad h=\Delta ,
$$
其中 $\omega$ 为真空，$\omega_\otimes$ 为乘积真空。$\pi_R$ 是[分裂给出的正规同构](../pulserow/annular.md#两个严格分开的边界)。

## 结论

有正规泛函 $\ell\in\mathcal B_*$，对[原格展开](../twoleg/matrix.md#结论)的某个统一余幂 $\eta>0$ 满足
$$
    \boxed{\quad
         \|\ell_R-\ell\|_{\mathcal B_*}\le C R^{-\eta},
        \qquad
           |\ell(Z)|\le C\|Zo\|^{1/2}\|Z^*o\|^{1/2}
                                      \quad(Z\in\mathcal B).
             \quad}                                                 \tag{1}
$$
后者对自伴 $Z$ 只用 $\|Zo\|$。取任意实 Gevrey 横色窗 $Y(f)$，支在 $\operatorname{dev}D$，$\int f=1$，阶数在 $(1,1/h)$。以 $A_M$ 暂记其在 $[-M,M]$ 的奇截断的局部物理提升。记号中的下标 $M$ 此处为实截断高度。则
$$
             \boxed{\qquad
                     \ell(A_M\otimes A_M)\longrightarrow1 .
                    \qquad}                                        \tag{2}
$$
这里使用单实色二点系数为一。若单位改变，右侧为对应的正系数。

## 有限张量和先作同一次裁剪

取 $\mathcal B$ 中任意算子范数至多一的有限张量和 $Z=\sum_j A_j\otimes B_j$。每物理单位的格数记 $n$，可用其整数部分。取以零为心半宽 $2n$ 的时间零原格方片。对各因子在此片上取一致有界的强星实现，见[真实平面区域的实现](../cofinal/exact.md#所有边界位置的对偶)。这里可在整个物理可分空间同时强星实现，逐个有限表作超滤对角化即可。真平移 $Rn e$ 在物理空间实现 $\alpha_R$。各输入的范数界可先依赖这份有限和。

在两只未平移的方片的空间张量上写 $Z_n=\sum_j A_{j,n}\otimes B_{j,n}$。不要求 $\|Z_n\|\le1$。作
$$
                       W_n=Z_n\,\min(1,|Z_n|^{-1})
$$
在零处将第二因子取一。$W_n$ 是收缩。**这一步在每个 $R$ 前共用。** 给定任意固定 $R$，把第二槽放到 $Rn e$，得到的真空期望沿实现超滤趋于 $\omega_R(Z)$。不平移而放在两个独立真空上，则趋于 $\omega_\otimes(Z)$。事实上在这两种表示中各因子的有限积在相应物理向量上强收敛，伴随也有此性质。裁剪的第二因子可在本表一致的谱段上用 $Z_n^* Z_n$ 的多项式逼近。极限算子在两种表示都已为收缩，故裁剪后不改。对于任意输入收缩，不能在这一步把最后的迹范数余项改成逐项误差求和。

以 $M_n^\gamma$ 记[一荷项 (1)](../twoleg/matrix.md#结论)中该方片的两枚迹类算子。对两片真实约化的真空差，在 $W_n$ 上读数，主项为
$$
              2g_{Rn}\sum_{\gamma=1}^2
                        \operatorname{Tr}\big((M_n^\gamma\otimes
                                           M_n^\gamma)W_n\big).
$$
可使用两份相同的 $M_n^\gamma$，因为公式由本片和全格平移不变的壁预测取得，与另一片的位置无关。除去 $g_{Rn}/g_n$ 后上式有与 $Z,R$ 无关的共同上界。由[原格轴值比](../surplus/coefficient.md#正时间的同一标记)，对每一固定正整数 $R$ 有 $g_{Rn}/g_n\to R^{-2h}$。乘 $R^{2h}$ 再取极限，主项是同一份与 $R$ 无关的数，误差至多 $C R^{-\eta}$，这是直接在收缩 $W_n$ 上用[迹范数余项 (2)](../twoleg/matrix.md#结论)。故
$$
       |\ell_{R_1}(Z)-\ell_{R_2}(Z)|
                         \le C(R_1^{-\eta}+R_2^{-\eta}) .
$$
有限张量和的单位球强星稠密于完整单位球，先在最小张量积用 Kaplansky 再作范数逼近即可。两个固定半径的泛函正规，故得范数 Cauchy 和 (1) 首式。

## 收缩到圆盘内外并保留首层

由[完整平面反演](../fixed/inversion.md#结论)、平移及伸缩，同时搬动两盘，使用
$$
                       g_R(y)=e+\frac{y/R-e}{|y/R-e|^2}.
$$
第一盘到半径 $s=3/R$ 盘内，第二盘到半径 $1/s$ 盘外。实际上第一盘内 $|g_R(y)|=|y|/|y-Re|$，第二盘内 $|g_R(y)-e|=R/|y-Re|$。极点由所引文的开区反演公式处理。记实现酉为 $U_R$，$J$ 是 $M$ 的模共轭，$L_r$ 为长度放大 $r$ 倍的物理酉，$\mathcal J=\Delta_D^{1/4}$。令
$$
 \begin{aligned}
      A'&=L_{1/s} U_R A U_R^* L_{1/s}^*,\\
      B'&=L_{1/s} J U_R\alpha_R(B) U_R^* J L_{1/s}^* .
 \end{aligned}
$$
二者都在 $M$，因为 $J$ 按圆反演搬动水平支撑。第二式对 $B$ 共轭线性。由[物理模幂配对 (4)](../screening/low.md#将两份模内积搬到同面小盘)，
$$
             \omega_R(A\otimes B)
               =\left\langle\mathcal J B'\Omega,\,
                              s^{2D_{\rm p}}\mathcal J A'\Omega\right\rangle ,
                                                                    \tag{3}
$$
采用内积第二槽线性。真空项恰为 $\omega_\otimes(A\otimes B)$。下一个能量 $h$ 只有两枚单位向量 $m_X,m_Y$，与余谱有正隙，见[物理首层](../screening/low.md#结论)。因此对每份**固定**有限和 $Z$，
$$
  \ell_R(Z)=3^{2h}
       \left\langle \sum_{\gamma=X,Y}m_\gamma\otimes\overline{m_\gamma},
           (\mathcal J\otimes\overline{\mathcal J}) Z'_R
                  (\Omega\otimes\overline\Omega)\right\rangle +o_Z(1),
             \qquad Z'_R=\sum_j A'_j\otimes\overline{B'_j}.          \tag{4}
$$
这里第二槽改用共轭 Hilbert 空间。对 $o_Z(1)$ 可直接逐项使用 (3)，因为此时先固定 $Z$，不要求对变动的有限和一致。正是上一节的范数收敛允许这样做。

$Z\mapsto Z'_R$ 由一个把 $o$ 送到 $\Omega\otimes\bar\Omega$ 的酉实现。乘积模算子的四分之一次幂就是括号内的 $\mathcal J\otimes\overline{\mathcal J}$，故作用后的范数至多 $\|Zo\|^{1/2}\|Z^*o\|^{1/2}$，由 Tomita 关系和谱 Cauchy 即得。送 $R\to\infty$ 后得到 (1) 的第二式，再由强星逼近放到任意 $Z$。这一步避免了推断整个物理径向热核迹有限。

## 一对有界的横色读数

令 $A=Y(f)$ 表[强局域实磁场](../modular/local.md#联合整向量)的自伴闭包。其真空有全部固定阶矩，中心化由横色反号。$A_M$ 是 $\max(-M,\min(A,M))$ 的物理提升。给定任何 $p>0$，
$$
                         \|(A-A_M)\Omega\|\le C_p M^{-p}
$$
在磁空间读右侧的截断。$\omega_R(A_M\otimes A_M)$ 是原磁空间中两份有界读数的矩，故将它们都换回未截断的 $A$ 后误差至多 $C_p' M^{-p}$，与 $R$ 无关。分量二点在类空区为 $(|x|^2-t^2)^{-h}$，因此
$$
             R^{2h}\langle A\Omega,\alpha_R(A)\Omega\rangle
                                                      \longrightarrow1.
$$
取 $M=R^{\eta/4}$，(1) 首式对 $A_M\otimes A_M$ 的代价至多 $C R^{-\eta/2}$，取 $p$ 足够大得到 (2) 沿该列成立。(1) 第二式用于两份自伴截断的张量差，因各自在真空上收敛给出全极限。

## 一个排除零投影的条件

在[两盘期望 (2) 至 (4)](separate.md#两盘的补集)中记 $T_R=\pi_R^{-1} E\pi_R$。假设对于每对局域的**磁**有界算子 $A,B$，都有
$$
                   \omega_\otimes(T_R(A\otimes B))
                           \quad\text{在充分大的整数 }R\text{ 上恒定}.
                                                                    \tag{5}
$$
只须对 (2) 的每个固定 $A_M$ 与它本身使用。这里要求的恒定性是各自真空相乘后的值，不要求局部平移作用在隐藏荷上完全确定。若 $T_R$ 按两槽各自的紧群 $G$ 独立平均后与 $R$ 无关，则 (5) 成立，因为两份真空都由 $G$ 保持。

取 $Z=A_M\otimes A_M$。由 (1) 首式及 $\omega_R T_R=\omega_R$，(5) 中的常数必为 $\omega_\otimes(Z)$。因此 $\ell_R(Z)=\ell_R(T_R Z)$ 对充分大的 $R$ 成立。对每个固定 $M$，$\|T_R Z\|\le\|Z\|$。由 (1) 两式及[乘积强极限 (4)](separate.md#能量紧性及极限投影)，
$$
              |\ell(Z)|\le C\|P_\infty Zo\| .
$$
令 $M\to\infty$，由 (2) 得 $P_\infty(A\Omega\otimes A\Omega)\ne0$。故[两种可能 (6)](separate.md#最低层上的两种可能)必取一，即
$$
                \boxed{\quad P_\infty=1
                     \quad\text{在 }\mathcal Y\otimes\mathcal Y
                                      \text{ 上}.\quad}              \tag{6}
$$
$\mathcal Y$ 为横色单磁场空间。这里 $\mathcal K$ 中的 $h$ 层假定已由[物理首层 (1)](../screening/low.md#结论)满足。关于 (5) 的真磁实现，见[局部平移](../pairsector/translate.md)。
