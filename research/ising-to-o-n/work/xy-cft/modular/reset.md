# 从真空生成的空间与局部置换

**条件定理，研究推导待复核。** 用[有限能量闭包上的联合表示](transport.md)的几何，仍取三维零场 XY 真自由 $\beta_\chi$。第一节不加带权压强条件。以后取 $\mathcal P_R=O(1)$，不需要预先有非高斯极限。$F\Subset W$ 为开坐标矩形，$B=W^c$，$M,N$ 分别为两侧有界算子列在全部有限物理能量闭包 $\mathcal K$ 上的单次压缩所生成的代数。暂不加外部辅助，允许最后给 $B$ 加一份固定有限维参考。

## 真空生成的部分

记 $\Omega=[\Omega_R]$，$\omega$ 为真空态，$\mathcal K_{\rm loc}$ 为所有有界物理矩形上的压缩及其任意时空平移从真空生成的闭空间。记物理能量为 $H$，时空平移为 $U(a)$。则
$$
 \boxed{\qquad
          \mathbf1_{\{0\}}(H)\,\mathcal K_{\rm loc}
                 =\mathbb C\Omega,\qquad
          \mathcal K_{\rm loc}\subset
                     \overline{N\Omega}^{\mathbb C}.
        \qquad}                                                       \tag{1}
$$
这里没有必要把全部 $\mathcal K$ 限制到磁子空间。

