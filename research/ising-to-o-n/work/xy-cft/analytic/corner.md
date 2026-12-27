# 在两座格胞之间传播全部低磁层

**研究推导，待复核。** 取[当前场割线](resolve.md)的 $p_j,q,Q,z,d,\mathscr L$ 和共同粗化 $K$，倍率 $b$ 为奇数。取 $0<\delta<1/100$，$d_j^*=3+j\delta$，使 $Q$ 的磁谱在 $(3,d_{10}^*]$ 为空。这里 $d$ 仍指字母的强距离。固定正整数 $m_0$，$B=b^{m_0}$，各次用到的格长个数在 $A\mathscr L$ 以内，$A$ 可预先任取。令
$$
  e=(1/2,0,0),\qquad v=(b-1)e\in\mathbb Z^3,\qquad
  T=\lceil\mathscr L^2\rceil,\qquad
  T^2\le R\le b T^2,\qquad \Lambda=\mathbb Z^3\cap B_2(e,R).
$$
$B_2(e,R)$ 为 Euclid 球。此处 $R$ 计字母格数。每换一次尺度均在细输入处先平移 $v$，使 $e$ 仍在下一层的 $e$ 处。记
$$
        C^qF=E_q[\tau_vF(Y^0)\mid Y^1_\Lambda],
                      \qquad T^q=(C^q)^{m_0}.
$$
$Y^a$ 为逐档粗化的完整表。各 $p$ 层作同一操作，此时在相应连续 $m_0$ 次中使用各自实际联合律，按从细到粗的次序合成 $T_j^p$，用 $j$ 计 $B$ 步。以下函数空间取 $\Lambda$ 上全部实函数，$\|\cdot\|_w$ 表 $L^w(q)$，$1<w<\infty$。矩阵范数可按固定维度任取。

## 同一个有限维块和高层余项

记 $E=\mathbf1_{[0,3]}(D)\mathcal H_Q$，取的是完整磁层，含真空及所有对称类型。置 $S=B^{-D}|_E$。有线性映射 $J$ 从 $\Lambda$ 上函数到 $E$，$U$ 从 $E$ 到 $\Lambda$ 上函数，满足
$$
 \boxed{\begin{gathered}
          \|JF\|\le C_w R^3\|F\|_w,\qquad
                         \|Uu\|_w\le C_w\|u\|,\\
    (T^q)^k F= U S^k JF + E_k F,\\
    \|E_k F\|_w\le C_w R^{C_w}B^{-d_9^* k}\|F\|_w
                            +C_{w,N}d^N\|F\|_\infty ,
                   \qquad 0\le k\le A\mathscr L .
 \end{gathered}}                                                     \tag{1}
$$
$N$ 可任意固定。该结论沿用原来的实际通道，无须中央细字母未被读取。

