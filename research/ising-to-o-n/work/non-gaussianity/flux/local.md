# 一张真面以外先读至多对数总能量的振幅

**研究推导，待复核。** 用[去三阶的熵](subtract.md)的三维最近邻零场球面、$N=3,4$、$\beta_*$ 的偶周期热力学极限、实心盒 $I$、$1<\rho<9/8$ 及记号。下面的一次、二次补偿只用初始协方差和三阶累积量。写补偿时使用没有给观察者的原始噪声，因而在一份较小报告上投影时可以直接去掉未报告的位置。所有上界不需 W。

## 一个投影检验

记 $n=R^3,\ b=b_R,\ Y_*=nb^2,\ Q_i=q_i/\sqrt{Y_*}$，
$Y_s=sQ+W_s$，其中 $W_s$ 为独立布朗噪声。用 $A,T$ 表 $Q$ 的协方差、三阶累积量，取
$$
     \mathcal R_s=Q-AW_s-
                     \tfrac12 T[W_s W_s^\top-sI].
$$
只看 $0\le s\le t$，$t<\infty$ 固定。按[熵的等式](subtract.md#熵的等式)记
$$
               F(s)=D_{\rm KL}\big(\mathcal L(Y_s)
                     \Vert\mathcal N(0,sI+s^2 A)\big)
                                  -s^3\|T\|_{\rm HS}^2/12 .
$$
在零处取零。则
$$
 \boxed{\qquad
       1+2F'(s)+C_t s^3
          \asymp_t 1+\mathbb E\left|
                      \mathbb E[\mathcal R_s\mid Y_s]\right|^2
            \qquad (0\le s\le t),
       \qquad}                                                      \tag{1}
$$
$C_t$ 固定充分大。用相同的 $\mathcal R$ 改为以下较小资料。

* 对每一枚 $i$，可先给一张整坐标面及远侧全部真自旋 $\mathcal H_i$，距 $i$ 至少 $cR$，$c>0$ 固定。也可不给。位置、法向预定，允许随 $i,R$ 变化。
* 在根的同侧取 $B_i\subset I$，要求该表距上述切面也至少 $cR$。若不给面则没有这个限制。只要求 $|B_i|\le C Y_* \log(2R)$，可以含 $i$。给出 $Y_s$ 在 $B_i$ 的全部坐标。允许按 $\mathcal H_i$ 从预先给定的多项式多个候选表中选 $B_i$。
* 可另给 $B_i$ 外 $|j-i|_\infty\ge cR$ 处的全部原始噪声，只给噪声本身。特别真面远侧的真实报告也可使用。

令 $\mathcal G_i$ 为这些资料。则
$$
 \boxed{\qquad
             \sum_{i\in I}\mathbb E\left|
                   \mathbb E[(\mathcal R_s)_i\mid\mathcal G_i]\right|^2
                        \le C_t .
       \qquad}                                                      \tag{2}
$$
若只给 $B_i$ 内的报告并且 $B_i$ 限在以 $i$ 为中心的一座 $o(R)$ 盒内，不给真面和另外噪声，(2) 左侧趋零。$B_i$ 可随 $i$ 完全改变，并不要求用一份公共粗格。

对比 (1)、(2)，若磁亏损趋零，全报告获得的投影平方积分须发散。此发散不能由上述各自的一份单侧资料及预知短程报告提供。这里没有控制对多份单侧资料**联合**作的预测。

## 对全报告投影

沿用[二次预测](subtract.md#二次预测的导数)的 $D_s=(I+sA)^{-1},H_s=AD_s,Z_s=D_sY_s,m_s,r_s,p_s,u_s$，最后一个为 $m_s-H_s Y_s-p_s$。省略时间下标。写 $X=Q-H Y$，则 $W=Z-sX$，$X,Z$ 不相关。直接有
$$
          \mathbb E[Q-AW\mid Y]=(I+sA)r .
$$
在二次项中把 $WW^\top-sI$ 换为 $ZZ^\top-sD$，乘 $T$ 后二阶范数误差至多 $C_t$。确实混合项 $T[Z,X]$ 的二次矩按[残差的零收缩](subtract.md#二次预测的导数)只付 $s\operatorname{tr}(LA)$ 和四阶累积量项。$T[XX^\top-\mathbb E XX^\top]$ 的跨因子收缩按一份 $A$ 和另一份有界算子付费，四阶累积量仍以 $\|L\|_{\rm HS}\|\operatorname{cum}_4 Q\|_{\rm HS}$ 控制，$L_{ij}=\operatorname{tr}(T_i T_j)$。因此
$$
                \mathbb E[\mathcal R_s\mid Y_s]
                              =(I+sA)u_s+O_{L^2}(1).
$$
算子 $I+sA$ 的本征值在 $[1,C_t]$。由该文 (4) 即得 (1)。

## 小表的全部固定矩

以下先固定根及候选表 $B=B_i$，记 $m=|B|,\ \Pi=\mathbb E[\cdot\mid\mathcal H_i]$。取 $\rho<\gamma<9/8,\ \zeta=1-2\gamma/3$，记 $d(x,y)=1+|x-y|_\infty$。对任意 $x$，
$$
     \frac1n\sum_{y\in B}\left(\frac R{d(x,y)}\right)^{2\gamma}
                         \lesssim (m/n)^\zeta .
$$
用半径 $\max(1,m^{1/3})$ 内外分开求和即可。红外上界和 $b_R\lesssim g_R$ 给 $m/n\lesssim R^{-2}\log(2R)$，见[普通上界](../returnpath/pair.md#两个尺度的比较)。

令 $P_{k,B}=\Pi Q_B^{\otimes k}$，$P_{0,B}=1$。存在只依赖 $\gamma$ 的 $\omega>0$，对任意固定 $k\ge1$ 和固定 $p<\infty$，
$$
       \boxed{\qquad
            \left\|\|P_{k,B}\|_{\rm HS}\right\|_p
                              \lesssim_{k,p} R^{-\omega k} .
          \qquad}                                                   \tag{3}
$$
先在二阶空间作证。将 $Q_B^{\otimes k}$ 展成一份按原图排序的 Appell 张量与若干份确定累积量的张量积。对正阶 $\ell$ 的 Appell 表，按[单面逐表界 (3)](../cascade/appell.md#一张镜面只留下跨面的块)，其预测的平方和至多
$$
                C_\ell (m/n)\,(m/n)^{(\ell-1)\zeta}.
$$
最短距离的小损失可在 $\gamma-\rho$ 中吸收。对 $\ell\ge2$ 的确定累积量，按[生成树](../cascade/tree.md#模型和结论)把直径那一条额外的平方费用上控成 $R^{2\gamma}$，得
$$
          \|\operatorname{cum}_\ell Q_B\|_{\rm HS}^2
                       \lesssim_\ell m R^{2\gamma-3}
                                             (m/n)^{(\ell-1)\zeta}.
$$
这里右端的 $m R^{2\gamma-3}$ 等于 $(m/n)R^{2\gamma}$。最不利的 $\ell=2$ 时，$2\gamma-2-2\zeta<0$，较大 $\ell$ 每步再省一个固定幂。选 $\omega$ 足够小，张量积逐项满足 (3)。

给定真面，令 $\widetilde Q$ 为独立复制，则
$$
       \|P_{k,B}\|_{\rm HS}^2
                 =\Pi[(Q_B^\top\widetilde Q_B)^k].
$$
对固定偶数 $p\ge2$，条件 Jensen 使左侧的 $p$ 次方在期望下至多为 $\mathbb E\|P_{kp,B}\|_{\rm HS}^2$。用二阶结论即可完成 (3)。

## 似然的高阶尾与小分母

记 $\gamma_s=\mathcal N(0,sI_B)$，$s>0$，$L_B=d\mathcal L(Y_{s,B}\mid\mathcal H_i)/d\gamma_s$。在 $y/\sqrt s$ 的 Hermite 基上，第 $k$ 阶的系数表为 $s^{k/2}P_{k,B}$，范数平方另除 $k!$。允许总能量
$$
            \|Q_B\|^2\le m/Y_*\le C\log(2R)=D_* .
$$
对任意固定偶数 $j$ 和 $k\ge j$，用刚才的条件复制有
$$
      \|P_{k,B}\|_{\rm HS}^2\le
                          D_*^{k-j}\|P_{j,B}\|_{\rm HS}^2 .
$$
因此对固定 $p\ge2$，超收缩后 $L_B$ 中 $k\ge j$ 的部分在 $\Pi$ 的边缘律乘 $\gamma_s$ 下的 $p$ 阶范数至多
$$
     C_{p,t,j} R^{-\omega j}
                  \sum_{k\ge j}\frac{[(p-1)tD_*]^{k/2}}{\sqrt{k!}}
                \le C'_{p,t,j} R^{-\omega j+C_{p,t}} .
$$
最后一步用 Cauchy 与 $2^{-k}$，$D_*$ 不小于一可通过放大常数做到。先固定 $p$ 再取 $j$ 足够大，由 (3) 对其余各阶求和，得到 $\|L_B-1\|_p\lesssim_{p,t} R^{-\omega}$。故按真实记录及真面联合律，$L_B<1/2$ 的概率比任意指定的 $R$ 的负幂还小，增大 $p$ 即可。这里在事件上 $L_B\le1/2$，由参考换成真实只减小积分。对多项式多份候选表可同时这样估计。

## 插入一枚根

暂不给额外噪声。给出 $B$ 报告后，$\mathcal R$ 中的补偿只保留所有噪声标签都在 $B$ 内的项。用 $G_i$ 表相对于 $\gamma_s$ 的有号密度，即 $L_B$ 乘给定真面及表内报告后对 $(\mathcal R_s)_i$ 的预测。其 $k$ 阶系数除去 $s^{k/2}$ 后，正是下式对 $z$ 的零点导数，
$$
       \Pi\left[
          \left(Q_i-\sum_{j\in B} A_{ij}z_j
                  -\tfrac12\sum_{j,l\in B}T_{ijl}z_j z_l\right)
                             e^{z^\top Q_B}\right].
                                                                    \tag{4}
$$
确实将报告标准化后，噪声的一次、二次 Hermite 量对报告源分部积分，给 $\sqrt s$ 及 $s$ 倍的相应单项式。根允许在表内。

对于任何固定阶，把 (4) 写作下式，只按形式幂级数计算。记 $M(z)=\mathbb E e^{z^\top Q_B}$，$A_{\rm pp}$ 为联合原图 Appell 生成函数，即含根的指数除以其原图均值，根源记作 $h$。则 (4) 等于
$$
       M(z)\left[
          \Pi\partial_h A_{\rm pp}(0,z)
          + \Pi A_{\rm pp}(0,z)\sum_{m\ge3}\frac1{m!}
              \operatorname{cum}_{m+1}Q[i,z,\ldots,z]\right].
                                                                    \tag{5}
$$
式中 $(0,z)$ 表根源为零。在第 $k$ 阶的张量积中，$\Pi\partial_h A_{\rm pp}$ 所占各项的二次矩按根与其余所有标签合计均有界，用[单面逐表界](../cascade/appell.md#一张镜面只留下跨面的块)在整盒求和。平面依根改变无碍，逐表界只要求固定间隙。另一类含根表的阶数至少为四，其**全盒**平方和也有界。确实给 $m+1$ 枚标号的最小生成树边长分档，最短的 $m-1$ 条边各付 $3-2\gamma$ 的体积净幂，最后一条付 $3-4\gamma$，总和 $3m-2(m+1)\gamma$ 在 $m\ge3$ 时严格正。若只保留直径 $o(R)$ 的表，上述确定累积量平方和还趋零。

其余因子中，$M$ 的固定阶系数是无条件的小表原始矩，$\Pi A_{\rm pp}$ 用 (3) 与确定累积量的展开即可。为给依真面所选的表使用这一步，可先删去事件
$\max_{B,k\le k_0}\|P_{k,B}\|_{\rm HS}>2$，
其中上限 $k_0$ 为任意预定的固定数。由 (3) 对多项式多张候选表仍只删去任意小幂概率。在剩下的真面资料上，这些次要因子的范数逐份有界。含根的预测 Appell 表不必对所有候选取和，用全部允许位置的平方和一次上盖即可。故 $G_i$ 的每个固定低阶部分的平方积分对 $i$ 求和有界。在没有真面且直径 $o(R)$ 时第一类预测 Appell 表恒为零，故此和趋零。

高阶部分可预先取一个固定偶数 $j$，仅在 $k\ge j+2$ 使用。直接对 (4) 求导，含 $Q_i$ 的第一项的系数张量平方范数至多
$$
            Y_*^{-1}D_*^{k-j}\|P_{j,B}\|_{\rm HS}^2 .
$$
这是在两份条件复制中对两枚根用确定上界。其余两项至多分别是 $k^2\|A_{i,\cdot}\|^2$ 或 $k^4\|T_{i,\cdot,\cdot}\|_{\rm HS}^2$ 乘 $\|P_{k-1,B}\|_{\rm HS}^2$ 或 $\|P_{k-2,B}\|_{\rm HS}^2$。行范数粗用 $R$ 的固定幂即可。由 (3) 及与似然同样的阶乘尾，取 $j$ 足够大，允许为选表和位置数再付任意预定的多项式后，这部分总二次矩仍趋零。现在将低阶截止取为 $k_0=j+1$。

在 $L_B\ge1/2$ 时有号密度的二次积分至多多付二倍就给出真实预测二次矩。已删去的小分母和坏真面事件用条件 Jensen 与四阶矩，原格的 $\mathcal R_i$ 只须有格距倒数的固定多项式上界。因而得到 (2) 的相应版本，$s=0$ 只用根的跨面预测。

最后多给表外的远处噪声。在 $Q_i$ 及全为表内标签的补偿中，所给噪声独立，预测不变。其余补偿至少有一枚噪声在距根 $cR$ 以外。对这些项直接用原始二次矩开销，$A$ 的远对平方和、$T$ 中有一枚远端的平方和均有界。后者由三角形中至少两条长边及 $2\gamma<3$ 即得。选表只依赖真面，故仍可先固定选表再在高斯噪声内取二次矩。这完成 (2)。
