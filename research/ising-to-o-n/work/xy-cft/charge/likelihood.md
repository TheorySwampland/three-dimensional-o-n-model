# 真实整面转角的局部渐近正态性

**条件推导，待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$。假定标准柱曲率一致有界。用[单缝中心极限](central.md)的同一组密度一尺度 $R=2^n$ 和同一单位 $M=M(R)\asymp\log R$，不另取子列。若再有该文的真实角流同缝四次衰减上界，则以下可取全部 $n$。

## 真实角的统计试验

令 $\mu$ 为第零层所有真实角的边缘律。固定实测试 $f_1,\ldots,f_k\in C_c^\infty(\mathbb R^2)$，令
$$
          V_{ij}=\int \nabla f_i\cdot\nabla f_j,
          \qquad a_u(x)=\sum_i u_i f_i(x/R)/\sqrt M .
$$
$\tau_u$ 给第零层各点角加 $a_u(x)$。取下列正平方根似然和归一化得分
$$
      L_R(u)=\sqrt{\frac{d(\tau_{-u})_\#\mu}{d\mu}},\qquad
                       Z_R=\nabla_u\log L_R(0).
$$
此处 $Z_R$ 取平方根似然的得分，真实对数似然的得分是 $2Z_R$。这些量可用给定其余面角后有限支撑上的条件密度定义。局部 Gibbs 核严格正，故无零密度问题。

有
$$
 \boxed{\begin{aligned}
     Z_R&\Longrightarrow N(0,V),\qquad
                \mathbb E Z_R Z_R^{\mathsf T}\longrightarrow V,\\
    \log L_R(u)^2
       &=2u\cdot Z_R-2u^{\mathsf T}Vu+o_{\Pr}(1).
 \end{aligned}}                                                      \tag{1}
$$
余项在 $u$ 的任意紧集连同任意固定阶导数同时依概率趋零。特别是
$$
    \mathbb E L_R(u)\longrightarrow e^{-u^{\mathsf T}Vu/2},\qquad
    -\nabla_u^2\log L_R(u)^2\longrightarrow4V
                                      \quad\text{依概率}.
$$
所测的是整面真角，不是生成函数中的有向流。还可保留一整侧远处真记录。令 $m=2^{n-\lfloor\sqrt n\rfloor}$，$\mathcal F_m$ 为时间 $m$ 及其后一切真自旋，或取 $-m$ 及其前一切真自旋。对每个有界连续 $g$，
$$
   \boxed{\qquad
     \mathbb E[g(Z_R)\mid\mathcal F_m]\longrightarrow
                    \mathbb E_{N(0,V)}g
                         \quad\text{于 }L^2 .
       \qquad}                                                       \tag{2}
$$
这里每次只给出一侧。上述 $m/R\to0$。没有推出给定两侧远记录以后的同一断言。

## 平方根态的自相关

先在足够大的关于第零层反射对称的有限自由盒内。记该层真角相对 Haar 概率的平方根密度为 $\Omega$，则
$$
   L_R(u,\theta)=\Omega(\theta+a_u)/\Omega(\theta),
       \qquad \Omega(\theta)=c\,e^{U_0(\theta)/2}D(\theta),
$$
$U_0$ 是面内势，$D$ 为固定面角后任一侧的配分。记 $Q_-,Q_+$ 为两张紧邻该层的整数缝流，均用切向表 $\sum_i u_i f_i(x/R)$。两个因子 $\Omega(\theta\pm a_u/2)$ 相乘，面内耦合乘 $\cos(\nabla_e a_u/2)$，两道时间缝各承受半相位。由 $\sum_e(\nabla_e a_u)^2=O_u(1/M)$，面内改动改变真实配分比至多为 $e^{O_u(1/M)}$ 的乘因子。因此
$$
       \mathbb E L_R(u)= e^{O_u(1/M)}
          \mathbb E_0\exp\left(\frac{\mathrm i(Q_-+Q_+)}{2\sqrt M}\right).
                                                                        \tag{3}
$$
右边为同一未改图的无源流。流守恒把 $Q_--Q_+$ 换成面内切向差分配对，方差至多 $C_u$，因为无源流协方差至多 $\beta_\chi\mathrm{Id}$。由[薄柱版本](local-limit.md#精确到接近一个格步的窗口)，只要各侧及横向余量都至少 $2m$，(3) 趋向 $e^{-u^{\mathsf T}Vu/2}$。

对后面所用的紧性，有任意固定阶的 $L^2$ 导数界，统一于所有 $u$，
$$
             \mathbb E |\partial^\alpha L_R(u)|^2\le C_\alpha .
                                                                        \tag{4}
$$
左边就是 $\Omega$ 在所用各角方向的混合导数平方范数，与 $u$ 无关。由[半图频率 (1)](../screen/boundary.md#半图归一化)得到。也可直接将上一段改为相反的纯虚半角。具体地，对每个固定实表 $b\in\mathbb R^k$ 和固定 $s$，$\Omega(\theta-\mathrm i s a_b/2)$ 的模平方积分，改用 $U_0$ 原权后误差至多为 $e^{O_{b,s}(1/M)}$ 的乘因子。因两半图互为共轭，这一步比较的是正积分。改后正是两道缝施加相同实流偏移的矩母函数。由 Cauchy 和[单缝对数矩](../screen/gauge.md#在一侧加接线)一致有界。按 Parseval 这给 $\Omega$ 在方向 $a_b$ 上 Fourier 指标的一切固定阶矩界，得 (4)。

## 凸性和换元

有与 $R$、外盒大小和实际面角无关的 $C$，使
$$
                         \log L_R(u)+C|u|^2\quad\text{凸}.             \tag{5}
$$
确实，对 $D(\theta+a_u)$ 的角 Hessian，[实角 Hessian 上界 (3)](../../continuity/cumulant.md#四阶张量)使负对数的二阶导不超过所有面角对齐时的值。在对齐时把该层拆为各自的钉扎标签，按[钉住单缝一侧 (3)、(4)](../screen/gauge.md#在一侧加接线)，未除 $\sqrt M$ 的横向表的二阶代价至多 $C_b\log R$。面内项只需有界的梯度平方和。对每个单位 $b$ 上述常数一致，故有 (5)。

对任意 $p\ge1$，由 (5) 及 $L_R(0)=1$，
$$
       L_R(u)^p\le e^{C p(p-1)|u|^2} L_R(pu).
$$
右侧期望至多为前面的常数。再由
$L_R(u)\ge \exp(u\cdot Z_R-C|u|^2)$，知 $Z_R$ 有一致的高斯尾。

说明这些论证能用在无限平面。固定 $R$，给出外部于第零层的两张相邻层及支撑外面角后，$L_R(u)^2$ 在只给第零层时可写成局部 Gibbs 密度比的条件均值。被平均的密度比和任意固定阶参数导数在固定 $R$ 的紧参数集上有界，且密度比有严格正下界。这给无限面上光滑严格正的版本。对有限对称盒的极限，由[平方根态的局部迹范数收敛](../../ising-ii/plane.md#结论和证明来源)，任意连续局部面函数 $g$ 的 $\mathbb E[g L_R(u)]$ 收敛，因为相应算子是有限支撑的乘法和旋转。又 $\mathbb E L_R(u)^2=1$ 在极限前后相同。将无限面 $L_R(u)$ 在 $L^2$ 用局部连续函数逼近，同一函数在足够大盒中有同等精度。故有限参数组联合收敛，也能连同有限多个不在该层上的连续自旋函数一起取极限。由 (4) 在参数紧集作 Sobolev 紧嵌入，连同各阶导数的紧性成立；(4) 在极限中由下半连续保留，(5) 也保留。这一步亦可先取有限横截面上的平稳时间极限，再沿充分大时间长度的对角列送横截面趋于无穷。

现在送 $R\to\infty$。由 (4) 和 (5)，$L_R$ 在局部光滑拓扑紧，子列极限 $L$ 严格正。正性可用上面有一致尾界的 $Z_R$ 和 (5) 的切线下界。平移换元给
$$
       \mathbb E\left[L_R(s)^2 F\big(L_R(\cdot+s)/L_R(s)\big)\right]
                                       =\mathbb E F(L_R).
$$
由正性和高矩，极限仍对有界连续 $F$ 满足，再按测度相等扩到非负 Borel 函数。由 (3) 和一致可积性，$\mathbb E L(u)=e^{-u^{\mathsf T}Vu/2}$。于是[正似然刚性](rigidity.md#多参数)确定全部子列极限。取对数和一阶导数得 (1)，余项在任意子列极限恒为零，故为依概率收敛。得分二阶矩用一致高斯尾即可。

## 一整侧的真实记录

先在有限横截面的平稳时间柱上计算。$P$ 为真实层的零场归一传递，$U_u$ 为旋转 $a_u$，$P\Omega=\Omega$。用[真实层的移缝](rotation.md#移到真实层)和[模长支配 (4)](domination.md#倾斜传递中的一个真实时间缝)，得到
$$
              \|P^m U_u P^m\|\le e^{-u^{\mathsf T}Vu/2}+o(1).
                                                                        \tag{6}
$$
这里说明首项常数。单看两端时间键中点之间的 Fourier 矩阵元，固定两端指标后，用 (1) 的模长支配去掉两端整数荷。所得系数是 $2m-1$ 张完整层、中央层横边乘 $\cos(\nabla_e a_u/2)$ 后的无源两缝特征函数，余下矩阵元逐项至多为未改核的相应元。中央层余弦对大 $R$ 非负，改回原边强时特征函数只多 $e^{O_u(1/M)}$ 的因子，因为分子和分母都是真实相位配分。按 (3) 中的同一估计及薄柱中心极限，该特征函数为 $e^{-u^{\mathsf T}Vu/2}+o(1)$，一致于足够大的横截面，得 (6)。

在真实层 Markov 空间上，$\mathbb E[L_R(u)\mid\mathcal F_m]$ 的平方范数就是 $\|P^m U_u\Omega\|^2$。其范数由 (6) 控制，均值却由 (3) 达到同一极限，故
$$
      \mathbb E[L_R(u)\mid\mathcal F_m]
                        \longrightarrow e^{-u^{\mathsf T}Vu/2}
                           \quad\text{于 }L^2 .                       \tag{7}
$$
要取无限横截面，只需对任意实的有界连续局部未来函数检验 (6) 的范数上界，利用上面的局部近似送到全格，再取上确界。过去一侧由反射相同。

最后，(1) 及高斯尾把 (7) 改写为 $\mathbb E[e^{u\cdot Z_R}\mid\mathcal F_m]\to e^{u^{\mathsf T}Vu/2}$ 于 $L^2$。给定 $\mathcal F_m$ 后独立抽取两份 $Z_R$，它们的联合矩母函数于是趋向两个独立正态的矩母函数。由一致指数矩界取极限，得条件积及单份均值的极限，等价于 (2)。