先说明 $\mathcal K_{\rm loc}$ 是所有有界物理矩形上单次压缩作用真空的闭线性包。给定单枚压缩及其任一固定时间平移，可将它放在充分大的有界矩形代数中。对小内方窗用[整方窗的单位速度](../action/unit.md#原格结论)，放大外方窗直至其允许时间覆盖所给值。

与全部外压缩的对易按[全部有限能量](duality.md#全部有限能量)由双侧频谱取得，故由[矩形对偶](duality.md#收缩和放大)知所称包含。空间平移直接平移格点即可。一份有限词因而在某个更大的有界矩形代数中，取该代数酉的有限线性组合，用同时纯化在再稍大的真实矩形内实现其真空向量即得断言。

若 $Z$ 是这样的单枚局部压缩，则
$$
       \langle Z\Omega,U(0,x) Z\Omega\rangle
                             \longrightarrow |\omega(Z)|^2
                           \quad (|x|\longrightarrow\infty).
$$
事实上对每个充分大的固定 $x$，由[矩形同层乘法](duality.md#全部有限能量)可直接在格点真空上读取，故可用[任意两块的最大相关](../../ising-ii/maximal.md#结论)，误差为 $O_Z(|x|^{-1})$。沿任一条空间轴的酉群取 Cesàro 平均，便知空间平移不变部分只剩真空。由[谱锥](vector.md)，零能部分在其中。这给第一式。

取 $\eta\perp N\Omega$。对任一有界矩形上的 $Z$，函数
$\langle\eta,U(t,x)Z\Omega\rangle$ 在开实集为零，因为 $x$ 可先取在一块充分远的开区，$t$ 够小即可用前述矩形实现放入 $N$。沿每一这样的 $x$ 用正能量作上半平面延拓，知所有上半平面值均为零。在固定正虚时间，谱锥又给各空间变量复邻域的解析性，因而为零可延至全部空间平移。回到原点即知 $\eta\perp Z\Omega$，证得 (1)。

## 两侧真空乘积态的正规延拓

以下用带权压强条件。令 $\pi:M\bar\otimes N\to M\vee N$ 为[共同乘积表示 (1)](transport.md#结论)。有
$$
                (\omega|_M\bar\otimes\omega|_N)(\ker\pi)=0 .          \tag{2}
$$
事实上在[共同复时间](transport.md#共同复时间)中取两端为真空。对 $Z\in\ker\pi$，由局部实时间酉得到零值，再延入下半平面。将时间取为 $-iu$，$u>0$，在 $Z=X\otimes Y$ 上该泛函的值为
$$
                 \langle X^*\Omega,e^{-uH}Y\Omega\rangle .
$$
令 $u\to\infty$，由 (1) 得 $\omega(X)\omega(Y)$，这里 $X^*\Omega\in\mathcal K_{\rm loc}$，$Y$ 可在整个外部。

需要对空间张量积中的一般 $Z$ 取相同极限。对 $u\ge1$ 使用引文 (3)、(6) 的逐能量格核分解，高格尾一致趋零。在任一固定格上写
$\Pi_L X^*\Pi_L$ 的核展开，转为对 $X$ 的表达。每个固定系数算子作用真空后，$e^{-uH}$ 在所得向量上强收敛，故相应正规泛函依范数收敛。各格用绝对可和性排尾，证明整个泛函列按范数收敛。其极限在乘积上已算出，遂得 (2)。

故对任意 $\varphi,\psi\in\mathcal K_{\rm loc}$ 的单位向量，乘积态
$$
                     \omega_\varphi|_M\bar\otimes\omega_\psi|_N
                                                                      \tag{3}
$$
是 $M\vee N$ 上的正规态。理由是 $\ker\pi$ 是一份超弱闭双侧理想，故 (2) 对两侧各自用代数元素从真空制备的态亦成立。由 (1) 可在第二侧逼近 $\psi$。对第一侧，若投影 $p\in M$ 满足 $p\Omega=0$，则 $pN\Omega=0$，故 $p\varphi=0$。因此 $\omega_\varphi|_M$ 的支撑包含于 $\omega|_M$ 的支撑之内。对 $\ker\pi$ 的中心单位投影按 $\omega_\psi|_N$ 取切片，所得正算子在 $\omega|_M$ 上为零，遂在 $\omega_\varphi|_M$ 上为零。即得 (3)。给 $\psi$ 加一份固定有限维参考并把该参考放入 $N$，由矩阵放大得到同一断言。

## 保持低能的局部等距

给定 $\mathcal K_{\rm loc}$ 中任意固定有限组输入和一份 $\varphi$，可在真实平面上取共同的局部等距
$$
             J_R:\mathcal H_R\to\mathcal H_R\otimes\mathcal D_R
$$
满足以下三条。

1. $J_R$ 在 $B$ 上为恒等，$\mathcal D_R$ 是无能量辅助。
2. 诸输入向量代表的输出物理能量紧，按[换位 (8)](transport.md#真实平面上的等距)理解。
3. 整个 $W$ 上的输入算子经 $J_R$ 后都可只在 $C=W\setminus F$ 及辅助上读出。精确地，存在一个正规保单位星同态

$$
      \Gamma_R:\mathcal B(\mathcal H_{W,R})
                \longrightarrow\mathcal B(\mathcal H_{C,R}\otimes\mathcal D_R),
      \qquad
      J_R Z = (1_F\otimes\Gamma_R(Z))J_R .
                                                                      \tag{4}
$$
此式在 $B$ 上可放大，即使 $Z$ 同时作用于 $W$ 和 $B$ 也有效。第一份输出的 $F$ 约化固定为 $\varphi_R$ 在 $F$ 上的约化。

证明时加入有限参考，把输入表合成一个单位向量 $\psi$。记格点输入为 $\psi_R$，取单位代表 $\varphi_R$。用 (3) 及[任意联合读数的还原](transport.md#任意联合读数)，所得正规态可以用带一份无能量辅助的单位向量 $\eta_R$ 读取，且其 $FB$ 加参考的约化与
$$
          (\varphi_R)_F\ \otimes\ (\psi_R)_{B\,\mathrm{参考}}
                                                                      \tag{5}
$$
的迹距沿超滤趋零。这里括号下标表示对应约化密度矩阵。具体取 (3) 的可数向量态分解并用正交标号叠加，能量紧性由[换位的同一论证](transport.md#真实平面上的等距)取得。为核对 (5)，对乘积列测试恰为 (3)；对任意联合列测试，两边都由 Hilbert–Schmidt 超积上同一压缩及其正规泛函读取，(5) 右侧只须单张量，无需逼近。逐格取迹范数见证即得所称收敛。

取 $(\varphi_R)_F$ 在 $F$ 与一份可分无限维系统 $G$ 上的纯化 $\chi_R$。则 $\chi_R\otimes\psi_R$ 是 (5) 的一份纯化，环境为 $G$ 加输入的全部 $W$。把 $\eta_R$ 的环境取为 $C$ 和可分无限维的 $\mathcal D_R$。由[纯化的极分解](../action/recovery.md#同时搬动一组向量)，可取环境间酉
$$
         V_R:G\otimes\mathcal H_{W,R}\to
                           \mathcal H_{C,R}\otimes\mathcal D_R
$$
将两份纯化的向量误差送到零。可分无限维时用足够多的奇异值逼近即可。令
$$
      J_R\xi= (1_F\otimes V_R\otimes1_B)(\chi_R\otimes\xi),
         \qquad
      \Gamma_R(Z)=V_R(1_G\otimes Z)V_R^* .
$$
于是全空间的 (4) 逐格精确成立，能量紧性则从带参考的 $\psi_R$ 传回每一份输入，范数趋零的代表误差不影响结论。

此处已控制原缓冲带的输入不会进入第一份输出的 $F$。不过一份仅触及 $W$ 外侧少许的算子，也可能在 (4) 后用到整个 $C$。在有角接触的区域上若要只用 $C$ 的一段，还需有方向的支撑控制。
