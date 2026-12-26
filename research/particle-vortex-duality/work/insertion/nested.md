# 不同集中尺度的联合磁通率

**研究推导，待复核。** 将[通常密度](../current/transport.md#结论)和[联合高密度](crowd.md#结论)放到同一张真实点阵。不同尺度的荷可以彼此穿插，甚至共用宏观中心。要求所有微观点互离，局部集中尺度两两可分。以下成分数 $m$ 固定。

## 条件与结论

原格选数及逐点乘子同[任意位置点阵](offset-array.md)。取 $q=\sum_{j=0}^m q_j$，各份中性，全部位置物理互距至少 $\delta>0$，整数点荷 $b_p$ 有共同上界。令 $R_0=L,\ B_0=1,\ z_0=0$。对 $j\ge1$ 取
$$
   R_j\to\infty,\qquad R_j=o(L),\quad |z_j|\le C_0 L,\qquad
             a_{j,L}=B_j^2 R_j^3/L^3\longrightarrow a_j\in(0,\infty).
$$
故 $B_j\to\infty$。两份较小尺度要求
$$
        R_i/R_j+R_j/R_i+
                  |z_i-z_j|/\max(R_i,R_j)\longrightarrow\infty
                        \quad(1\le i<j\le m).                    \tag{1}
$$
各份 $q_j$ 支在 $z_j+R_j D$，$D$ 为固定紧盒，满足
$$
 \begin{aligned}
     \sum_{p\in j,\ |x_p-x|\le r}|b_p|&\le C_0 B_j(1+r^2),\\
     (B_jR_j^2)^{-1}\sum_{p\in j}b_p\delta_{(x_p-z_j)/R_j}
                                     &\rightharpoonup f_j .
 \end{aligned}
$$
所有尺度、$N$ 同时趋于无穷，各格距先送周期。先去格距也可。写 $C=c_e^2$，$u_j=-\nabla(-\Delta)^{-1} f_j$。任意测试 $F_j$ 用各自的坐标，定义
$$
 \begin{aligned}
    S_j(F_j)&=B_j J_N\big(F_j((\,\cdot-z_j)/R_j)\big),\qquad
                        Y_j(F_j)=\frac{S_j(F_j)}{B_j^2 R_j^3},\\
    \Pi_0(F)&=\max_{\operatorname{div}v=f_0}
                      \{\langle F,v\rangle-\int A(t,v)\},\\
    \Pi_j(F)&=\langle F,u_j\rangle+
              C\|P_TF\|_2^2/2-\|u_j\|_2^2/(2C)\quad(j\ge1).
 \end{aligned}
$$
每个 $Y_j$ 都读**同一整张点表的同一份真面**，没有按微观点标号拆开随机场。则对实光滑紧支测试，
$$
     \boxed{\quad
       \lim L^{-3}\log\Xi_q[\exp(\textstyle\sum_{j=0}^m S_j(F_j))]
                                 =\Pi_0(F_0)+\sum_{j=1}^m a_j\Pi_j(F_j).
     \quad}                                                         \tag{2}
$$
在自身归一的概率下，$(Y_0,\ldots,Y_m)$ 在强缓增分布空间之积上有速度 $L^3$ 的好大偏差原理。在 $v_j\in L^2$、$\operatorname{div}v_j=f_j$ 全部成立时，率为
$$
            \boxed{\quad
                \int A(t,v_0)-D_t(f_0)
                         +\sum_{j=1}^m \frac{a_j}{2C}\|v_j-u_j\|_2^2 ,
                  \qquad D_t(f_0)=-\Pi_0(0).
                 \quad}                                            \tag{3}
$$
其它情形为无穷。特别 $\Gamma$ 极限中可能丢失的费用在这些表上恰是后 $m$ 个 $\|u_j\|_2^2$ 的加权和除以 $2C$。本页给体积主阶的可加性，不断言各尺度的有限涨落相互独立。

## 无交叉项的上界

$k_j\le C' B_jR_j^2$，故 $k=\sum_j k_j=O(L^2)$。在宏观 $L$ 上所有 $j\ge1$ 的归一总变差至多 $C\sqrt{R_j/L}$，确实趋零。取任意固定的 $\phi_j\in C_c^\infty$，把各 $F_j$ 换成 $H_j=F_j+\nabla\phi_j$。用 Ward，换回原测试时除以 $L^3$ 的修正为
$$
              \langle f_0,\phi_0\rangle
                +\sum_{j\ge1}a_j\langle f_j,\phi_j\rangle+o(1).
                                                                    \tag{4}
$$
给出所有异项的估计。可逐子列令任一对尺度可比或比趋零。尺度可比时，由 (1) 其有界窗与另一组点支撑最终互离。若 $R_i\ll R_j$，用大源读小点表，修正的绝对值至多
$$
      C' L^{-3} B_j R_j B_i R_i^2\le C''\sqrt{R_i/R_j}.
$$
用小源读大点表，利用大点表在小窗的局部增长界，至多 $C' L^{-3} B_i R_i B_j R_i^2\le C''(R_i/R_j)^{3/2}$。这也覆盖 $j=0$ 或 $i=0$ 的比较。

对 $\sum S_j(H_j)$，上界为
$$
                  \int G(t,H_0)+
                             \sum_{j\ge1} a_j C\|H_j\|_2^2/2.
                                                                    \tag{5}
$$
具体按[大读数少数胞的估计](excess.md#少数大读数和多数小读数)，以固定 $P$ 大胞铺格，把所有碰到 $j\ge1$ 测试支撑或任何荷点附近小球的胞单列。其总体积至多 $C_P(k+\sum_{j\ge1}R_j^3)=o(L^3)$。普通胞直接按 $H_0$ 计入 $G$。单列胞用小胞棋盘及 Maxwell 的正好二次系数。对先按 Hölder 分出的近点测试，半径 $r$ 固定很小，各点附近的测试模长上界的平方和至多
$$
              C'\left(k+\sum_{j\ge1}B_j^2 R_j^3\right)=O(L^3),
$$
因为全表的物理最小间距固定。故该页 (6) 的固定 $p'$ 费用归一后至多 $O(p' r)+o(1)$。可比尺度的测试无交叉积，不可比时用小窗体积，交叉项为 $O(L^{-3} B_i B_j R_i^3)=O((R_i/R_j)^{3/2})$。各份按真实线平均所得平方和与自身极限一致。按该页次序送 $P\to\infty$、$r\downarrow0$ 和 $p'\to\infty$，得到 (5)。最后分别优化 (4)–(5) 中各个势即得 (2) 上界。

这个上界对任意子族也成立。所去掉的尺度视为点表和源都零。若再同时把一份的点表和测试反号，相应的 $\Pi$ 值不变，因定向反演对称。

## 反号后合并

单独一份的等式由[通常密度公式](../current/transport.md#结论)、[移壁](offset-array.md)及[高密度公式 (2)](crowd.md#结论)给出。对两组互不共点的表和对应实源 $(p,S),(p',S')$，记 $\mathcal B(p,S)=\log\Xi_p[e^S]$。按[带源双副本 (3)](../gauge/duplicate.md#扇区与源)，
$$
    \mathcal B(p+p',S+S')\ge
          2\mathcal B(p,S)+2\mathcal B(p',S')-
                               \mathcal B(p-p',S-S').
$$
交叉的点乘子恰好相消。若两组的 (2) 已知，最后一项用上一节的上界，恰减去两组极限各一次。因此两组之和也有 (2)。归纳至全部尺度即可。此处不用把各层各方向的内部局部律拆成相互独立的极限。

## 由可微源返回全部磁通率

先说明[压强反推](exposed.md#一个几乎取等的实偏置)在给定非零散度时的调整。对第零份测度取任意目标 $v$，$\operatorname{div}v=f_0$ 且有限费率。由[有限费率目标](frost.md#有限费率目标)可先取有界紧支 $v$。给定有限测试、立方 $D'$、误差 $\eta$ 和可任意小的 $\tau$，仍取[可微斜率表 (3)](exposed.md#足够多的可微源)。用 $v$ 在宏观小立方上的均值选择分层，不把均值替换回真实场。只将选中的紧支旋度加到 $v$，即[给周期样本留下恒定区域](implant.md#给周期样本留下恒定区域)的第 1 步。记所得有界场为 $w$，则 $\operatorname{div}w=f_0$。令 $H$ 在分层多面体上等于对应 $H_\alpha$，外面零，$w_*=\nabla G(t,H)$。在各多面体上，$w-w_*$ 等于原 $v$ 减去所在小立方的均值，故可使 $\|w-w_*\|_1\le C\tau$，过渡体积也可任意小。因 $A$ 在固定球上 Lipschitz，
$$
 \begin{aligned}
    &0\le\int G(t,H)-\Pi_0(H)\le C\tau,\\
    &\int(H\cdot w_*-G(t,H))\le \int A(t,v)+\eta |D'|+\tau .
 \end{aligned}
$$
所有有限窗上 $(w_*-v,F)$ 也可任意小。因此原来的[单边导数上界 (5)](exposed.md#一个几乎取等的实偏置)及其后光滑逼近照用，换回概率时须再减去 $\Pi_0(0)$。

其它因子 $\Pi_j$ 处处可微，倾斜中心 $u_j+C P_T F_j$ 在各自可行空间稠密。按 (2) 同时倾斜，单方向指数 Markov 仍可逐个因子使用，故每一份的开集下界同时成立，撤回倾斜的费用相加，给 (3) 的柱开集下界。$\Pi_j$ 前的因子 $a_{j,L}\to a_j>0$ 可在各个差商中直接保留。闭集上界按 (2) 的凸共轭和指数紧性，因 (2) 对任何固定的有限方向表成立，且各方向的源系数在有限维紧集上一致收敛于极限压力所给的值，这是有限凸函数收敛的直接推论。

最后，对所有缩放单位盒内的局部 Fourier 测试，用[任意位置的上界 (1)](offset-array.md#随机平移一张棋盘)的证明，其中各点附近的测试模方要逐点加和，如上一节所用的 (6)。余处只用平方范数。因物理最小间距正，下标 $j$ 的一份平移测试只碰 $O(R_j^3)$ 个近点，故振幅乘 $s B_j$ 后上界为 $C' k\log(2+k)+C' s^2 B_j^2 R_j^3$，不读平移和频率。归一后由 (2) 的总质量得强分布指数紧性。紧集上的柱拓扑与强拓扑相同，完成证明。
