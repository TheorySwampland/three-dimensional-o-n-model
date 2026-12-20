# 有序三维 XY 的横向振幅与刚度等号

取三维最近邻铁磁 XY 模型，固定自发磁化 $m>0$ 的温度。零场取方向 $e$ 的磁化纯态 $\nu$，$Y_i=e^\perp\cdot s_i$。记 $A=A_T$ 为[横向长波极限](../spin-wave.md)的系数，即 $R^{-5/2}\sum_i g(i/R)Y_i$ 的极限协方差为 $A(-\Delta)^{-1}$。$\rho$ 为[零动量刚度](../../infrared/stiffness.md)，也可由正场横向核按下式取得，
$$
      \rho=\lim_{h\downarrow0}\frac{h^2}{2}
                         \sum_{i\in\mathbb Z^3} i_1^2 K_h(0,i).
$$
下文是待独立复核的研究证明。这里 $K_h$ 是同温、齐次场 $he$ 下的横向二点，参见[正场刚度](../../lee/stiffness.md)。

**定理。** 上述每个固定有序温度都有
$$
                       \boxed{\qquad \rho A=m^2 .\qquad}             \tag{1}
$$

证明把同一个角导数配对计算两次。整面旋转的高斯刚性给出其在任意固定有界范围内的极限。标记势的输运恒等式控制全空间的配对。为了合法去掉范围截断，先在磁源处消去一个带权总量，再用修正势在各面薄带中的能量尾。

## 一、平面预测和磁源

旋转坐标使 $e=(1,1)/\sqrt2$。固定左开半空间中的实光滑紧支向量场 $u$，采用[整面转角导数](../orbit-score.md)的记号，
$$
 \begin{aligned}
      f&=-\operatorname{div} u,\qquad
      F_R=J_R(u)-\frac mA\Phi_R(f),\qquad
      \Phi_R(g)=R^{-5/2}\sum_i g(i/R)Y_i,\\
      H_0&=\nu(F_R\mid s_i,\ i_1=0),\\
      \ell(b)&=\left(\rho-\frac{m^2}{A}\right)
                         \int_{\mathbb R^2} b(0,x')\mathcal P f(x')\,dx',
       \qquad
      \widehat{\mathcal P f}(p)=\int_{-\infty}^0 e^{|p|s}
                                              \widehat f(s,p)\,ds .
 \end{aligned}
$$
$\widehat{\ }$ 在两个切向坐标上作 Fourier 变换。该文给出
$$
    B_b H_0\longrightarrow\ell(b)\quad\text{于 }L^2,\qquad
      \nu[H_0\Phi_R(g)]\longrightarrow0,\qquad
      B_b=R^{-1/2}\sum_i b(i/R)\partial_{\theta_i}.                 \tag{2}
$$
这里 $b,g$ 是实光滑紧支测试，$\theta_i$ 是完整圆周角。

