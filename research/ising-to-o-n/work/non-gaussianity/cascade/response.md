# 一枚活跃点与两枚未来点的三阶响应

**研究推导，待复核。** 沿用[逐面报告](../discovery/tilt/leg.md#结论)。本页只用一份后验。下一页用这里的平滑在[四阶量交换](exchange.md)中控制一枚活跃点附近的贡献。最外层的应用见[远点对检验](README.md)。

## 设置

取三维最近邻铁磁球面自旋，$N=3,4$，在[偶周期磁化率端点](../../continuity/endpoint.md)取全格态。以下引理对自由磁化率阈值的 XY 也适用。分成两个至多二维的块，$q_i$ 是第一块平方振幅减去该块维数与 $N$ 的比。先验可取零场或[普通腿](../discovery/tilt/leg.md#结论)中的固定双曲余弦倾斜，磁窗与测量盒之间留宽 $cR$ 的坐标空带。取二进 $R$ 和二荷纪录
$$
      b_l\lesssim b(R/l)^\rho,\quad b=b_R,\quad
      1\le l\le R,\qquad \rho=1+\eta,\quad 0<\eta<1/1000 .
$$
记 $n=R^3,\ Y=n b^2,\ \gamma=1-3\eta$。$I$ 是该文的报告点集，$\widetilde I$ 是向各方向加厚小固定比例 $R$ 的测量盒，仍留出一半空带。时间 $s$ 按法向第一坐标增加，每面启用一个单位时段，活跃集记为 $J_s$，速率 $\lambda_k$ 在非活跃时为零。用帽记后验均值，记
$$
      c_{Lk}=\operatorname{Cov}_s(L,q_k),\qquad
      C_{jk}=c_{q_j k},\qquad
      K_{LMk}=\operatorname{cum}_s(L,M,q_k).
$$
取可预测非负速率，满足[逐段时钟 (1)](../discovery/tilt/leg.md#结论)，时钟常数 $\tau$，以及
$$
      \lambda_k\le \tau/Y,\qquad
      \lambda_k\sum_{h\in\widetilde I} C_{kh}\lesssim\tau .
                                                                   \tag{1}
$$
逐段时钟的右边也可乘固定常数。只用充分小的 $0<\tau\le1$。允许在某停时以后将速率全部置零。

## 一段内的平方积分

取长度至多 $C vR$ 的时间段 $D$，其中 $v$ 为二进数，$1/R\le v\le 1$。对三枚以内的原图量 $L_1,\ldots,L_d$ 置
$$
       V_D(L_1,\ldots,L_d)=
        \left(\int_D \sum_k\lambda_k
                |\operatorname{cum}_s(L_1,\ldots,L_d,q_k)|^2 ds
                                                    \right)^{1/2}.
$$
若这些量在段首已经选定，给定原图和段首历史后不再使用新报告，则对每个固定 $p\ge 2$，
$$
       \|V_D(L_1,\ldots,L_d)\|_p
           \lesssim_p \sqrt{\tau v^\gamma}\prod_{a=1}^d\|L_a\|_{p'},
                                                                   \tag{2}
$$
其中 $p'$ 是只依赖 $d,p$ 的充分大固定阶。确实将 $D$ 切入有界个长度 $vR$ 的对齐块。将累积量按含 $q_k$ 的块展开，$q_k$ 可先减后验均值。每项是一个乘积读数与 $q_k$ 的协方差乘其它乘积的后验均值。前者用[高阶时钟 (3)](../discovery/tilt/leg.md#一段时钟的高阶估计)，后者用 Doob，再用 Hölder。高阶时钟可以先条件于段首，所得无条件界就允许上述选择。若有一块系数是复数，拆成实部和虚部即可。

若其中一枚是段内逐时形成的
$$
      W_s=\int_{D\cap[0,s]}\sum_{k\in J_a\cap B} x_k(a)q_k\,da ,
          \qquad x_k(a)\text{ 可预测},\quad |x_k(a)|\le1 ,
$$
$B$ 限在切向半径 $C zR$ 的方块内，$v\le z\lesssim1$，则 (2) 仍成立，右端对应的范数改为
$$
          M(v,z)=n b\,v^{1-\eta}z .                                \tag{3}
$$
同样的量也控制段末的 $\|W-\widehat W\|_p$，此处 $W=W_{\rm end}$。每次取后验都冻结已有的系数。

具体地，任一已完成的子段把自己的 $W$ 减去该时刻后验均值，由[有符号和 (3)](../discovery/tilt/clock.md#一份有符号的顺序和)及[薄层矩 (3)](../discovery/tilt/thin.md#薄层和变测度)，每个固定阶范数均至多
$$
             C_p M(v,z)\big(h/(vR)\big)^{1-\eta}
$$
其中 $h$ 为子段长度。这里对 $h\ge1$ 按相交的整面计，$h<1$ 至多两面，每面另乘 $h$。将长度 $O(vR)$ 的整段逐级平分，每个 $s$ 以前的记录由左侧已经完成的兄弟段组成。对一段在另一兄弟段上的贡献使用 (2)，可在该段完成时先按上式中心化。每一级上的平方积分先相加再开根，留下 $(h/(vR))^{1/2-\eta}$ 可和。与[一段面上的绝对和](../discovery/tilt/variation.md#可预测系数的累加)一样，固定 $R$ 可先取有限级。这个证明也给出 (2) 中去掉 $V_D$ 改用后验累积量的时间极大值时对应的界，此时右端去掉 $\sqrt{\tau v^\gamma}$，并要求总阶至少二或对单个 $W_s$ 作后验中心化。后者只需将逐级的平方和改为各级极大值。

## 两枚未来点

以下取二进 $t,v$，$1/R\le v\le t/32$，$i,j\in I$ 满足
$$
       tR\le i_1-j_1<2tR,\qquad |i'-j'|_\infty\ge 32tR ,
                                                                   \tag{4}
$$
撇为两个切向坐标。对每个固定的 $i,j$，在
$$
       vR\le 1\vee(j_1-k_1)<2vR,\qquad k_1\le j_1
$$
的时段 $D$ 考虑活跃的 $k$，所以 $v=1/R$ 包括同面。记 $u=v^\eta$。有以 $i,j$ 为中心、半径分别至多 $c u tR,c u vR$ 的线性平均 $A_i,A_j$。两份平均使用相同的固定高阶消矩、总绝对权有界、最大绝对权分别 $\lesssim(nu^3t^3)^{-1},\lesssim(nu^3v^3)^{-1}$，可在平均半径过小时取点质量。记 $\overline A$ 为把系数换成绝对值后的读数，仍用中心化信号 $q$。在同一对 $t,v$ 内，深点、浅点各用一种平移不变的核。对每个固定 $p\ge2$，
$$
 \begin{aligned}
        \|A_i\|_p+\|\overline A_i\|_p&\lesssim_p b t^{-\rho}v^{-2\eta},\\
        \|A_j\|_p+\|\overline A_j\|_p&\lesssim_p b v^{-\rho-2\eta}.
 \end{aligned}                                                      \tag{5}
$$
以上常数可依赖 $\eta$。取[三个格方向的消矩平均](../../large-charge/pointprediction.md#一个消矩平均)，(5) 由[薄层的任意预定方向 (8)](../discovery/slab.md#预定方向的费用)在相应小立方体中使用得到。这里若半径系数不足一，用 $bR^\rho\gtrsim1$；倾斜用其有界二阶矩即可。取 $c$ 小，使全部平均都在 $\widetilde I$ 内。

令 $\kappa_{ijk}=K_{q_iq_jk}$。适当预选消矩阶后，
$$
   \boxed{\quad
     \mathbb E\int_D\sum_k\lambda_k
               |\kappa_{ijk}-K_{A_i A_j k}|^2\,ds
                         \lesssim \tau b^4 v^{10}.
       \quad}                                                       \tag{6}
$$
也有
$$
         \mathbb E\int_D\sum_k\lambda_k |c_{A_jk}-C_{jk}|^2\,ds
                              \lesssim \tau b^2 v^{10}.               \tag{7}
$$
(7) 对 $\overline A_j$ 一般不成立，后面用非负协方差直接对绝对权平均求和。

### 两个不同半径的平滑误差

把信号和二重乘积分别投影到截至 $D$ 末面的真实自旋过去 $\mathcal P$。在 $D$ 内取后验线性矩时这样做不变，因为报告的似然和倾斜都只用过去。对固定的大阶 $p$，所需的预测误差为
$$
 \begin{aligned}
    &\|\mathbb E[q_i-A_i\mid\mathcal P]\|_p+
       \|\mathbb E[q_j-A_j\mid\mathcal P]\|_p
                               \lesssim b v^{30},\\
    &\|\mathbb E[q_iq_j-A_iA_j\mid\mathcal P]\|_p
                               \lesssim b^2 v^{20}.
 \end{aligned}                                                       \tag{8}
$$
这里可以先在零场取更高的固定阶。单点由[单点消矩](../discovery/tilt/cone.md#按未来位置平均)同样的二阶误差和高阶预测插值，深点可把过去扩大到第 $j_1+\lfloor tR/2\rfloor$ 面，浅点只到 $D$ 末。若没有空带则对应点用点质量，不需估计。因为 $u=v^\eta$，所有给定的固定幂都能用充分高的消矩阶得到。对 $(q_i-A_i)A_j$ 将过去扩大到上述深点的过去，$A_j$ 已知，再用 (5) 即够。

还须估计 $q_i(q_j-A_j)$。当 $A_j\ne q_j$，两点与 $D$ 的末面均至少隔 $H=vR$。对 $q_iq_j$ 的预测只在 $j$ 上作 $m$ 阶差分，单位步或固定长度的整数向量步均可。[移动一个位置 (5) 的证明](../discovery/tilt/tensor.md#在切向分离时移动任一位置)给二阶范数
$$
                 C_m b^2 v^{-2\rho} H^{-m/2}.
$$
固定整数步只改变常数，因二点谱乘子中固定整数线性组合仍受 $C_m E$ 控制。也可直接取三个坐标轴的消矩平均，使用该页的单位坐标差分。取消矩阶至少 $m$，沿每个方向作离散 Taylor 展开。为避免在半径 $uH$ 上损失 $H^{m/2}$，对余项先将差分降阶到 $d<m/2$，得到 $C_d b^2 v^{-2\rho} H^{-d}$。具体地，用[降阶递推](../discovery/tilt/leg.md#普通点的高阶预测和差分)，任取步长 $a$ 先有 $(a/H)^{m/2}$；取 $m\ge 2d+4$，降至 $d+1$ 阶保留指数 $d+1/2$，再降一阶保留指数 $d$。递推所需的平移只在充分小的固定倍 $H$ 内。因 (4)，面对角分隔条件始终成立。由此二阶误差至多 $C_d b^2 v^{-2\rho}u^d$。高阶只用[联合预测 (1)](../discovery/tilt/tensor.md#两枚无迹张量到真实过去的预测)和平均权的绝对和界。选 $d$ 充分大并插值，得到 (8)。

最后把 $K_{LMk}$ 写成 $c_{LM,k}-\widehat L c_{Mk}-\widehat M c_{Lk}$。在每个单独的后验均值或协方差中先作上述原图投影。用 (2)、Doob 和 Hölder，所需的 (8) 只用有界个固定阶，未取差的单点投影用 (5) 和[单点预测](../../large-charge/tensorhardy.md#结论)。这就证明 (6)、(7)。

## 截断一枚未来点

若 $P,Q$ 分别取 $A_i,A_j$ 或二者交换，写
$$
       m_i=b t^{-\rho}v^{-2\eta},\quad m_j=b v^{-\rho-2\eta},
             \qquad M_L=v^{-\eta}m_l\quad(L=A_l).
$$
则有
$$
    \boxed{\quad
       |K_{PQk}|\ \le\ C M_Q\, c_{\overline P k}+|e_k|,\qquad
       \mathbb E\int_D\sum_k\lambda_k |e_k|^2\,ds
                                \lesssim \tau b^4 v^{10}.
        \quad}                                                      \tag{9}
$$
这里 $e_k$ 依赖于两枚点。不能只将一个固定时刻的误差乘上活跃格点数。

给定后验取两份独立样本，上标 $*$ 表第二份，$\Delta L=L-L^*$，$L^+=L+L^*-2\widehat L$。直接展开有 $K_{PQk}=\mathbb E_s[\Delta P\,\Delta q_k\, Q^+]/2$。给定所有需要的振幅无序对 $\mathcal U$，由[交换符号的格条件](../discovery/gap.md#一张非负密度)，
$$
      \left|\tfrac12\mathbb E_s[\Delta P\,\Delta q_k\mid\mathcal U]\right|
               \le Z_{\overline P k}
                :=\tfrac12\mathbb E_s[\Delta\overline P\,\Delta q_k
                                        \mid\mathcal U]\ge0,\qquad
        \mathbb E_s Z_{\overline P k}=c_{\overline P k}.
$$
取光滑紧支 $\chi$ 在 $[-1,1]$ 为一，在 $[-2,2]$ 外为零，把 $Q+Q^*$ 换成
$M_Q\,\phi((Q+Q^*)/M_Q)$，其中 $\phi(a)=a\chi(a)$。这部分的上界由 $Z$ 给出。减去两倍后验均值一项中，$|\widehat Q|\le M_Q$ 的部分同样处理。余下的均值项用 Doob、(5)、(2) 及任意高阶 Markov 界就有 (9) 的误差，因为 $M_Q/m_l=v^{-\eta}$。

为证截断误差，写 $x=Q/M_Q,\ y=Q^*/M_Q$，取光滑 $\psi$ 在 $[-1/4,1/4]$ 为一，在 $[-1/2,1/2]$ 外为零。则
$$
       x+y-\phi(x+y)
       =\big[(1-\psi(x))+\psi(x)(1-\psi(y))\big]
                                   [x+y-\phi(x+y)] .
$$
把末项 $\phi(x+y)$ 展为 Fourier 积分，绝对权可积。于是右边是可分项 $g(x)h(y)$ 的绝对可积叠加，每一项至少有一个因子只在相应变量的绝对值大于 $1/4$ 时非零。由 (5) 每个固定阶范数都一致有界，其中有尾限制的因子在任一固定阶上是任意给定的 $O(v^a)$，按更高的固定阶做 Markov 即可。乘上 $\Delta P\,\Delta q_k$ 时可把 $q_k,q_k^*$ 各自中心化，展开后每项是一个固定读数与 $q_k$ 的后验协方差，乘另一份固定读数的后验均值。积分平方根用 (2)、Doob、Hölder 和积分三角不等式，得到 $C_a\sqrt{\tau}\,M_Q m_{l'} v^a$，这里 $P=A_{l'}$。取 $a$ 充分大即得 (9)。本页的交换只用有限多个振幅坐标，原图的有限图逼近即可传递。
