# 逐格全白报告的共同平移得分按格距幂次消失

**原格定理，研究推导待复核。** 三维 $\beta_\chi$ 零场自由 XY 假设 W，沿用[原格白报告](lattice.md)的单位和假设。$Y=B X+W$ 可用任意有限秩实线性 $B$，算子范数至多 $U\ge2$，支撑直径至多 $UR$。$\nabla_{R,a}$ 为乘 $R$ 的中心格差。在全部输入同时换为 $X+t\nabla_{R,a}X$ 时，实际得分为
$$
      S_a(Y)=E[\langle W,B\nabla_{R,a}X\rangle\mid Y] .
$$
有一个只依赖全格磁律的固定 $\beta>0$，对所有固定 $p<\infty$，
$$
    \boxed{\qquad
               \|S_a(Y)\|_p\le C_p U^{b_p} R^{-\beta}.
      \qquad}                                                        \tag{1}
$$
不要求标准柱曲率或单盒恢复，也不假设 W 有任何收敛速度。下文先证明全盒任意光滑速度的得分可由远少于原格点数的平滑报告恢复，再对平移用**真整数步**的分布不变性。

## 光滑分块

令 $2\le L\le R^{1/10}$，$l=\lfloor R/L\rfloor$。取由边长 $l$ 格块组成的盒 $D$，包住原来所有报告点，直径仍为 $O(UR)$。取更大的同类盒 $D'$，每面加宽至少 $2R$。先在 $D$ 上用完整强度 $Y=U X+W$。在 $D'$ 上另取 $Z=2U X+N$，按
$$
                    Y= Z|_D/2+\sqrt3\,\xi/2
$$
实现同一报告，$\xi$ 是新的独立标准高斯。各格块、各色只保留一个正交单位向量。它由一枚格窗归一得到，在块边留宽 $c l/L$ 的过渡层，内部为一，向外平滑降至零，支在块内。具体可在各轴用一份固定光滑截断，向内距离至少 $l/(4L)$ 时为一，至多 $l/(8L)$ 时为零，相乘后格点取样。取足够大 $R$，任意固定 $j$ 次的物理格差的二阶测试范数至多 $C_j L^{2j}$。以 $P$ 表这些单位向量的正交投影，$Q=1-P$，在 $D,D'$ 上同记，限制到 $D$ 与投影对易。

考虑任一观测 $Y'$，读数矩阵范数至多 $4U$、支在 $D'$，用 $M'$ 表相应条件期望。由[单根与两根 (1)](../entropy/long.md#结论)，对某个 $\alpha>0$ 和任意固定 $p\ge2$，
$$
 \begin{split}
   \|\,\|Q M' X\|_{\mathcal H}\,\|_p
       &\le C_p U^b L^{-\alpha},\\
   \sup_{i\in D'}\|\,\|Q_z\operatorname{Cov}(X_i,X_z\mid Y')
                          \|_{\mathcal H(z)}\,\|_p
       &\le C_p U^b L^{-\alpha}.
 \end{split}                                                         \tag{2}