以下固定 $b$，取 $g=-\Delta b$，故 $\int g=0$ 且 $(-\Delta)^{-1}g=b$。在[带权消总量](../balance.md#结论)中使用这个 $g$，$V_i$ 是该文 (3) 以两个局部随机系数修正过的标记势，$U_i(g)$ 是原先的[短程扣除势](potential.md)。对固定支撑较大的 $b$ 可用固定倍数的源盒。只需让正整数 $R$ 趋于无穷。

## 二、六个面的同一次起伏

取 $0<\epsilon<1/4$，令
$$
 \begin{gathered}
      M=\lceil R^{3.003}\rceil,\quad n=\lceil\epsilon R\rceil,\quad
      \Lambda=[0,M]\times[-M,M]^2\cap\mathbb Z^3,\\
      r(i)=\min\{i_1,M-i_1,M-|i_2|,M-|i_3|\}.
 \end{gathered}
$$
在[薄带截面](slice.md#二薄带内的导数预算)中把 $i_1$ 换为 $r(i)$。即对所有六面同时用**同一个**阈值 $z$，在 $[\epsilon R/3,2\epsilon R/3]$ 上均匀，按
$$
       r(i)+\sum_{l,a} p_{l,a}(i)\,\xi_{l,a}\ge z
$$
选入 $S$。这里 $l\le R^{1/8}$ 取二次幂，帽函数、独立双边指数参数及其截断如该文。使用区为 $0\le r(i)<n$，其余位置 $r(i)\ge n$ 恒选入，$r(i)<0$ 恒不选入。令
$$
   H_R^\epsilon=\mathbb E_{\rm cut}\nu(F_R\mid s_S),\qquad
   G_R^\epsilon=\lambda_t H_R^\epsilon,\qquad
   W(S)=\nu[\nu(F_R\mid s_S)^2] .
$$
$t$ 为象限角，$\lambda_t$ 为给定全部象限角的期望，$\mu$ 为角的律，$v_i=M_iN_i$ 是两套条件符号均值的乘积。截面随机数独立于自旋。观察区有限，预测为有界光滑的有限自旋函数，$H_R^\epsilon$ 的所有固定阶矩由 $F_R$ 控制，其一致性见[真实旋转](physical.md#一真实旋转)。

所有记录都在 $T_0=\{i_1\ge0\}$ 内，且包含第 $n$ 面上的半径 $\lfloor M/2\rfloor$ 面片 $S_*$。由[有限面片的预测 (2)](aperture.md)及[整面夹逼 (2)](slice.md)，
$$
 \begin{split}
     W(T_0)-W(S_*)&\le C_u\epsilon+o_R(1)+C_u R^3/M,\\
     \limsup_R\|H_R^\epsilon-H_0\|_2&\le C_u\sqrt\epsilon .
 \end{split}                                                       \tag{3}
$$
特别地对固定有界空间范围的运算，[起伏截面 (1)](slice.md)成立。只需在其证明中用 (3) 代替前后两整面之差，见[面片及有限记录](aperture.md#三对有限截面的应用)。

以下还要用[导数预算 (4)](slice.md)在整个有限记录附近的版本。记 $\mathcal T$ 是六个面上各向内宽 $\epsilon R$ 的坐标带之并，切向各截到 $[-2M,2M]$，也可在 $\Lambda$ 的外侧多留一个单位的切向余量。取[截面共用的权](average.md#一抽出所有截面共用的随机权) $K_i\ge1$，有一致的全部有限阶矩。则
$$
      \limsup_R R^2\sum_i
             \mu[K_i^{-2}|\partial_iG_R^\epsilon|^2]
                                  \le C_u/\epsilon .               \tag{4}
$$
并且对每个 $P<\infty$，固定 $\epsilon$ 时
$$
         \sum_{i\notin\mathcal T}\|\partial_i G_R^\epsilon\|_2
                                    =O_{P,\epsilon}(R^{-P}) .       \tag{5}
$$

具体地，截断后的起伏总高至多 $2R^{3/8}$。对固定 $\epsilon$ 及充分大 $R$，所有内边界点都在 $\epsilon R/4\le r(i)\le3\epsilon R/4$，计入最近邻也仍与 $\mathcal T$ 外有至少 $c\epsilon R$ 的间隙。对导数公式的符号得分部分直接用[条件协方差的距离尾](field.md#正钉扎的代价)，先在距原点 $4M$ 内用多项式个位置和 $\|H_S\|_\infty\le C_u R^{3/2}$，更远按距离求和，得到 (5)。直接角导数在区外为零。

对 $\mathcal T$ 内的导数，薄带证明中用到的最近邻距离变化至多一仍成立，包括棱角。参数总数为 $R$ 的固定多项式，去掉其联合截断时至多付常数。每个点的第 $k$ 组斜率事件连同距截面至多 $2l$ 的概率仍至多
$C l^4 k e^{-Bk}/(\epsilon R)$。对同组的局部预测增量
$W(S\cup Q_{2l}(i))-W(S\setminus Q_{2l}(i))$
在距截面至多 $2l$ 的点求和取平均，按[移动一层参数](mass.md#三多尺度随机截面)，上界仍是
$$
      C \lceil A_0 l^2\rceil^3\,kl\,e^{C'k}\,
                      \frac{W(T_0)-W(S_*)}{\epsilon R},
$$
其中 $A_0$ 是网宽参数。这里对所有使用点一起移动某一尺度的全体参数就是同一个阈值移动，故只付一次 (3) 的总变差。参数移位后保留 $r\ge n$ 与 $r<0$ 的恒定规定，原事件上的局部盒都远离这两个端部。合用 Cauchy 后取 $B>C'+1$ 再对斜率分组求和。最后同[随机权的分层估计](average.md)用 $K_i^{-1}$ 消去 $l$ 的多项式因子，最大尺度以外的余项仍由拉伸指数尾压过多项式体积。这证明 (4)，常数不随 $M$ 增大。

## 三、同一配对的两种计算

记
$$
        I_{R,\epsilon}=
            R^{-1/2}\sum_i\mu[v_i V_i\partial_i G_R^\epsilon].
$$
首次计算用[带权消总量 (1)](../balance.md)。其短程误差项趋零。确实该项的标记系数
$N_i(\alpha_R c_i(g)-\gamma_R c_i(h))$ 的四阶范数至多为
$$
         C R^{-2}\exp(-c\,\operatorname{dist}(i,Q_{C R})^{1/4})
$$
由[符号协方差的尾](field.md#一致的符号截断二点)及修正系数有界。乘以 $K_i$ 后按二阶求和再开根，至多 $C R^{-1/2}$。与 (4) 合用 Cauchy，加原来的 $R^{-1/2}$，得到 $O_\epsilon(R^{-2})$。所以
$$
       I_{R,\epsilon}=\sqrt2\,\nu[G_R^\epsilon\Phi_R(g)]+o_R(1).
$$
另有
$\|\Phi_R(g)-\lambda_t\Phi_R(g)\|_2^2\le C_g R^{-2}$，因为给定 $t$ 后两色符号独立，平均截断二点可和。故可把 $G_R^\epsilon$ 换回 $H_R^\epsilon$。由 (2)、(3)，
$$
                \limsup_R |I_{R,\epsilon}|\le C\sqrt\epsilon .       \tag{6}
$$

第二次计算先给 $I_{R,\epsilon}$ 的和乘上光滑紧支空间截断 $\chi_N(i/R)$，其中 $0\le\chi_N\le1$，在半径 $N$ 盒上等于一，在半径 $2N$ 盒外等于零。记所得为 $I_{R,\epsilon,N}$。固定 $N,\epsilon$ 后，可把 $V_i$ 换回 $U_i(g)$，误差趋零。确实由[修正势的局部逼近](../balance.md#结论)，其差在固定物理盒内的格点计数乘 $R^{-3}$ 与角律的乘积测度下趋于零于四阶范数。用 $K_i$ 的四阶矩和 (4) 即得。现在用[起伏截面的局部配对 (1)](slice.md)，有
$$
  \lim_{\epsilon\downarrow0}\limsup_R
     \left| I_{R,\epsilon,N}
                -\frac{\sqrt2 A}{m}\ell(\chi_N b)\right|=0 .        \tag{7}
$$
这里用了 $(-\Delta)^{-1}g=b$。取 $N$ 足够大时 $\chi_N b=b$。

最后去掉空间截断。$\mathcal T$ 外先用 (5) 和 $|V_i|\le C_g R$ 忽略。在 $\mathcal T$ 内分二进壳 $LR\le |i|_\infty\le2LR$，从 $L=N$ 到覆盖 $2M$。所有用到的 $L$ 在 $R$ 足够大时都不超过 $R^{2.01}$，因为 $M=\lceil R^{3.003}\rceil$。对每个坐标带用[修正势的带尾 (1)](../strip-tail.md)，再对六面和尺度求和，得
$$
       \limsup_R R^{-3}\sum_{\substack{i\in\mathcal T\\ |i|_\infty\ge NR}}
              \mu[K_i^2v_i^2 V_i^2]\le C \epsilon N^{-\eta}
                                                                    \tag{8}
$$
对某个 $\eta>0$ 成立。$C$ 和 $\eta$ 都不依赖于固定的 $\epsilon$。这是[源槽消去 (2)](../balance.md)和[外壳能量衰减 (2)](shell.md)在此所需的尾部结论。将 (8) 与 (4) 作 Cauchy 配对，正好给出
$$
            \limsup_R |I_{R,\epsilon}-I_{R,\epsilon,N}|
                               \le C N^{-\eta/2}.                   \tag{9}
$$
两个界中的带宽因子彼此抵消。

由 (6)、(7)、(9)，固定 $N$ 先送 $R$，再送 $\epsilon\downarrow0$，得到
$\sqrt2 A|\ell(b)|/m\le C N^{-\eta/2}$。令 $N\to\infty$ 即得 $\ell(b)=0$。

## 四、选取非零迹

取 $u=e_1\varphi$，其中 $\varphi$ 非负非零、光滑紧支在左开半空间。于是
$$
        \widehat{\mathcal P f}(p)=
               |p|\int_{-\infty}^0 e^{|p|s}
                                      \widehat\varphi(s,p)\,ds
$$
在靠近零的非零频率上不为零。因而存在实光滑紧支试验 $b_0$ 使 $\int b_0\,\mathcal P f\ne0$。用在零处为一的法向光滑紧支函数延拓为 $b$。由 $\ell(b)=0$ 得 $\rho=m^2/A$，证明 (1)。

特别地，[弱场预解核](mass.md)中的扩散系数 $\rho/m$ 等于 $m/A$。在[整格角流的联合极限](../../lee/ward.md)中，与磁窗独立的流所带的梯度投影系数 $\rho-m^2/A$ 为零。这里仍保留格点流定标下可能的接触项。以上论证使用了 $m>0$，不单独给出临界零磁化时的非高斯性。
