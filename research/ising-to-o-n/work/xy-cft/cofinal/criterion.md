# 不限制门费随精度增长的一组真实判据

**条件定理，研究推导待复核。** 在[固定表真实导数](derivative.md)中，不再要求任何跨级的门费增长率。特别避开[同心信息的真边界障碍](obstruction.md)。以下判据仍未从模型推出。它分别使用两场输出的 Bures 差、基场中可见的局部校正和一段指定频率的初态读数。

## 可取逐级有限的表

保留该文 (1) 和在 $P_i,Q_i,P$ 上的三处精度 $\epsilon_n=2^{-n-2}$，基场上再取[激发态精度](precision.md)。是否同一份试验只对每组三个场分别要求。使用同一组三槽前缀真磁门，所用磁窗为固定阶 Gevrey 窗。也可只取至首个 $\epsilon_n\le b_i^{1+\eta}$ 的有限表，$\eta>0$ 固定。各固定 $n$ 只要求该级的门费对 $i$ 有有限上界。用三份场轮流扩大及有限覆盖，这一条本身总可满足，见[逐对场的选取](duet.md#两次选取即足够)。以下条件则要求能在保留这条的情况下满足。

* 记完整矩阵阶数为 $d_{i,n}$，两场输出态的 Bures 距离为 $u_{i,n}$。取距离时可在每个新增槽内单独换基。令 $K_{i,n}=1+\log(d_{i,n}/\epsilon_n)$。要求
$$
             \lim_{N\to\infty}\limsup_i
              \frac1{b_i}\sum_{n>N}
                \min\{\epsilon_n,\,
                          \sqrt{\epsilon_n K_{i,n}}\,u_{i,n}\}=0.   \tag{1}
$$
* 在 $P$ 上只求[单槽可见变化 (1)](visible.md#有限维的一份商)。记三槽之和为 $z_{i,n}$，采用[圆柱校正](variable.md)及[靠边收窄](../membrane/switch.md)的变化。要求
$$
               \lim_{n\to\infty}\limsup_i
                      \sqrt{\epsilon_n K_{i,n}}\,z_{i,n}=0 .        \tag{2}
$$
* 取 $0<\rho<1/4$，$t_n=\epsilon_n^\rho$，以及固定正整数 $q$。记 $G_{i,n}$ 为在 $P$ 上的检测梯度，$D=D_{\rm p}$，$v_\Gamma$ 为上述边缘收窄初态。要求
$$
          \lim_{n\to\infty}\limsup_i
           \left|\operatorname{Re}
                 \langle G_{i,n},(1-e^{-t_nD})^q v_\Gamma\rangle
           \right|=0.                                              \tag{3}
$$
只测高频率余量。可以用更强的上盖替代 (3)，例如某整数 $j\ge1$、$q>j$ 时
$$
          \lim_{n\to\infty}\limsup_i
                     t_n^{j-1/2}\|\Pi_A G_{i,n}\|_j=0,               \tag{4}
$$
其中 $\Pi_A$ 为 $A$ 的共形子表示投影。直接用[初态带范数 (2)](detector.md#只把实际梯度的高能截去)，对 $L$ 为二进带号，按 $L^{1/2-j}\min(1,(t_n L)^q)$ 求和即可。此处只需 $\Pi_A$ 所在的那一份物理梯度，未对整个仪器的场能量提出要求。

## 接到实际割线

在 (1)–(3) 下，仍有
$$
      \lim_i \frac{C(Q_i)-C(P_i)}{b_i}
         =2\operatorname{Re}\int_0^\infty\int_{\mathbb R^2}
                            F_C(\tau,y;A)\,dy\,d\tau .               \tag{5}
$$
证明按[固定表 (4)–(5)](derivative.md#先送实际作用的分层差商)，将 (4) 换成 (1)。因为[级差的均方上盖 (2)](cost.md#一份均方费用)正是小式中的首项和第二项之小乘固定常数，换基不影响级差，送 $n$ 时可用 (1) 控制尾。固定级的门费对 $i$ 有界，因此固定级的斜率仍由基场真门变化给出。局部变化以[只付可见部分 (2)](visible.md#有限维的一份商)及 (2) 去掉。初态变化在 (3) 扣去后留下
$T_n=1-(1-e^{-t_nD})^q$。用[激发精度替换梯度](precision.md#一次幂的精度模量)和[正则化的初态积分 (7)](../membrane/abel.md#真实磁门的初态贡献)的第一行，只付
$$
    O\!\left(\sqrt{\epsilon_n}\,[t_n^{-2}
                    + t_n^{-1/2}\sqrt{\log(e/\epsilon_n)}]\right).
$$
这里没有第二行的门费，因为高频率尾已在 (3) 单列。真梯度的 $T_n$ 配对由同文 (2) 给出 (5) 的积分。

因而在[有限长曲线](curve.md)上，每一固定 $C$ 的几乎处处导数可用上述三式。其绝对连续性只用 (1) 的局部有界版本。具体地，若在曲线的一份紧子段内任取 $P_i,Q_i$，在该对场上可实现共同检测且
$$
         \sum_{n\ge1}
           \min\{\epsilon_n,\sqrt{\epsilon_n K_{i,n}}\,u_{i,n}\}
                            \le C_1 d_m^\circ(P_i,Q_i),
$$
则 $C$ 关于 $d_m^\circ$ 为 Lipschitz。此处不需在第三场实施，也无需对局部修正或梯度作要求。另一方向，实际可得单项绝对连续时，也无需本条上盖。
