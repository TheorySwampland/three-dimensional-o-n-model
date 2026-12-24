# 实场中任意二次探针与非线性测试的协方差

**研究推导，待复核。** 取[实场 Lipschitz 比较](lipschitz.md)的任意有限图、$N\ge2$，场可张满全部实轴，$s_i$ 是单位自旋。用
$$
       U(x)=\sum_i u_i\cdot x_i,\qquad
       V(x)=\sum_i v_i\cdot x_i
$$
表示两个实线性函数，$d_j$ 为只改第 $j$ 个自旋时实测试 $\phi$ 的弦长 Lipschitz 常数。仍写 $K_{ij}(\psi)$ 为[标记路后取测试 (5)](lipschitz.md#回到球面)，$K^\circ_{ij}=K_{ij}(1)$。则
$$
 \boxed{\quad
    |\operatorname{Cov}(UV,\phi)|
        \le\sum_{i,j}d_j\sqrt{K^\circ_{ij}}\,
           \Big(|u_i|\sqrt{K_{ij}(V^2)}
                         +|v_i|\sqrt{K_{ij}(U^2)}\Big).
       \quad}                                                       \tag{1}
$$
因此同点二次测试满足
$$
    |\operatorname{Cov}((a\cdot s_i)(b\cdot s_i),\phi)|
                 \le 2|a||b|\sum_j K^\circ_{ij}d_j .                \tag{2}
$$
这里单条路从探针连到测试，含同点长度零的情形。若直接把一根探针移到测试一侧，求导时会多出与 $\phi$ 本身有关的一项。(1) 中该项已经消去。

## 两枚线性标记拆到两份

先在[普通槽与坐标表](lipschitz.md#高斯槽)的高斯积分计算。沿用 $p,F,F_S,\Lambda$，将 $U,V,\phi$ 都作为坐标表上的多项式，写 $P_A=\Lambda(Ap)$。槽张量只含普通槽，$U,V,\phi$ 的变量均为实高斯的多项式延拓。置 $\alpha=F_\varnothing(UV)/F$。这次选择随机泛函及逐槽交换双线性型 $B$ 保持
$$
          \operatorname{Re}\langle P_1,P_{UV}-\alpha P_1\rangle=0 .
$$
于是
$$
 \begin{aligned}
    B(P_1,P_{UV\phi})-B(P_{UV},P_\phi)
      =\langle P_1,P_{UV\phi}\rangle+\langle P_{UV},P_\phi\rangle
                                  -2\alpha\langle P_1,P_\phi\rangle .
 \end{aligned}                                                       \tag{3}
$$
右端取实部再平均等于 $2F$ 乘高斯槽偏置下的所求协方差，由等距极化。选好后在下文的全部项上用同一个 $B,\Lambda$。

对任意 $A,D$ 写
$$
          T_U(A,D)=B(P_A,P_{UD})-B(P_{UA},P_D).
$$
将 (3) 左端写成
$$
     \tfrac12\big(T_U(1,V\phi)+T_U(V,\phi)
                          +T_V(1,U\phi)+T_V(U,\phi)\big).             \tag{4}
$$
逐项展开时，将 $U,V$ 各当作一个最多接一条边的特殊槽，$\phi$ 是可接多条边的唯一顶点。

先看前两个 $T_U$。从 $U$ 开始走交替路，若 $U$ 未配对，或其路终于某个普通槽，按[在测试处停下](lipschitz.md#在测试处停下)交换整个分量，这一项在本个 $T_U$ 中消去。若路终于 $V$，在前两个 $T_U$ 之间交换整条路，**包括两端**。$V$ 从一份换到另一份，$U$ 也换份，故系数反号，$\phi$ 一直在第二份。这就消去两枚线性探针自相连接的全部项。

唯一剩下的路从 $U$ 到达 $\phi$。从变量 $i$ 出发，末端测试变量为 $j$，中间经过无重复的普通槽序列 $\gamma$，允许空序列。用 $S=V(\gamma)$ 表经过的普通槽集，$C_{i\gamma j}$ 表两端也算入的所有边权乘积，空序列时为 $C_{ij}$。由于 $U$ 和 $\phi$ 都是坐标表上的高斯多项式，这里不必添加任何额外首步。接到 $\phi$ 的末边固定在第二份，故每个 $T_U$ 只有一个交替着色。将其余匹配全部求和，余下的两份张量依次是
$$
   \begin{array}{c|cc}
       &\text{第一份}&\text{第二份}\\ \hline
     T_U(1,V\phi)&\Lambda p_S&
                        \Lambda((\nabla_j\phi)V p_S)\\
     T_U(V,\phi)&\Lambda(Vp_S)&
                        \Lambda((\nabla_j\phi)p_S)
   \end{array}
$$
这里到 $\phi$ 的边只对其本身求导，到 $V$ 的情形在上一步已消去。其余位置的 $V$ 可以与任何可用槽配对。按双线性型的收缩、边张量的 Hilbert–Schmidt 上界、Cauchy 和随机泛函等距，这两项的绝对值在平均后分别至多为
$$
        |u_i| C_{i\gamma j}
        \begin{cases}
           \sqrt{F_S F_S(V^2|\nabla_j\phi|^2)},\\
           \sqrt{F_S(V^2) F_S(|\nabla_j\phi|^2)} .
        \end{cases}                                                 \tag{5}
$$
最后两个 $T_V$ 只须交换 $U,V$。

## 归一与半径极限

沿用[带插入的标记路](lipschitz.md#回到球面)的半径逼近。在每点放 $m$ 个普通槽，另取每点一枚测试坐标。对不含 $|u_i|$ 的每个根式，按相同 $i,j$ 上的路作 Cauchy。因为
$$
             \sum_\gamma C_{i\gamma j}F_{V(\gamma)}(\psi)
                        =2F K^m_{ij}(\psi),
$$
除以 (3) 的 $2F$ 并计入 (4) 的 $1/2$ 后，得到单位半径极限中从 $U$ 出发的各项至多为
$$
 \tfrac12\sum_{i,j}|u_i|
       \left[
          \sqrt{K^\circ_{ij} K_{ij}(V^2|\nabla_j\phi|^2)}
          +\sqrt{K_{ij}(V^2) K_{ij}(|\nabla_j\phi|^2)}
       \right].
$$
至此都只处理多项式。在闭球乘积作保常数延拓与一次导数逼近，如所引证明，便可用 $d_j$ 控制梯度。相加 $V$ 出发的部分得到 (1)。

同一推导允许给定真边界后再用 (1)。例如在[条带及报告](dirichlet.md#先截断没有给真镜面的预测)的条件律下，对 (2) 中的 $K^\circ_{ij}$ 取平均，仍至多是原图单条普通桥的留侧质量，按单位自旋计。这里并未产生两条独立核的乘积。
