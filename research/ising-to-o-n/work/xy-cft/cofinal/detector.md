# 实际磁门梯度的正图阶与无限带初态

**研究推导，待复核。** 在[真磁门的前缀条件](circuit.md#前缀约束)下，所有辅助槽初始为纯态，保留整个辅助输出。各门属于指定片的紧内发展，支撑的余量不要求统一。用 $D=D_{\rm p}$、$\Lambda=1+D$，记总的门费用为 $p$，一份条件信息的实际物理真空梯度为 $G_*$。在本页中为控制指定高阶，按[酉传播 (5)](../comparison/gate.md#沿酉演化传播)适当增加 $p$ 中的最高阶时间窗导数，低于原定义的阶数不减。

## 由全输出的谱矩得到正图阶

取正整数 $j$。对任何上述检测有
$$
        \boxed{\qquad
             \|G_*\|_{j}=\|\Lambda^j G_*\|
                       \le C_j(1+p)^{4j+8/3}.
              \qquad}                                               \tag{1}
$$
所需门传播阶数至多 $\max(2j,2)$。与门数和矩阵阶数无关。

每项边缘 $S$ 都是若干片的完整前缀，那个边缘可只运行这些门。记其全部酉积为 $U$，$\xi=U(e\otimes\Omega)$，$e$ 为初始辅助单位向量。令 $B=-\log\rho_S$ 在正交补取零。该边缘的一次式对应物理向量是 $U^*(B\otimes1)\xi$ 压到 $e$ 的分量，最后去掉真空。因为 $B$ 和 $\Lambda$ 作用在不同因子上，按联合谱 Cauchy，
$$
      \|\Lambda^j B\xi\|^2
        \le \|\Lambda^{2j}\xi\|\|B^2\xi\|
        \le C_j(1+p)^{8j+16/3}.
$$
末步用[全输出的六次谱矩 (1)](circuit.md#全输出的谱矩)，它同时给 $\|B\xi\|\le C(1+p)^{8/3}$。按逆酉的齐次传播，
$$
       \|\Lambda^j U^*z\|
                     \le C_j[\|\Lambda^j z\|+p^{4j}\|z\|].
$$
故每一项都满足 (1)。特别这不是对矩阵边缘的最小非零本征值作估计。

## 只把实际梯度的高能截去

用[边界处收窄的时间核 (1)](../membrane/switch.md#片和目标)的向量 $v_\Gamma$，或[固定公共核的球面谱 (1)](../secant/cylinderpulse.md#圆柱频率)在 $\widehat\chi\equiv1$ 的未平滑向量 $v_0=D^{-1}V\Omega$。分别记 $\alpha=1/2,1$。任一者都满足
$$
         \|\mathbf1_{D\le L}v\|\le C L^\alpha
                                  \qquad(L\ge1).                    \tag{2}
$$
对 $v_0$ 在所引级数中直接求和即可。对 $v_\Gamma$，取 $a_k\asymp1/L$，先由 $\|v_k\|\le C a_k^{-1/2}$，再用该文尾项在 $D\le L$ 的估计。具体地由其 (8)，任取 $0<\beta<1$，
$\|v_\Gamma-v_k\|_{-1/2-\beta}\le C a_k^\beta$，乘 $(1+L)^{1/2+\beta}$ 仍为 $O(L^{1/2})$。

再令 $G$ 为真实梯度，要求[检测的激发态单侧精度 (1)](precision.md#一次幂的精度模量)。取 $T_L=\psi(D/L)$，其中 $\psi$ 有界、支在 $[0,2]$ 且在 $[0,1]$ 为一。$j>\alpha$ 时，
$$
 \boxed{\begin{aligned}
    |\langle G_*,v\rangle-\langle G,T_Lv\rangle|
       \le C_{j,\psi}\big[
        &\sqrt\epsilon L^\alpha
                   (L^{3/2}+\sqrt{\ell+\log(1/\epsilon)})\\
        &+(1+p)^{4j+8/3}L^{\alpha-j}\big].
 \end{aligned}}                                                       \tag{3}
$$
首项在 $T_Lv$ 上用该文 (2) 的有限带版本，第二项按 (1)、(2) 在剩余二进带上求和。两端为普通正距信息时，允许一侧为整外部，也可用[一次读数的梯度误差 (1)](score.md#同一线性读数)，将第一项换成
$C L^\alpha\sqrt{\epsilon[1+\log K+\log(1/\epsilon)]}$，其中 $K$ 是产品上盖常数。该情形只须近最优精度，无需 (1) 的额外输入。

## 一列低费用读数本身能给出截断和的极限

取固定几何，$\epsilon_n=2^{-n}$，设可取上述全前缀仪器使
$$
          p_n\le C\epsilon_n^{-\nu},\qquad
             4\nu<\frac1{2\alpha+3}.
$$
窗需控制下文所用固定阶 $2j$ 的费用。则 $\langle G,T_Lv\rangle$ 对 $L\to\infty$ 有极限，且 $\langle G_{*,n},v\rangle$ 收敛到同一个值。这次对真梯度的读数是从仪器逼近得到的，不预设两个负阶向量天然存在配对。

确实取 $4\nu<\tau<1/(2\alpha+3)$，$L_n=\epsilon_n^{-\tau}$。选 $j$ 足够大使
$\tau(j-\alpha)>(4j+8/3)\nu$。那么在 $L_n\le L\le L_{n+1}$ 上，(3) 对第 $n$ 和第 $n+1$ 份仪器右侧都以 $\epsilon_n$ 的某一正幂趋零。用同一 $T_L$ 消去真梯度，两仪器的差可和，且所有截断均有相同极限。极限不依赖所用的截止函数，只要上述统一有界性和支撑成立。对 $v_\Gamma$ 可容许任一 $\nu<1/16$，对 $v_0$ 可容许任一 $\nu<1/20$。普通信息版本可以放宽至 $4\nu<1/(2\alpha)$。这些门费的增长上界仍未从格点或连续网证明。