先给出不截断的反向预测 $(\mathcal L\tau_v)^s=\mathcal L^s\tau_{(b^s-1)e}$。取 $c>0$ 充分小，$B_2(e,4c)$ 与每一枚终端字母的[实际信号支撑](../modulus/label.md#在真磁场上实现固定字母)都有正距。确实所有信号都严格在各自格胞内部，最靠近 $e$ 的两座格胞在 $e$ 处相接。并且每座母格只读取严格内支的子格，给定最细表后，全部终端母格都不使用这一球里的初始字母。后一句的余量可先按[固定更新的活动位](../interior/ladder.md#固定的正向更新)取小一些，仅看顶档的活动子格连同其整座子树。

在真场上对 $F$ 积掉私有数得 $\bar F$。用 $e$ 作为原点，按[实际磁态读数](../modulus/label.md#从一格字母读到全部有限能带)取
$$
 J_\lambda F=(4R)^\lambda\Pi_\lambda
         [\mathcal D_{1/(4R)}(\tau_{-e}\bar F)]\qquad(\lambda\le3).
$$
这里 $\tau_{-e}$ 是真场上的平移，$J$ 合并这些读数。对 $u\in E_\lambda$，取球心 $e$、半径 $c$ 的球面芽变量 $u_c$，令 $Uu=c^{-\lambda}E_Q[u_c\mid Y_\Lambda]$。有限带每个向量有[全部有限矩](../modulus/hole.md#固定小球中的精确代表)，用一对共轭指数即得 (1) 的首行。

当 $4R/b^s<c/2$，缩到终端单位的 $F$ 在该球里，与所有终端字母没有共用的初始私有数。故先投到半径 $c$ 的球面芽，再给定终端表。取 $s=m_0 k$，保留的有限能项恰为 $US^k JF$。其余在 $w$ 阶至多
$$
                       C_w (4R/(c b^s))^{d_9^*}\|F\|_w .
$$
在 $w\ge2$ 时用[球面实矩传播](../weakform/digit.md#实段的空格)，减去直到三的全部有限带后，剩余二阶谱半径严格小于 $b^{-d_9^*}$。在 $1<w<2$ 时以对偶指数应用同一式，因为同心传播在二阶自伴，有限带投影在两阶均有界。整步之间的比例有界。较小时刻 $4R/b^s\ge c/2$ 直接用条件收缩，放大 $R$ 的固定幂即可。

最后补回每一步的截断。送一次后支撑只触及半径 $R/b+O(1)$ 内的粗格胞。由[完整厚带](../relative/bandcut.md#约定与上界)及条件期望收缩，逐步望远镜的误差在 $w$ 阶至多 $C_w s e^{-c_w R}\|F\|_\infty$。以此得到 (1)。这里把一枚输入的末端投影保留，所需的只是 $U$ 在 $\Lambda$ 上的版本。特别无需 $JU$ 恰为恒等。

## 实际步和一次项

在单档 $C^q$ 的同一局部细粗联合实验中，记 $A=\tau_vF$，$D$ 为 $Y^1_\Lambda$ 所在的全部细格胞并。对
$$
       Z_D=\frac{d(D_z|_D)}{dq_D}
$$
截幅到 $[-d^{-1},d^{-1}]$ 得 $\widetilde Z_D$，置
$$
             \dot C F=E_q[(A-C^q F)\widetilde Z_D\mid Y^1_\Lambda].
$$
用 $m_0$ 个 $C^q$ 的乘积法则定义 $\dot T$。点表示沿 $z$ 的一次式，不表示实际时间导数。记 $\Delta T_j=T_j^p-T^q$。下文 $P$ 表 $\mathscr L$ 的固定正系数多项式，允许逐处放大。对预定有限个 $w>1$，任意固定 $C_1,N$ 和 $\|F\|_\infty\le d^{-C_1}$，有某个 $\theta>0$ 使
$$
 \begin{aligned}
      \|\Delta T_j F\|_w&\le P d^\theta\|F\|_w+O(d^N),\\
      \|\dot T F\|_w&\le P d\|F\|_{2w} .
 \end{aligned}                                                       \tag{2}
$$
若 $\|F\|_u\le P$ 对所需各个固定高阶 $u$ 成立，则对某个 $r>1,\epsilon>0$，
$$
 \boxed{\quad \|(\Delta T_j-\dot T)F\|_r\le P d^{1+\epsilon} .\quad}  \tag{3}
$$
$r,\epsilon,\theta$ 可以先固定，再选择 (1) 中的 $A$ 和模界中的 $C_1$ 及所要的 $N$。

事实上[单处条件核 (3)、(5)–(6)](word.md#单处的条件核)的证明只用细、粗测试都在半宽为固定对数幂的盒内，[相对精度](../precision/ratio.md)和[得分各阶矩](../precision/tangent.md#在每个对数盒内取回原矩)在此仍够用。去掉单腿的 $b^h$ 即得单档结论。有限档乘积用一次望远镜，含两枚 $\Delta C$ 的项先取右边一枚在 $r$ 阶为 $O(Pd)$，其左余下的第一次差再用 $r$ 阶的第一行吸收 $d^\theta$。中间各个实际算子在 $r$ 阶用第一行及条件收缩。上确界只用条件收缩和 $\|\dot C\|_{\infty\to\infty}\le 2d^{-1}$，可先留大于一切所需固定次数的 $N$。这给出 (2)–(3)。
