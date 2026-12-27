# 只用原图一条桥的二阶矩，在任意弱桥所有前缀后截断一访

**研究推导，待复核。** 零场有限铁磁单位球面图，允许各点有不同的实际半径，$N=3,4$。本页用[同号标记的两次试验](../saturation/weak/extra.md#只需两次同号试验)的经验平均，但用二次项的**上界**代替二次项极限。对新开的桥，只需在初图有一个二阶矩；对原来的弱桥完全不要求时间矩。

## 结论

用 $z=X+\mathrm iY$，$V(g,h)=\langle z_g\bar z_h\rangle$。取非负 $w,f$，$W=V(w,f)>0$ 任意小，$V(f,f)=1$。在一列这样的图上设
$$
       \Delta=1-\langle |z_f|^4\rangle/2\to0.
$$
普通桥 $\mu_{uv}$ 用质量 $V(u,v)$ 的实际时间规范。固定非负 $g\le f$ 及非负格点权 $\phi$，都可随图变化。在一条 $f\to f$ 桥 $\Gamma$ 上，写 $i,j$ 为两个实际端点，定义
$$
      Y(\Gamma)=\frac{g_i g_j}{f_i f_j}\sum_x\phi_x T_x^\Gamma,
            \quad b=\int Y\,d\mu_{ff},\qquad
                           \int Y^2\,d\mu_{ff}\le C.
$$
零分母取零。$Y(\Gamma)$ 在这里是时间读数，与平面第二坐标区别。按 $\mathbb P=\mu_{wf}/W$ 读原桥，不预读真实终点。$q_t$ 扣去到 $t$ 的时间，$q_*$ 为终图；给定前缀，只在当前图上开一条 $f\to f$ 新桥，记
$$
     B_t(M)=\int (Y\wedge M)\,d\mu_{ff}^{q_t},\qquad
                       B_t=B_t(\infty).
$$
则
$$
 \boxed{\begin{aligned}
 \lim_{M\to\infty}\limsup_{\Delta\to0}
              \mathbb E\sup_t |B_t(M)-b| &=0,\\
 \limsup_{\Delta\to0}
       \left(\mathbb E\sup_t(b-B_t)_++\mathbb E|B_*-b|\right)&=0 .
 \end{aligned}}                                                      \tag{1}
$$
上式也适用于按非负窗 $g$、$\phi$ 另作固定有限次线性组合的截断读数，逐项截断。未截断的上偏差目前只在终图控制。无需体积、反射或端点间隙。

## 同号桥的二次上界

先仅在初图取 $k$ 条指定的 $f\to f$ 共表桥，测度 $\Pi_k$。有
$$
                    \int Y_1Y_2\,d\Pi_2\le b^2 .                    \tag{2}
$$
按[时间切口](../traceaxis/active.md#普通链的绝对时间)，一桥的量为 $\sum_x\phi_x\langle z_x^2\bar z_g^2\rangle/2!$，两桥的量为
$$
       \sum_{x,y}\phi_x\phi_y
                    \langle z_x^2 z_y^2\bar z_g^4\rangle/4! .
$$
端点权都相同，各个标签配对给同量。即使 $x=y$，仍是两根不同的桥各切一次，保留切口编号即可。以 $e^{\bar z_g}$ 作背景，按[同号 Rayleigh](../tensor/field.md#有限图的单边式)先后加两组同号腿，得每项不超过两份单桥项的乘积。该不等式可先在正源内部使用，再让正号源趋零；配平使指数项只取上述阶数。

## 不取任一编号的条件独立性

再加原桥 $w\to f$，除以 $W$，写作 $\widehat\Pi_k$。对任何固定 $k$，在 $\widehat\Pi_k$ 中只看原桥、只看一根或两根新桥、或看原桥及一根新桥，边缘与这些桥单独共表时的测度相差 $o(1)$ 于总变差。确实撤去原桥用[任意弱腿重开 (1)](../overlap/reopen.md#有限图的弱端)；保留原桥但撤去一些新桥用[弱端末图 (2)](../unmarked/extra/weak.md#结论)。两次均可先指定待保留编号。特别总质量趋一。

令 $Y'_j=Y_j\wedge M$。只在固定 $M,k$ 下传递这些有界量。由 (2) 及 $b-\int Y'_1d\Pi_1\le C/M$，
$$
      \limsup_{\Delta\to0}
       \int\left(k^{-1}\sum_{j=1}^k Y'_j-b\right)^2d\widehat\Pi_k
                           \lesssim_C k^{-1}+M^{-1}.
$$
这里对角项直接用初图的二阶矩，上界不随 $M$ 变。对任意只读原桥的 $|U|\le1$，用各编号的对称性、Cauchy 和边缘的总变差，再令 $k\to\infty$ 得
$$
 \limsup_{\Delta\to0}
       \sup_U\left|\int U Y'_1\,d\widehat\Pi_1
                               -b\,\mathbb E U\right|
                           \lesssim_C M^{-1/2}.                     \tag{3}
$$

## 任意停法与终图

对一个只读原桥的停时 $\tau$，在当时另开新桥，和把原桥读完再取共表新桥，其在原桥前缀及整条新桥上的测度相差 $o(1)$ 于总变差，对停法一致。按[两种读法 (3)](../overlap/reopen.md#两种读法)，只要 $\sup_t\Delta_{q_t}(f)\to0$ 依概率且 $\sup_t V_{q_t}(f,f)$ 固定高矩有界。前一项见[首根缺口 (1)](../spur/lock.md#条件期望)和[末图亏损 (3)](../arrival/linear.md#结论)，后一项见[停下时的高次幂 (4)](../overlap/reopen.md#停下时的高次幂)。在 (3) 中取 $U$ 为前缀上 $B_\tau(M)-b$ 的符号，得到
$$
          \limsup_{\Delta\to0}\sup_\tau
          \mathbb E|B_\tau(M)-b|\lesssim_C M^{-1/2}.
$$
对偏差超过 $v>0$ 的第一次取停，故 $\sup_t |B_t(M)-b|$ 的尾上极限至多为 $C'M^{-1/2}/v$。可先在有限时间网格取停，再按实际停留连续性放开。具体地，固定图及正半径紧区，用有限步路近似有界截断读数，路径积分连续，尾项由连续总质量及有限步收敛的单调性一致控制。一步中的剩余半径随已读时间连续，终图单独列入。又有 $B_t(M)\le M V_{q_t}(f,f)$。在 $[M^{-1/2},M^2]$ 积分第一次越界的界，随后的尾用最大方差的四次矩。得到第一式。

第二式的第一项由 $B_t\ge B_t(M)$。对终图将原桥分给互补实轴，所选二荷及 $g$ 腿在平面。按[两块的反向格关联](../larger/ordinary.md#背景与普通响应)，
$$
           \mathbb E B_*=\frac1{2W}\sum_x\phi_x
                 \langle 2Z_w Z_f z_x^2\bar z_g^2\rangle\le b ,
$$
$Z$ 是互补块内的一根实际实轴。终图负部趋零，故正部也趋零，完成 (1)。
