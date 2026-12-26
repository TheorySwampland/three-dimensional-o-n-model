# 对反射复制的实源选一份有统一涨落界的邻近源

**研究推导，待复核。** 为[有空带的实窗阵列](../failure/gap.md)给出另一种有限尺度估计。先在原格环面做一次带二次惩罚的极大化，借[有限体积实源棋盘 (3)](../bound/chess.md#带实面源的棋盘)同时控制所有真实磁通方向。即使一整套复制表的对数矩是体积阶，这里的单行尾界也不乘体积指数。

## 有限环面的二次上支撑

令 $\epsilon=d5^{-N}$，$g_N=e\sqrt\epsilon$，$\mathfrak f=F_N/g_N$ 为真实面角的动能归一。用无荷、无偏、齐次的 GG 正方偶环面，物理质量平方平移在固定紧段。以物理边长 $R\in d\mathbb N$ 的格立方分胞，每轴偶数个胞，共 $m$ 个。胞壁过原格站，作[闭胞实源](../bound/chess.md#带实面源的棋盘)。记 $X_B$ 为第 $B$ 胞的全部面读数 $\mathfrak f$ 经镜射拉回参考胞，公共面另乘 $1/\sqrt2$，内面不改。故 $\sum_B\|X_B\|_2^2=\|\mathfrak f\|_2^2$。设
$$
       p(v)=m^{-1}\log E\exp\sum_B(v,X_B).
$$
$p$ 有限、可微、偶、凸，$p(v)\le\frac12\|v\|_2^2$。这是[Maxwell 界](../lattice/maxwell.md#定理二分出-coulomb-自能)加记号中等距嵌入的伴随为收缩。另有
$$
       \log E\exp\sum_B(v_B,X_B)\le\sum_B p(v_B) .                  \tag{1}
$$

给定 $A\ge 4$ 和任意实单胞表 $v$，取
$$
 \begin{aligned}
   u&\in\arg\max_y\{p(v+y)-A\|y\|_2^2\},\quad v'=v+u,\\
   d\nu&=\exp\{\sum_B(v',X_B)-m p(v')\}\,d\mathbb P .
 \end{aligned}
$$
存在极大点，因为有限维且目标在无穷远趋于负无穷。写 $K=p(2v)$。有
$$
 \boxed{\begin{aligned}
    &p(v')\ge p(v),\quad \|u\|_2^2\le 2K/A^2,\quad
                         E_\nu X_B=\nabla p(v')=2Au ,\\
    &\log E_\nu e^{(f,\mathfrak f-E_\nu\mathfrak f)}
                                         \le A\|f\|_2^2
                      \qquad\text{对任意整环面实表 }f .
 \end{aligned}}                                                    \tag{2}
$$

确实取 $\theta=1/A$，由凸性和二次界有
$$
    p(v)+A\|u\|^2\le p(v+u)
              \le(1-2\theta)p(v)+\theta p(2v)+\tfrac1{2\theta}\|u\|^2 .
$$
给出位移界。极值方程及各胞间的镜射对称给均值等式。再把任意 $f$ 按相同等距嵌入写成 $f_B$，则由 (1) 及极值性，
$$
   \log E_\nu e^{(f,\mathfrak f)}
        \le\sum_B\{p(v'+f_B)-p(v')\}
        \le\sum_B\{2A(u,f_B)+A\|f_B\|^2\}.
$$
此即 (2)。这里没有对原给定的 $v$ 假设协方差上界。

## 任意大盒上的实势

取 $a_i=d5^{-i}$，$g_i=e\sqrt{a_i}$，$\ell_i=-\log g_i$，按同一五进网格作原正增广。令
$$
             Y_i=Q_{iN}\mathfrak f,\qquad h\le i\le N
$$
为[实面平均](../convex/packing.md#一份同时的面惩罚)，$\bar Y_i=E_\nu Y_i$。在任一格立方 $Q$ 内有由真面线性读出的实势 $T_h$，满足
$$
       d_{\rm lat}T_h=Y_h,\quad
       |E_\nu T_h(l)|+\sup_{i,p}|\bar Y_i(p)|\le C\sqrt K,\quad
       \log E_\nu e^{z(T_h(l)-E_\nu T_h(l))}\le C A z^2             \tag{3}
$$
对每键 $l$、每实数 $z$ 成立。盒内的 $d_{\rm lat}$ 不除格距。取 $Q$ 及固定倍扩大可嵌入环面即可。

证明中把均值和涨落分开。均值 $\bar Y_N$ 闭，按轴向量镜射，在边长 $2R$ 的小周期上所有分量的和为零。确实每一面方向至少有一个沿其切向的坐标镜射将它反号。由 (2) 每小周期二阶范数至多 $C\sqrt K$。同样性质在实面平均后仍成立，因 $2R$ 整除对齐，平均保持闭性和零均值，且为二阶收缩。对 $\bar Y_h$ 直接在小周期取 $d_{\rm lat}^*\Delta_+^{-1}$。对 $Y_h-\bar Y_h$ 则只在 $Q$ 及所需格带作[反射延拓](../guard/sparse.md#盒内的规范与较粗读数)，在双倍周期取同一算子。两者都由[三维格频求和](../diagonal/reconstruct.md#局部小规范)得到行二阶范数的一致界。后一份的延拓范数至多 $\sqrt8$，再用 (2) 即得 (3)。对均值用小周期是为了避免整盒的二阶范数增长。

特别地，若 $p(2v)\le K_0$，$A,K_0$ 固定，则任一物理边长 $S\ge1$ 的盒及给定固定物理扩大上，以下真实事件的失败概率至多
$$
                       C_{A,K_0} S^3 e^{-c_A\ell_h^3}.             \tag{4}
$$

* 每层 $i\ge h$ 有 $|Z_i|+|Y_i|\le C\ell_i^2$，主角恰为 $g_iY_i$。在此范围内可读真实标签，通过所需的活动宽窗和保留外圈窄窗。
* 盒内有一份高度 $h$ 的站规范，内部键角不超过 $C g_h\ell_h^2$。

事实上 (2)、(3) 给逐面及势行的越界尾 $C e^{-c_A\ell_i^4}$，先取 $h$ 使阈值盖过确定均值。标量用[任意实倾斜的理想标量 (1)、(5)](../guard/charge.md#带振幅的角字符)，逐坐标尾至多 $C e^{-c\ell_i^3}$，没有 $\|v'\|$ 的损失。按 $C S^3 a_i^{-3}$ 个位置求并并按层求和即可。小实扫面使实际与理想历史相合，按[闭盒的窗口检查](../diagonal/guard.md#闭盒中的读数)得第一项。实际键与 $e^{ig_hT_h}$ 之比在盒内平坦，给第二项。向盒外多读固定余地时先在更大盒实施。对未倾斜真空直接取 $v=0$。

下文[切开反射阵列](cut.md)每次只用 (4) 的单盒失败概率，不要求这些事件独立。
