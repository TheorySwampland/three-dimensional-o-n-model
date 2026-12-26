# 两块事件上的分离小窗经验律

**研究推导，待复核。** 用[多窗截取](cut.md)的设定，固定有限 $N\ge4$，三维最近邻零场单位球面在偶周期磁化率端点 $\beta_*$ 的偶周期热力学极限。假设 W，取可积二荷纪录及主磁窗，在大周期逼近上按极点场抽完所有旧桥，再在实际余图 $a$ 上抽零场自旋。概率包括这两步。剂量 $t^2\tau$ 可在任意固定正紧区间随图选取。记
$$
                 A=A_2(\zeta,\delta_R),\qquad
                     \zeta>0,\quad\delta_R\to0 .
$$
分割可按全部旧桥选择。以下极限在与 $A$ 相交的概率下成立，无须假设 $\Pr(A)$ 趋于正数。

## 结论

在 $D$ 的一个内支格盒中取任意多个固定互异中心 $p_1,\ldots,p_n$，例如[主窗中心镜面](../harmonic/mirror.md#结论)上的点。取短距序列 $u\downarrow0$ 及 $c_u>0$ 使
$$
                   G(u x)/c_u\to G_*(x)>0
$$
在正距紧集及局部二次均值成立。于是 $c_u\to\infty$。对任意固定有限个实光滑紧支测试写 $w_j(x)=u^{-3}w((x-p_j)/u)$。写 $z=s^1+\mathrm i s^2$ 是余图上一张实际横向平面，$g=g_R,b=b_R$。每个中心记录所有这些窗的读数
$$
   \mathcal X_j=
   \left(
         \sum_i\frac{\omega_i w_j(i/R) z_i}{\sqrt{g c_u}},
          \quad
         \sum_i\frac{\omega_i w_j(i/R) z_i^2}{b c_u}
   \right)_{w},\qquad \omega_i=R^{-3}.
$$
其中格点坐标亦可按真实中心面选取，若与固定坐标只差有界格步，极限不变。令 $\mathcal Z_1,\mathcal Z_2$ 为独立圆复高斯场，各自协方差为 $G_*$，置
$$
 \mathcal X_*=
    \left(\mathcal Z_1(w),\
                \alpha\sum_{\ell=1}^2{:}\mathcal Z_\ell^2{:}(w)\right)_w .
$$
则对任一有界 Lipschitz 测试 $F$ 有
$$
 \boxed{\quad
    \limsup_{n\to\infty}\limsup_{u\downarrow0}\limsup_R
        \mathbb E\left[\mathbf1_A
          \left|\frac1n\sum_{j=1}^n F(\mathcal X_j)
                        -\mathbb E_{\rm G}F(\mathcal X_*)\right|\right]=0 .
   \quad}                                                         \tag{1}
$$
中心的选择可依赖 $n$，在取 $u$ 的极限时固定。各窗可以分处中心面正负两侧，亦可跨过该面。特别令 $\sqrt2\mathcal Z_\ell=Y_\ell+\mathrm i N_\ell$，得到[横向磁场和张量](../harmonic/mirror.md#短距的两份平方)的经验联合律
$$
      Y=Y_1,\qquad D_{aa-nn}
           =\frac\alpha2\sum_{\ell=1}^2({:Y_\ell^2:}-{:N_\ell^2:}).
$$
四个实场独立，各有协方差 $G_*$。这是**两块事件上**的结论，使用真面预测时须另处理事件的筛选。

## 平均达到上界

先只取一枚非负非零的测试 $w$，取[单窗单位](cut.md#一窗的磁平方投影) $Q_j$，亦即 $\mathcal X_j$ 的第二读数乘 $c_u/\sqrt{\mathcal C_j}$。该乘子有严格正的有限极限，由磁核的局部平方收敛。支撑半径不是一时作固定伸缩即可。

给定实际平面半径 $\rho$ 的角图期望仍记 $C$。取总量门槛 $M$ 和边缘门槛 $L$，沿用[保留一窗 (4)](spare.md#一项未截边缘的乘积)中的量，记
$$
          T=n^{-1}\sum_j\widetilde Y_j,\qquad
          D'=n^{-1}\sum_j d_j .
$$
这里 $\widetilde Y_j$ 是两层截取后的单窗二阶矩，$d_j=Y_j\mathbf1_{\{Y_j\le M\}}-\widetilde Y_j$。下文以 $\mathfrak L$ 表依次取 $R\to\infty$、$L\to\infty$、$u\downarrow0$、$n\to\infty$、$M\to\infty$ 的迭代上极限。对每个固定 $k$，
$$
             \mathfrak L\,\mathbb E[T^k+kD'T^{k-1}]\le2^k .         \tag{2}
$$
确实，去掉重复下标只付 $O_k(M^k/n)$，其它项按不同下标组重排正好可用所引的 (4)。同时取[单窗投影 (3)](cut.md#一窗的磁平方投影)的精度 $\eta=M^{-1}$，由该文 (4) 有
$$
                 \mathfrak L\,\mathbb E[\mathbf1_A(2-T)]\le0 .
$$
每个固定 $M,n,u$ 中的 $A'$ 可替代 $A$，因为 $T\le M$ 且相差的概率在最内层趋零。若对多窗同时进行，允许取所需事件的有限交集。

对每个 $\delta>0$，使用
$\mathbb E (T-2)_+\le\delta+(2+\delta)^{1-k}\mathbb E T^k$，送 $k\to\infty$ 再送 $\delta\to0$，得到 $\mathfrak L\,\mathbb E[\mathbf1_A|T-2|]=0$。因此在 $A$ 内，$T<2-\delta$ 的事件可忽略。由 (2)，
$$
     \mathfrak L\,\mathbb E\left[
           \mathbf1_A\, n^{-1}\sum_j\min(1,d_j)\right]
          \le\frac{2^k}{k(2-\delta)^{k-1}} .
$$
先送 $\delta\downarrow0$，再送 $k\to\infty$，得到
$$
    \mathfrak L\,\mathbb E\left[
       \mathbf1_A\left(|T-2|+n^{-1}\sum_j\min(1,d_j)\right)\right]=0 .
                                                                    \tag{3}
$$
这里需要 (2) 的第二项前面的 $k$，只在固定一窗放宽截取而不同时计入其它选择不够。

## 还原原窗

用 $\widetilde Q_j$ 记保留位置上的 $Q_j$，若 $Y_j>M$ 则置零。故 $C(|\widetilde Q_j|^2)=\widetilde Y_j$。在 $Y_j\le M$ 上，
$$
                    C(|Q_j-\widetilde Q_j|^2)\le d_j ,
$$
因为删去的两端都不保留的点对只是正差中的一部分。又 $\limsup_R\Pr(Y_j>M)\le2/M$。由 (3) 和 Cauchy，
$$
    \mathfrak L\,\mathbb E\left[\mathbf1_A n^{-1}
                    \sum_j(1\wedge|Q_j-\widetilde Q_j|)\right]=0 .
$$
取前述精度的磁平方近似 $P_j$，在 $A'$ 外置零。用[截取投影的损失](cut.md#截取边缘)，
$$
 \begin{aligned}
 \mathbb E\left[\mathbf1_{A'}n^{-1}\sum_j|\widetilde Q_j-P_j|^2\right]
       &\le\mathbb E[\mathbf1_{A'} (T-2+\eta)]\\
       &\quad+C M^{-1/4}+C c_*/L+o_R(1).
 \end{aligned}
$$
这里只用原投影内积损失的上界，$c_*$ 可依赖固定的窗和精度。在 (3) 取上述极限，左侧趋零。因此
$$
     \mathfrak L\,\mathbb E\left[\mathbf1_A n^{-1}
                          \sum_j(1\wedge|Q_j-P_j|)\right]=0 .       \tag{4}
$$
有限多枚非负窗可在同一概率空间逐一使用，不需各自的删点规则相同。实光滑测试拆成有限个非负光滑测试之差即可。若对格点中心作有界格步偏移，每个固定 $u$ 下测试函数的一致差趋零，按[二荷上界 (2)](../harmonic/sharp.md#结论)的非负包络和磁二阶界可去掉。

## 分块磁场的旋转

固定 $n,u,M$。所有 $P_j$ 按同一个见证分割取[归一分块窗](decorate.md#在不同块上逐桥插入一枚二荷)。具体说，对任意磁窗 $h$，第 $\ell$ 块的读数为 $z_{h\mathbf1_{C_\ell}}/\sqrt{\lambda_\ell}$，其中 $\lambda_\ell=V_a(\mathbf1_{C_\ell},1)/G(1,1)$，常数窗按磁窗单位。$\lambda_1+\lambda_2\to1$，对固定容许误差，违反此式的事件与 $A$ 之交概率趋零。每个 $P_j$ 对两块用**相同**的有限正求积，精度还可要求对应的高斯单窗二次均值误差不超过 $M^{-1}$。

在 $A'$ 上，所有涉及的分块磁窗的一切固定矩，依概率收敛到两份独立圆复高斯场 $\mathcal Z'_\ell$ 的相应矩，协方差均为原磁核 $G$。这是[每块的二点型](../continuation/link/copies.md#每块的二点型)和余图的[指定配对](../arrival/linear.md#结论)。于是任意有限个原磁读数及 $P_j$ 的有界连续测试都可在格距极限换到这两份高斯场。详细说，可在假定有固定误差的事件内选择确定余表，使分块磁窗的各阶矩同时收敛且两权取到聚点，见[每块二点型的选表](../continuation/link/copies.md#每块的二点型)。高斯矩确定分布，故有弱收敛，有限多项式的连续映射可取极限。原磁读数对应 $\sum_\ell\sqrt{\lambda_\ell}\mathcal Z'_\ell$ 的极限，所有 $P_j$ 对应同一二次式在两份场上的和。以实正交矩阵在块指标旋转，前者可换为 $\mathcal Z'_1$，所有二次式的和不变，故极限与聚点中的块质量无关。这也证明在 $A'$ 上作替换的依概率说法。

在两份高斯场中撤去有限求积，归一后每个测试的二次均值误差至多 $C_w/M$，$u$ 充分小即可用同一常数。$F$ 有界且 Lipschitz，所以由 (4) 可把 (1) 的被平均量替换成核为 $G$ 的两份高斯场及其同样缩放的双平方。替换后保留 $\Pr(A')$ 因子，至多一。

最后在这两份高斯场内先送 $u\downarrow0$。在每个中心内协方差趋于 $G_*$，不同中心之间由于正距和 $c_u\to\infty$ 而趋零。局部平方收敛使这些结论可同时保留 Wick 平方。具体地，先固定平滑核及有限求积，使用有限高斯向量的收敛，再将平滑半径送零。平滑平方与原平方的二次均值差由原协方差和一侧或两侧平滑的协方差的平方积分的线性组合给出，因局部二次均值收敛而可先过 $u$ 的极限，再由平移连续性去平滑。于是固定 $n$ 时得到 $n$ 份独立的 $\mathcal X_*$。其经验均值和期望差的一次均值至多 $\|F\|_\infty/\sqrt n$。这证明 (1)，最终结论中不再含截取参数。
