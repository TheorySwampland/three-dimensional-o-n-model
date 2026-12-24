# 易平面图上逐点撤去一枚记录

**研究推导，待复核。** 取三维偶周期立方图，$N\ge4$，最近邻作用 $\beta>0$ 固定，体积 $V$，共同单点项为
$$
    hX+s(X^2+W^2),\qquad 0<h\le1,\quad 0\le s\le1 .
$$
$X,W$ 为平面两轴，$Y$ 是平面外任一根轴。记真实概率为 $\mu$，$M=\mu X_i$。本页证明
$$
    \boxed{\qquad
        \frac hV\operatorname{Var}_\mu\sum_i Y_i^2
                \le C h^{1/4} M^{-1/4}+o_V(1)
                   \qquad(h\le M^{14}).
    \qquad}                                                         \tag{1}
$$
$h$ 在正紧区间内时，余项一致趋零。和只在各向同性图上作[共同转动](../anisotropy/modulus.md)的办法不同，末步不必转动 $Y$ 和 $W$，即使 $s>0$ 仍然成立。代价是出现 $X_iY_i$ 的后验均值，这一项可用[交叉谐波的梯度与二点](product.md#后验的交叉项)处理。

## 带质量的记录算子

先在固定非空 $S$ 上取 $U_i=Y_i+\xi_i$，噪声为独立标准实高斯。条件于记录取尖括号。用[一对额外标签](../anisotropy/virtual.md#条件图和一对标签)的记号，$a>0$，在 $S$ 上 $a_i\ge t>0$，
$$
 \begin{aligned}
     K_{ij}&=\langle W_iW_j\rangle,\qquad b_i=(Ka)_i,\\
     M_{ij}^a&=\langle Z_i W_j Z_a W_a\rangle,\qquad
     H_{ij}^a=\langle Z_i W_i W_j Z_a\rangle .
 \end{aligned}
$$
$Z$ 是一对路径标签，始终不为真空圈增加维数。真实作用中的二次项可写成常数减 $s$ 乘全部平面外坐标的平方和。故不涉及标签或 $W$，给定全部平面外投影后仍是原条件 XY。于是[标签的式 (1)、(2)、(4)](../anisotropy/virtual.md#条件图和一对标签)不变。特别以 $m_i=\langle X_i\rangle$ 记后验，$a\ge h\mathbf1$ 时
$$
             m_i=h\sum_j K_{ij}\le b_i,\qquad
             M_{ii}^a\ge M_{ii}^{h\mathbf1}\ge m_i^4 .
                                                                    \tag{2}
$$
末步见[条件圆周谐波的下界](../anisotropy/modulus.md#有限体积的目标)。

取记录的密度 $\rho$，对紧支光滑 $\psi(U)$ 记 $w_i=\partial_{U_i}\psi$，$S$ 外取零，置
$$
           L\psi=-\rho^{-1}\sum_{i\in S}\partial_{U_i}(\rho b_i w_i).
$$
有两项估计
$$
   \boxed{\quad
    C\mathbb E(L\psi)^2\ \ge\
          \mathbb E\sum_{i\in S}
                   [ M_{ii}^a(\partial_i w_i)^2+t b_i w_i^2].
           \quad}                                                  \tag{3}
$$

第一项由[部分记录的二阶导数](../anisotropy/virtual.md#从完整表到部分表)。说明二次势改变的所有项。该文完整 $Y$ 表下的分部中，把 $g_i$ 改为 $g_i-2sY_i w_i$，平方公式除相同替换外增加 $2s\sum_i\bar M^a_{ii} w_i^2$，来自显式 $Y_i$ 的导数。部分记录后用到的实场比较仍成立，因为惩罚矩阵非负，$W$ 轴在零变角处仍未受场。其记录变角试验的一次项正好给改过的 $g$，二次导数 $C$ 增加 $-2s\sum_i w_i^2(W_i^2-Y_i^2)$。乘以 $(W_a^2-Z_a^2)/2$ 后只有 $W_i^2$ 项保留，贡献 $-2s\sum_i\bar M_{ii}^a w_i^2$，正好与完整平方公式新增项抵消。其余未读出的分量势在转动中不动。因此仍有
$\mathbb E(L\psi)^2\ge\mathbb E\sum_{ij}M_{ij}^a(\partial_jw_i)^2$。

质量项用另一办法取得。对完整 $Y$ 表，记其系数为 $\bar b_i,\bar M_{ij}^a$。完整平方公式中的 $\bar b\bar b^{\mathsf T}-\bar M^a\succeq0$，新增项也非负。因此像稠密及 Cauchy 给
$$
       \operatorname{Var}_\mu g(Y)
                    \le\mathbb E\sum_i(\bar b_i/a_i)(\partial_i g)^2 .
$$
这里只用严格正的 $a$。完整表的像稠密同[原有限球面上的证明](sparse.md#撤去辅助小场)，系数 $\bar b_i/(1-Y_i^2)$ 光滑且有正下界。对 $g(Y)=\psi(Y_S+\xi)$ 在固定噪声下应用，再估计噪声中 $\mu g$ 的方差。由高斯 Poincaré，其至多为
$$
     \sum_{i\in S}\mathbb E_\xi(\mu w_i)^2
            \le \sum_{i\in S} (\mu \bar b_i^{-1})
                                     \mathbb E[\bar b_i w_i^2].
$$
有 $\bar b_i\ge c a_i(1-Y_i^2)$，因为给定全部 $Y$ 和除 $i$ 外的全部自旋后，$i$ 的球面条件权与其先验一致可比。由 $N\ge4$，$\mu(1-Y_i^2)^{-1}\le C$。故
$$
       \operatorname{Var}\psi\le C t^{-1}\mathbb E\sum_{i\in S} b_i w_i^2
                   = C t^{-1}\mathbb E(\psi L\psi).
$$
用 Cauchy，得到 (3) 的质量项，左端固定倍数取足够大即可。$L$ 在紧支光滑函数上的像于零均值空间稠密，见[有噪声时的椭圆方程](../anisotropy/virtual.md#加入独立高斯噪声)。

## 固定其余记录

以下只对本节给定的 $i\in S$ 去掉 $U_i$，其余记录记作 $\mathcal U_i$，上标 $-$ 表示用这批记录计算条件量，辅助源 $a$ 保留不动。定义
$$
     d_i^-=\mathbb E[Y_i W_i W_a\mid\mathcal U_i] .
$$
则
$$
 \boxed{\quad
  \operatorname{Var}\sum_{i\in S}Y_i^2
       \le C\sum_{i\in S}\mathbb E\left[
         \frac{(b_i^-)^2}{(M_{ii}^a)^-}+
                         \frac{(d_i^-)^2}{t b_i^-}\right].
       \quad}                                                        \tag{4}
$$
先换成 $F=\sum_{i\in S} U_i^2$，其方差不减，因为给定自旋的期望只多常数。由定义，
$$
             \tfrac12\mathbb E(F L\psi)=\mathbb E\sum_i U_i b_i w_i .
$$
给定 $\mathcal U_i$ 后，$U_i$ 有一维密度 $q(u)$，设
$$
      \bar w_i=(b_i^-)^{-1}\int w_i(u)b_i(u)q(u)\,du .
$$
此时 $\int u b_i(u) q(u)\,du=d_i^-$，因新增噪声均值为零，而 $b_i$ 是 $W_i W_a$ 的条件均值。因此常数 $\bar w_i$ 部分用第二项与 (3) 的质量估计，具体地
$$
       |d_i^-\bar w_i|\le
         \sqrt{(d_i^-)^2/(t b_i^-)}
                         \left(\int t b_i w_i^2 q\,du\right)^{1/2}.
$$

其余部分有
$$
     \left|\int u b_i(w_i-\bar w_i)q\,du\right|^2
             \le C\frac{(b_i^-)^2}{(M_{ii}^a)^-}
                       \int M_{ii}^a |\partial_i w_i|^2 q\,du .
$$
事实上 $b_i q/b_i^-$ 和 $M_{ii}^a q/(M_{ii}^a)^-$ 都是均值参数落在 $[-1,1]$、方差为一的高斯混合。先给定平面外全部资料，两份圆周读数均非负，便能用作混合权。故第一份密度至多 $C e^{-u^2/2+|u|}$，第二份至少 $c e^{-u^2/2-|u|}$。在第一份协方差中将 $w_i$ 减去 $w_i(0)$，其差至多
$$
       |u|^{1/2} e^{u^2/4+|u|/2}
                 \left(\int |\partial_i w_i|^2 e^{-u^2/2-|u|}\,du\right)^{1/2} .
$$
按第一份密度积分，允许再乘 $1+|u|$。这给出所需估计。最后按所有点及记录用 Cauchy、(3) 和像稠密即得 (4)。

## 稀疏抽样

选小 $h$，$M\ge h^{1/14}$，置
$$
        t=h^{1/4}M^{7/4},\quad p=h/t=h^{3/4}M^{-7/4},\qquad
        r=(p/M^2)^{1/3}=h^{1/4}M^{-5/4}.
$$
特别 $p\le1/2$，$r\le M^2$，$t\le M$。对密度 $p$ 的独立点集 $S$ 用 $a=h\mathbf1+t\mathbf1_S$。在 (4) 两端乘 $h/(V p^2)$ 并对 $S$ 平均。左边由方差凸性至少为 (1) 左边。右边按平移对称只需看一个 $i$，现令 $S$ 为在 $i$ 以外独立抽样所得的集合，仍置
$$
                  a=h\mathbf1+t\mathbf1_{S\cup\{i\}} .
$$
尖括号只给定 $U_S$，省去原上标 $-$，$d_i=\langle Y_i W_i W_a\rangle$。于是有
$$
       \frac hV\operatorname{Var}\sum_iY_i^2\le
                 C\mathbb E\left[t\frac{b_i^2}{M_{ii}^a}
                                      +\frac{d_i^2}{b_i}\right].    \tag{5}
$$
除 (2) 外，因 $i$ 未读，还有
$$
                 M_{ii}^a\ge c\,t b_i,\qquad |d_i|\le b_i .
$$
第一式用 $M_{ii}^a\ge t H_{ii}^a$ 和[强制加入点的局部下界](../anisotropy/modulus.md#对角的单点费用)。该下界的证明在这里原样成立，所加二次项在未读点的振幅有界，给定平面外坐标后圆周图不变。第二式直接在该条件角图上用 $W$ 符号非负二点。

令 $\widehat q_i=\langle X_i Y_i\rangle$，有
$$
       \mathbb E\big[(b_i-2m_i)^2+(d_i-2\widehat q_i)^2\big]
                                  \le C(tM+t^2).                    \tag{6}
$$
事实上先给定所有平面外坐标，条件圆周下的核、磁化记为 $K^\circ,m^\circ$。给定这张图时，随机抽样独立于图。故
$$
   (K^\circ a)_i-2m_i^\circ
       =t\sum_{k\ne i}(\mathbf1_{k\in S}-p)K^\circ_{ik}
                                      +(t-h)K^\circ_{ii} .
$$
右侧条件二阶矩至多 $t^2p\sum_k(K^\circ_{ik})^2+t^2
\le t m_i^\circ+t^2$。再乘 $Y_i$ 时也成立。给定稀疏记录用条件 Jensen 即为 (6)。

## 只需另一个轴的交叉谐波

在 $m_i\ge M/2$ 上，第一项使用 (2)、(6)，期望至多
$$
       C t\left[M^{-2}+(tM+t^2)M^{-4}\right]\le C t/M^2 .
$$
第二项用 $b_i\ge m_i$、(6) 及[交叉谐波的后验界 (2)](product.md#后验的交叉项)。因 $i$ 不在抽样集，多付的比例不超过二。合计这项至多
$$
             C\left[t+\frac{p/r^2+M^2r+r^2}{M}\right]+o_V(1)
                       \le C(t+M r)+o_V(1).
$$
这里列出的两项中 $t/M^2=M r=(h/M)^{1/4}$。

在 $E_i=\{m_i<M/2\}$ 上，(5) 的两项都至多 $C b_i$。按 (6) 和 $2\sqrt{tM\Pr(E_i)}\le t+M\Pr(E_i)$，只须支付
$$
                      C[t+M\Pr(E_i)] .
$$
由[后验均值的尾界 (1)](../anisotropy/posterior.md#条件均值的短程和长程部分)，
$$
                \Pr(E_i)\le C p M^{-6}\log^2(2/p)+o_V(1).
$$
其证明只用 $X$ 的梯度高斯支配、零频方差 $\le VM/h$ 以及记录的互信息 $O(pV)$，均已在[酉伸缩及后验估计](dilate.md#后验均值)验证。故这里多付的 $pM^{-5}\log^2(2/p)$ 除以 $(h/M)^{1/4}$ 至多为
$$
             C(h/M^{13})^{1/2}\log^2(2/h)
                       \le C h^{1/28}\log^2(2/h)\le C' .
$$
这就得到 (1)。对 $h$ 离零的区间也可直接用[真实场投影方差](../../../ising-to-o-n/work/uniform-phase-diagram/center/ghost.md#有实际场的单符号投影)，以 $X$ 为隐轴，所有平面外的平方惩罚保持单点凹性，放大常数即可。

本页未在 $N=3$ 取得相同结论，原因是质量估计的一次负矩在单点先验下恰好发散。