$$
第一式按[点预测 (3)](lattice.md#原格消矩层)在每块取中心值乘截断作为近似，平方费用来自块内位移和至多 $C/L$ 的边层体积分数。第二式取 $q<q'<3/2$ 和 $0<\alpha<3/2-q'$。当 $1+|i-z|\le C l$，用[两根扣除 (3)](lattice.md#原格消矩层)知协方差至多 $C U^b((1+|i-z|)/R)^{-q'}$ 于 $L^p$ 中，直接用零近似，得 $O(U^b L^{-3/2+q'})$。其余各块按 $d=\min(R,|i-z|)$ 的二进档，先对 $d<R$ 计算。在块内将 $z$ 换成中心，所引两根位移估计给误差至多
$$
                   C(U+1+\log(R/d))^b
                           (R/d)^{q'}(l/d)^\alpha .
$$
乘积均值项同样满足此界。截断处用无位移界，多在空间二阶根中付 $C L^{-1/2}$。该档的空间体积至多 $C(d/R)^3$，因 $\alpha+q'<3/2$，各档可和。$d=R$ 时只另付总域体积幂。两根相距大于 $R$ 的情形可把所引估计的参考半径换成 $C U R$，用正规变化付 $U$ 的幂。这证明 (2)。同一论证也给
$$
                     \sup_{i\in D'}\|Q_z C_R(i-z)\|_{\mathcal H(z)}
                              \le C U^b L^{-\alpha}.                 \tag{3}
$$

## 强表上的预测差

先给 $P Z$，再把 $Q Z$ 的精度时刻从零读至一。按[高斯创新](local.md#在半径-s-内增加真实报告)，每一时刻预测 $X_i$ 的鞅系数就是 (2) 第二式的投影协方差乘 $2U$。由平方函数界，
$$
            \sup_{i\in D'}\|(1-E[\cdot\mid PZ])E[X_i\mid Z]\|_p
                                   \le C_p U^b L^{-\alpha}.
$$
对 $r^Z=m^Z-2U C n^Z$ 也有此界。确实 $Q n^Z$ 用 (3) 及白噪声条件投影。余下的 $P n^Z=P Z-2U P m^Z$ 在给定 $P Z$ 后只需控制预测均值的变化，$C$ 的各行有至多 $U$ 固定幂的二阶范数。

在 $D$ 上取整数 $k=\lfloor R L^{-\alpha/2}\rfloor$。由[原格一阶余项 (1)](lattice.md#结论)，将 $\nabla_{R,a}r_i^Z$ 换成 $k$ 格步的前差商只付 $C_p U^b L^{-\alpha/4}$。后者再给 $PZ$ 作条件平均，损失至多 $C_pU^b L^{-\alpha/2}$。故每点有
$$
        \|(1-E[\cdot\mid P Z])\nabla_{R,a} r_i^Z\|_p
                               \le C_p U^b L^{-\alpha/4}.           \tag{4}
$$

取 $\mathcal D=v\cdot\nabla_R+c$，其中 $\|v\|_\infty,\|c\|_\infty$ 以及按物理距离计算的两者 Lipschitz 常数均至多 $U$。在 $D$ 上令
$$
       J=\tfrac12(\mathcal D C+(\mathcal D C)^*),\qquad
       T=\mathcal D r^Z+2U J n^Z .
$$
这里 $J n^Z$ 只读 $D$ 的噪声预测。用[该核末式](lattice.md#同一强报告上的得分)和分离格差界，按 (3) 的证明有
$$
                   \|J Q\|_{\rm HS}=\|Q J\|_{\rm HS}
                                       \le C U^b L^{-\alpha}.
$$
具体在距离 $d$ 档上核大小仍为 $C U^b(R/d)^{q'}$，每枚块内位移多付 $C l/d$，近档直接积分。因 $n^Z=Z-2U m^Z$，与上段同理，$E[\cdot\mid PZ]$ 对 $J n^Z$ 的损失至多为 $C_p U^b L^{-\alpha}$。对 $\mathcal D r^Z$ 本身作空间投影只付 $C_p U^b L^{-1/2}$，用 (1) 的格差连续性和边层比例。于是
$$
         \|\,\|T-P E[T\mid P Z]\|_{\mathcal H(D)}\,\|_p
                               \le C_p U^b L^{-\alpha/4} .           \tag{5}
$$

## 从强表换回实际报告

对 $\Lambda$ 取下列真实联合律相对于积律的密度，
$$
           \mathcal L(P Z,P\xi,QY)
                \quad\text{相对于}\quad
                    \mathcal L(P Z,P\xi)\otimes\gamma_Q ,
$$
$\gamma_Q$ 为 $Q$ 部分的标准高斯。记 $\Lambda_0$ 为换成 $(PY,QY)$ 与 $\mathcal L(PY)\otimes\gamma_Q$ 时的密度。在真实联合律下，对每个 $p\ge2$ 有
$$
      \|\log\Lambda\|_p+\|\log\Lambda_0\|_p
                                  \le C_p U^b L^{-\alpha}.           \tag{6}
$$
事实上，$QY$ 是 $U Q X|_D$ 加上独立于 $PZ,X,P\xi$ 的标准高斯。先给 $(P Z,P\xi)$ 或 $P Y$，再沿精度时间读 $Q Y$。令 $u_t$ 为当前对 $U Q X|_D$ 的预测，$I_t$ 为相应创新。两个密度的对数分别有
$$
                 \int_0^1 u_t\cdot dI_t
                               +\tfrac12\int_0^1 |u_t|^2dt
$$
的表示。这在每个有限维上由高斯平移的密度鞅取对数即得，亦见[真实熵导数](../isolation/localmean.md#全部外部都可以保留)。按 (2) 第一式和平方函数界即有 (6)，先给 $(PZ,P\xi)$ 时 $P\xi$ 可独立删去。

写 $S$ 为全 $Y$ 上的得分。按[得分恒等式 (6)](lattice.md#同一强报告上的得分)及 (5)，可在 $L^p$ 误差 $C_p U^b L^{-\alpha/4}$ 下换成
$$
          E[H\mid Y],\qquad H=
                (2U/\sqrt3)\langle P\xi,E[T\mid P Z]\rangle .
$$
$H,PY$ 均为 $(PZ,P\xi)$ 的函数，$H$ 各固定阶范数至多为 $C_p U^b$。给定 $Y$ 后，$(PZ,P\xi)$ 的真实条件律相对于仅给定 $P Y$ 后的条件律有密度 $\Lambda/\Lambda_0$。这两律的总变差按事件概率差计，恰为
$$
       E[(1-\Lambda_0/\Lambda)_+\mid Y]
                       \le E[(\log\Lambda-\log\Lambda_0)_+\mid Y].
$$
其任意固定阶范数均有 (6) 的上界。对两律差用 Cauchy，得到
$$
         \|E[H\mid Y]-E[H\mid PY]\|_p\le C_p U^b L^{-\alpha/2}.
$$
这里只用两份条件二阶矩和总变差的平方根，故由 (5) 及条件收缩，有
$$
               \boxed{\quad\|S-E[S\mid P Y]\|_p
                              \le C_p U^b L^{-\alpha/4}.\quad}    \tag{7}
$$
这对所有所述速度和权成立，衰减指数与 $p$ 无关。

## 真整数平移

取 $v=e_a,c=0$。$E[S\mid PY]$ 恰是投影实验的得分。写
$$
          \Theta=U P X,\qquad
          d_\pm=U P(X_{\cdot\pm e_a})-\Theta,\qquad H_0=PY-\Theta .
$$
由**原格平移不变**，两个端点的输出密度都与原来完全相同。用独立标准高斯 $H_0$ 的平移公式，
$$
      E[\exp(H_0\cdot d_\pm-|d_\pm|^2/2)\mid P Y]=1 .
$$
因此 $E[H_0\cdot d_\pm\mid P Y]\le E[|d_\pm|^2\mid P Y]/2$。分别对两个方向取这个单侧上界，另一侧用两项之和，得
$$
 \begin{aligned}
     |E[S\mid PY]|
        &=\tfrac R2\big|E[H_0\cdot(d_+-d_-)\mid PY]\big|\\
        &\le \tfrac R2 E\left[|d_+|^2+|d_-|^2
                          +|H_0\cdot(d_++d_-)|\,\middle|\,PY\right].
 \end{aligned}
$$
每枚保留单位窗的一、二阶物理格差的二阶测试范数至多 $C L^2,C L^4$。$C$ 作为协方差算子的范数至多 $C' U^b$，其逐项绝对核也有同一上界。由 Wick 及共 $O(U^3 L^3)$ 枚窗，得
$$
       \|\,|d_\pm|\,\|_{2p}\le C_p U^b L^{7/2}/R,\qquad
       \|\,|d_++d_-|\,\|_{p}\le C_p U^b L^{11/2}/R^2 .
$$
$H_0$ 与两个位移都独立，故上面得分的 $p$ 阶范数至多 $C_p U^b L^7/R$。取 $L=\lfloor R^{1/10}\rfloor$，结合 (7) 即得 (1)。对一般 $B$，从全盒强度 $U$ 的表按固定高斯通道压缩，得分再作条件平均，仍有相同上界。
