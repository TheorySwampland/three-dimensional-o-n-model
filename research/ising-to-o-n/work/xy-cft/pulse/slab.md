# 实际相对迹的整张热板和面上振幅的传递

**研究推导待复核。** 沿用[振幅分档](packet.md)的 $\widehat{\mathcal H},\mathcal K,\mathcal L,\Phi_i\to P$，以及[完整物理相对迹 (1)–(2)](../pairball/physical.md#结论)中 $Z_i=\theta_i/c_i$ 和方向 $\zeta$，$0<c_i\to0$。每行仍可不共形。先把实际插入识别到整个 $\mathcal L$ 上，再用一次真球面代表限制两端面振幅的相对大小。

## 结论

记 $H_i,H$ 为相应的时间平移能量。对固定 $s>0$，写
$$
         B_{i,s}=e^{-sH_i} Z_i(0)e^{-sH_i}
                    \quad\text{在 }\mathcal H_i\text{ 上},\qquad
         B_s=e^{-sH}\phi_\zeta(0)e^{-sH}
                    \quad\text{在 }\mathcal K\text{ 上},
$$
$\phi_\zeta$ 为 $P$ 处的[物理点场 (2)](../fixed/board.md#结论)。则
$$
   \boxed{\qquad [B_{i,s}]\ \text{约化 }\mathcal L,\qquad
                        [B_{i,s}]|_{\mathcal L}=B_s|_{\mathcal L}.
         \qquad}                                                   \tag{1}
$$
按 $\mathcal L\subset\widehat{\mathcal H}$ 读为强作用。尤其 $B_s$ 在 $\mathcal L$ 上自伴。把两端热时间改成任意不同的固定正数也成立，且可同时平移空间及取有限积。没有断言 $\widehat{\mathcal H}$ 中正交余部的作用也由 $B_s$ 确定。

对任一行内已成为磁向量的极限物理荷，即 $\chi|_{G_*}=1$ 且 $\mathcal K_\chi\ne0$，定义两份数
$$
 \begin{aligned}
     l_\chi &=\inf\{a\ge0:\ c_\chi((c_i^{-a})_i)>0\},\\
     u_\chi &=\inf\{a\ge0:\ c_\chi((c_i^{-a})_i)=1\}.
 \end{aligned}
$$
$c_\chi(t)$ 为[各荷的平方质量 (1)](packet.md#同一荷上的同一份尾)，空集下确界为 $+\infty$。令
$\Gamma=\{\gamma:Q_\gamma\zeta\ne0\}$。则
$$
    \boxed{\begin{aligned}
                  l_1=u_1&=0,\\
     l_\chi-1\le l_{\gamma\chi}&\le l_\chi+1,\\
     u_\chi-1\le u_{\gamma\chi}&\le u_\chi+1
                        &&(\gamma\in\Gamma).
         \end{aligned}}                                           \tag{2}
$$
无穷减一仍读无穷。这些荷都出现，且 $\Gamma$ 对取逆封闭。故在 $\Gamma$ 生成的每个荷上，$u_\chi$ 至多为最短字长。非平凡荷即使 $l_\chi=u_\chi=0$，也还可能有比 $c_i$ 任意负幂更慢的振幅发散。

## 真空向量识别实时间插入

取实时间紧支光滑窗 $f$，记 $W_i=Z_i(f)$，$W=\phi_\zeta(f)$。用对能量光滑向量的作用与从属闭包，不要求实窗给出本质自伴算子。先有
$$
                 [W_i\Omega_i]=W\Omega .                           \tag{3}
$$
确实左边在 $\mathcal K$ 内且有一致的全部固定阶时间能量矩，见[真空向量 (3)](../pairball/physical.md#从局部真空向量到共同物理空间)。对其先加一份固定热步 $e^{-aH}$。此时可以直接积分实时间平移的热真空点，因谱锥与[相对板界 (3)](response.md#从一张镜面到自由预测)给共同的一阶导数。积分内的强极限由[热真空相对迹 (2)](../pairball/physical.md#结论)是 $\phi_\zeta$ 的相应热真空点，权为 $(2a)^{-3}$。热步单射即得 (3)。

由于 $\zeta\in\mathcal L$，$B_s$ 和 $W$ 保持 $G_*$ 的不动部分。这里对 $W$ 先在共同能量光滑域使用，继以闭包。确实[物理点场的按荷制备](../fixed/fusion.md#可选保正的制备)中的群平均只选荷时对任意低态成立，故群元在场标签上的作用就是它在物理空间的作用。从属闭包与类空区的对易取[相对迹同区从属 (2)](domain.md#所需的局部代表)和[全物理点场的共同域](../copy/covariant.md#共同域和局部代数)。

## 只在一侧加热

对 $a>0$，算子
$$
                  e^{-aH_i}W_i,\qquad e^{-aH}W
$$
在各自磁空间、完整物理空间有共同的有界延拓。所用的两单位能带 $m,n$ 间的范数界为
$$
               C_{f,k}(1+m+n)^4(1+|m-n|)^{-k},
$$
前者见[真空向量的能量估计](../pairball/physical.md#从局部真空向量到共同物理空间)，后者见[物理点场能量块](../fixed/board.md#实时间光滑窗)。在 $m$ 侧有 $e^{-am}$ 后取 $k>7$ 即可绝对求和。延拓同原闭包上的作用一致，因为闭包由图收敛取得。

写 $p_i^{\rm m}$ 表 $\mathcal K_i$ 到 $\mathcal H_i$ 的投影。其超积约化 $\mathcal K$，限制是到 $\mathcal L$ 的投影 $p_*^{\rm m}$。为见约化性，对任一 $\xi=[\xi_i]\in\mathcal K$，$p_i^{\rm m}\xi_i$ 在 $\{g_i\xi_i:g_i\in G_i\}$ 的闭凸包内。每个给定精度可用至多 $O(\|\xi_i\|^2/\epsilon^2+1)$ 个向量的平均逼近，按 Haar 独立抽样计算二阶误差即可。对任何成员序列 $[g_i]\xi\in\mathcal K$，故投影也属其中。

取一只与 $f$ 的支撑严格类空分离的时零小盘，并给该支撑取一只与小盘严格类空分离的有界大双锥。任取小盘内的物理有界算子 $X$，在各行略扩小盘内按[局部强实现](../cofinal/family.md#内支撑的强实现和外支撑的弱上界)取一致有界的 $X_i$，使它们在 $\mathcal K$ 上有强作用 $X$。则
$$
        W_i p_i^{\rm m}X_i\Omega_i
                          =p_i^{\rm m}X_i W_i\Omega_i .             \tag{4}
$$
确实 $W_i$ 的有界变换在大双锥磁代数中，有[保持磁投影的物理提升 (1)](../pulserow/join.md#连通开集)。它们与 $X_i$ 对易，故其磁限制与 $p_i^{\rm m}X_i|_{\mathcal H_i}$ 对易。也可对 $|W_i|$ 的谱投影及极分解的部分等距逐一这样操作，给出 (4) 的域及等式。这里并未将 $p_i^{\rm m}$ 自身当作局部算子。

在 (4) 左右乘上左热步取强极限，右边由 (3) 及上段恰为 $e^{-aH}p_*^{\rm m}XW\Omega$。又因 $W$ 与 $X$ 对易，$G_*$ 固定 $W$，此向量就是 $e^{-aH}W p_*^{\rm m}X\Omega$。由[物理小开盒的真空循环性](../cofinal/open.md#一个共同的小开盒)，投影后的输入在 $\mathcal L$ 中稠密。用有界延拓，得到
$$
              [e^{-aH_i}W_i]\big|_{\mathcal L}
                             = e^{-aH}W\big|_{\mathcal L}.          \tag{5}
$$

再加右热步 $e^{-sH_i}$，另一端取 $a=s$。实窗取积分一、支撑缩到零且一阶绝对矩趋零的非负逼近。两端热步各留一半支付板范数，剩余一半借谱锥支付实时间、空间的一阶导数，故撤窗在算子范数上一致成立。实窗下 $W_i$ 在能量光滑域对称，双热板自伴，传极限即得 (1) 及约化。不同热时间只须再各乘固定热步。

## 真实一份插入放大的振幅

用 $\mathcal B_{\le t}$ 和 $P_{\le t}$ 表[逐行上确界限制的闭空间](packet.md#同一荷上的同一份尾)及其投影。对 $a\ge0,\delta>0$ 置 $t_i=c_i^{-a},T_i=c_i^{-a-1-\delta}$。在 $\widehat{\mathcal H}$ 上有
$$
                   [B_{i,s}]\mathcal B_{\le t}
                                      \subset\mathcal B_{\le T}.    \tag{6}
$$
事实上对 $\|h_i\|_\infty\le C t_i$ 且二阶一致有界的一组代表，任意固定 $p<\infty$ 有
$$
                \|B_{i,s}h_i\|_{L^p(p_i)}
                                    \le C_{s,p}t_i/c_i .
$$
在真实欧氏图中，这是把正时间 $s$ 的 $h_i$ 乘上零点的真球面代表再投给负时间 $-s$ 的面，真球半径取 $s/4$。代表的 $p$ 阶界由[标量原函数](../pairsector/primitive.md#结论)取得，板配对先用两侧各自的有界磁准备，再由有界条件期望及二阶逼近用于面函数。两端固定正隙下取到的正是[双热板](trace.md#输入和结论)。因此超过 $T_i$ 的二阶平方不超过
$$
                  C_{s,p}^p c_i^{\delta(p-2)-2a-2},
$$
选 $p$ 足够大即可。对闭线性包用板范数上界延拓，得 (6)。

给 $\chi,\beta$ 取单位向量 $\xi\in\mathcal K_\chi,\eta\in\mathcal K_\beta$，两荷都在 $\mathcal L$ 中。记 $B=[B_{i,s}]$。由 (1)、(6) 和[压缩为标量](packet.md#从逐行热步到整份物理荷)，
$$
 \begin{aligned}
      c_\chi(t)|\langle\eta,B_s\xi\rangle|
        &=|\langle\eta,B P_{\le t}\xi\rangle|\\
        &=|\langle P_{\le T}\eta,B P_{\le t}\xi\rangle|
           \le\|B\|\sqrt{c_\beta(T)c_\chi(t)} .
 \end{aligned}                                                       \tag{7}
$$
第一行用 $B^*\eta\in\mathcal L$。再对 $B^*$ 用 (6) 的正交补形式，可得
$$
       (1-c_\beta(T))|\langle\eta,B_s\xi\rangle|
             \le\|B\|\sqrt{(1-c_\beta(T))(1-c_\chi(t))}.
                                                                    \tag{8}
$$
只需在左侧内积的第一槽插入 $1-P_{\le T}$，再在第二槽的 $B$ 右侧插入 $1-P_{\le t}$。故非零矩阵元分别将正质量和全质量从 $t$ 传到 $T$。交换两端亦然，因 $B$ 自伴。

对 $\gamma\in\Gamma$，$Q_{\gamma\chi}B_s Q_\chi$ 非零。这里只需[局部性使每一块都非零](../fixed/fusion.md#局部性使每一块都非零)的证明，对 $Q_\gamma\zeta$ 不要求保正或底态。若该块为零，撤掉两侧固定带上的热步，利用平移得该标签的点场消去 $\mathcal K_\chi$ 中的全部能量光滑输入。在一只类空小盒取 $\chi$ 荷制备，对易后消去该点场涂抹的真空像。由小盒这些制备的共同核为零，所有真空像均为零，与 $Q_\gamma\zeta\ne0$ 矛盾。因此 $\gamma\chi$ 也出现。取 $\chi=1$ 再用自伴可见 $\Gamma$ 对取逆封闭。按每块选择一对有非零矩阵元的单位向量，令 $\delta\downarrow0$ 即得 (2)。

此处已把实际归一化迹的非零块传给全部相应的荷，并得到面上振幅的必要限制。$c_\chi(t)$ 的临界增长率仍无法单独指定，(2) 不判迹的符号。
