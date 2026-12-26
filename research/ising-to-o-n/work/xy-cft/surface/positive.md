# 同号最低层的每个磁融合系数严格正

**条件定理，研究推导待复核。** 三维最近邻临界零场自由 XY 的一条共形磁子列，磁场 $Z$ 为二点 $|x-y|^{-2h}$ 的复腿，$1/2<h<1$。普通二点无接触。只加[磁径向的每个有界能带有限维](../screen/trace.md)，不假设已知格点谐波极限或正场压强。取 $D$ 为径向能量，荷 $k$ 的谱底为 $L_k$，由有限维及[单重性](simple.md)有单位标量初级态 $\Omega_k$。每一荷以[纯正磁词投影](../convex.md#只测纯荷词)的正号定相位。

对任意 $k_i\ge1$，$k=\sum_{i=1}^l k_i$，以及任意互异位置 $x_i$，
$$
          \boxed{\qquad
          \left\langle\prod_{i=1}^l\Omega_{k_i}(x_i)
                                      \bar\Omega_k(\infty)\right\rangle
                               >0 .
            \qquad}                                                 \tag{1}
$$
例如一枚荷 $k-1$ 底层加两枚普通正腿，对荷 $k+1$ 底层的矩阵元在两正腿相碰时必有宽度 $s^{L_2-2h}$ 的正主项。这里不预设 $k$ 附近的荷谱严格凸。

## 非零的纯磁测试

记 $P=\prod_i\Omega_{k_i}(x_i)$。各槽可用相应的纯正磁词缩小到该中心，乘常数和宽度幂次。按[多槽的谱消元](../stress/multiple.md#同时收敛与外测)，这些配对及其位置导数有共同极限，在任一固定外包球中相应向量强收敛。所需条件是每槽在中心小球内的任意有限阶幂展开和其余槽在外侧的粗幂上界。前者按 $s^{D-L_{k_i}}$ 及有限带投影，后者用磁点 Wick 或[普通腿的转移](../stress/radial.md#带缓冲的磁点是有界算子)，见[同号小团的用法](all.md#作为磁点插入的最低层)。这里不使用该文的其它假设。

平移、伸缩后，所有 $x_i$ 可放在半径 $1/8$ 的球内，且不在原点。关于半径 $1/2$ 的同心球，$P$ 的反射平方严格正。事实上对两个子词，在[双副本乘积下界](../several.md#折叠用法)
$$
                   N(AB)N(A\bar B)\ge N(A)^2 N(B)^2
$$
中用共同的球反射平方 $N$。可先对磁模板换成平面反射，再用正的共形权和联合极限还原。单槽严格正，所有组合有限，逐槽归纳即得。

故存在一张 $k$ 枚普通正腿的表 $T$，使 $\langle P\bar Z(T)\rangle>0$。可取上述球反演后的磁近似，逐个保留点位标量正权，并将各宽度固定得足够小。由实解析性，这个测试在任一分离位置开片上有正点。另有开稠条件 $[Z(T)]$ 在 $L_k$ 上投影非零。因而可以固定互离小盒，各在 $1/2<|z|<3/4$，使从各盒选一枚点组成的 $T$ 同时满足
$$
                 \langle P\bar Z(T)\rangle\ge c,\qquad
                 \langle\Omega_k,[Z(T)]\rangle\ge c>0.              \tag{2}
$$
将各点取盒中均匀分布，相互独立，记对应期望为 $E_T$。

## 通过一张固定磁表

取另一张纯正点表 $X$，含 $k$ 个互异非零点，均在 $1/4$ 球内，且 $\langle\Omega_k,[Z(X)]\rangle>0$。置 $B_R=Z(R I X)$，$I$ 是单位球反演。对任意选在上述小盒并集内的 $k$ 枚互异点 $V$，
$$
         R^{kh+L_k}\langle B_R\bar Z(V)\rangle\le C .
$$

确实球内的 $[Z(V)]$ 一致有界，由反射平方的普通 Wick 即可，因只有同号点可能接近。在两个球之间传播第 $k$ 荷，准确写法为
$$
 R^{kh}\langle Z(V)\bar B_R\rangle
         =c_X\langle [Z(X)],R^{-D}[Z(V)]\rangle,\qquad
                 c_X=\prod_{x\in X}|x|^{2h}.
$$
所以 $V=T$ 时上述上界量对充分大的 $R$ 还有统一正下界，由 (2) 及 $L_k$ 与余谱的间隙即可。

再取独立同律的 $S$。用[中介磁表的定向数内积](../pole/gram.md#有限图内积)及[实际配偶分组](../stress/ring.md#保留真实配对)，得
$$
 \begin{aligned}
   &\left(E_T\left[\langle P\bar Z(T)\rangle
                                \langle B_R\bar Z(T)\rangle\right]\right)^2\\
   &\qquad\le
      \langle P\bar B_R\rangle\,E_{T,S}\left[
        \langle Z(T)\bar Z(S)\rangle
                \sum_{\substack{U\sqcup V=T\sqcup S\\ |U|=k}}
                   \langle P\bar Z(U)\rangle
                   \langle B_R\bar Z(V)\rangle\right] .
 \end{aligned}                                                       \tag{3}
$$
说明积分传递。先以正近似把 $P$ 写成恰好 $k$ 枚普通正标签，所有归一化因子等次保留。固定宽度，取 $T,S$ 的格胞平均后作原格定向数 Cauchy，见[一次同壳二次型 (4)](one-side.md#同壳取一次二次型)。普通 Wick 与二点无接触控制 $T,S$ 间的对角。此时可先只取上述小盒的分段平均，二点测度的收敛足够，因每条配对边只使用不同的位置变量。其余因子没有异号近点。

恢复 $P$ 时，对 $\langle P\bar Z(U)\rangle$ 用半径 $1/3$ 的球反射 Cauchy。内端范数一致有界，外端反射平方按 Wick 也一致有界。故可以在积分中送各宽度趋零。实际分组只在取极限前使用，未将最低层向量本身当作一种原格单项式。

(3) 左边至少为 $c' R^{-2kh-2L_k}$。右边方括号的平均至多为 $C R^{-kh-L_k}$，因为 $\langle Z(T)\bar Z(S)\rangle$ 可积。于是
$$
             R^{kh+L_k}\langle P\bar B_R\rangle\ge c''>0 .
$$
用同一径向传递公式，左边趋于
$c_X\langle [Z(X)],\Omega_k\rangle\langle\Omega_k,[P]\rangle$，
即得 (1)。
