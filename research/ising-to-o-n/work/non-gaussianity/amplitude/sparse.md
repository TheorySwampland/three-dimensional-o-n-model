# 逐点读平方振幅，普通链时间的倒数精度可以渐近无信息

**研究推导，待复核。** 以下允许任意固定整数 $2\le N<\infty$，不要求磁场 Wick 性、条件角方差集中或增边符号。报告可以是没有额外背景的 Poisson 计数。

## 有限图判据

有限零场铁磁 $O(N)$ 球面图，半径一。取 $1\le d<N$，置
$$
       a_i=\sum_{j=1}^d(s_i^j)^2,\qquad p=d/N,\qquad
       \Xi_{ij}=\operatorname{Cov}(a_i,a_j).
$$
令 $I$ 为观测窗，$m>0$ 为一列单位。假定沿图列
$$
        \sum_{i,j\in I}\Xi_{ij}=O(m^2),\qquad
        \sum_{i,j\in I}\Xi_{ij}^2=o(m^2).                            \tag{1}
$$
给定原图样本后独立抽 $K_i\sim\mathrm{Pois}(v_i a_i)$，$0\le v_i\le T/m$，$T$ 固定但任意大。以各点独立 $\mathrm{Pois}(v_i p)$ 的律 $\nu$ 为参考，记条件报告密度为 $\ell_a$。则
$$
  \boxed{\qquad
     \sup_{|H|\le1}\,
       \int\left|\mathbb E[H\ell_a(k)]-\mathbb E H\right|d\nu(k)
                       \longrightarrow0 .
       \qquad}                                                      \tag{2}
$$
$H$ 可用报告以前的全部原始资料，给定这些资料时报告仍须只经由 $a$ 抽取。结论对剂量表一致。也可用各点独立的实高斯报告 $\sqrt{v_i}(a_i-p)+Z_i$，以纯噪声为参考律。

取 $H=1$ 得报告本身全变差趋于参考律。一般 $H$ 的后验均值相对原均值在真实报告下 $L^1$ 趋零，仍对 $H$ 一致。有一致可积性的 $H$ 族可先截断。若有一致有界的 $r$ 阶矩，$r>1$，则在 $1\le q<r$ 下还有 $L^q$ 收敛，可对逐步报告的全部前缀取上确界。确实从最大剂量的计数给各事件独立均匀时刻，或对高斯终值另抽布朗桥，即可模拟总剂量逐点不超过上界的自适应报告，再用条件期望收缩及 Doob 不等式。这里没有对读完以后挑选的 $H$ 取随机上确界。

## 给定无色圈的独立染色

写 $D_i=a_i-p$。存在不读颜色的资料 $\omega$ 和半正定矩阵 $C(\omega)$ 使
$$
  \mathbb E[D\mid\omega]=0,\qquad
  0\le C_{ij}\le1,\qquad \mathbb E C_{ij}\le C_N\Xi_{ij},\qquad
  \mathbb E[e^{h\cdot D}\mid\omega]\le e^{h^\top C h/2}
                         \quad(h\in\mathbb R^I).                     \tag{3}
$$
比较[单色圈汤](../zeroedge/contrast.md#证明两色差)及 [Yang 的固定占时与独立染色，第 1、2 节](https://arxiv.org/pdf/2611.04908#page=2)。以下直接用有限图配对。

展开边指数作普通实色配对，无外腿。先忘掉圈颜色，每圈给权 $N$，再给每个圈独立选取均匀颜色。若点 $i$ 上共有 $k_i$ 个接合，给它们每个形状一，另给一个余量形状 $N/2$，独立于颜色按 Dirichlet 分配总质量一，不同点独立。写 $L_{i\gamma}$ 为属于圈 $\gamma$ 的份额之和，$s_i^*$ 为余量。将各圈及份额留作 $\omega$。条件于这些资料，
$$
       a_i=\sum_\gamma L_{i\gamma}\xi_\gamma+s_i^* \eta_i ,
$$
其中 $\xi_\gamma$ 独立 Bernoulli$(p)$，$\eta_i$ 独立 Beta$(d/2,(N-d)/2)$，两族相互独立。的确给定各边副本的实色后，每点各色出现次数为偶数，若第 $a$ 色为 $2k_{ia}$ 次，则平方坐标的先验乘积幂后变成参数 $k_{ia}+1/2$ 的 Dirichlet。对每色实际有 $(2k_{ia}-1)!!$ 种接合，等权补上配对即为上述无色圈再染色。把余量拆成 $N$ 个形状 $1/2$ 的份额并归到各色，恰好得到同一 Dirichlet 律。这是平方坐标的正表示，若另需原始资料，可在给定振幅后按其真实条件律抽取。

取
$$
          C_{ij}=\sum_\gamma L_{i\gamma} L_{j\gamma}
                           +\mathbf1_{i=j}(s_i^*)^2 .
$$
条件协方差只将两项分别乘以 $p(1-p)$ 与 $\operatorname{Var}(\eta_i)$，两数均严格正。由独立和的有界变量指数矩界得 (3)。因而 $\mathbb E\operatorname{tr} C^2\lesssim_N m^2$。

## 把大特征方向先截掉

在独立两份 $D,D'$ 上，直接逐点积分有
$$
       \int\ell_a\ell_{a'}\,d\nu=\exp(D^\top B D'),\qquad
                 B=\operatorname{diag}(v_i/p).
$$
高斯报告时只将 $B$ 换成 $\operatorname{diag}(v_i)$。置 $z=B^{1/2}D,\ A=B^{1/2}C B^{1/2}$。由 (1)、(3)，
$$
        \mathbb E(z\cdot z')^2=o(1),\qquad
                    \mathbb E\,\operatorname{tr} A^2=O_T(1).
                                                                    \tag{4}
$$
不能仅凭前式对指数取期望，也不假设 $\|A\|$ 始终小于一。

对任意 $\epsilon>0$ 先固定大 $L$，使 $\Pr(\|A\|_{\rm HS}>L)<\epsilon$。设 $P$ 是 $A$ 对应特征值至少 $\delta$ 的谱投影，$\delta>0$ 是充分小的绝对常数，置 $z_1=Pz,\ z_0=(1-P)z$。条件次高斯给
$$
    \mathbb E[\|z_1\|^2\mid\omega]\le
                          \operatorname{tr}(PA)\le L^2/\delta
                            \qquad(\|A\|_{\rm HS}\le L).
$$
故可再取固定 $M$，使
$$
       E=\{\|A\|_{\rm HS}\le L,\ \|z_1\|\le M\},\qquad
                          \Pr(E^c)\le2\epsilon .
$$
两份各自独立作这项限制。设 $A_0=(1-P)A$。则
$$
         \mathbb E[\mathbf1_{E\cap E'}\exp(2 z\cdot z')]
                       \le C_{L,M}<\infty .                         \tag{5}
$$
为证，$z_1\cdot z'_1\le M^2$。对另三项用 Hölder，各以六作为指数系数。对 $z_1\cdot z'_0$ 可保留第一份限制、去掉第二份的 $\|z'_1\|\le M$ 后应用条件次高斯，费用至多 $\exp(18\delta M^2)$，反向项相同。对 $z_0\cdot z'_0$ 去掉两个高投影的限制，条件于 $\omega,\omega'$，先对 $z_0$ 积分，再用独立标准高斯 $G$ 得
$$
 \mathbb E e^{6z_0\cdot z'_0}
     \le\mathbb E e^{18(z'_0)^\top A_0 z'_0}
     \le\mathbb E_G e^{18G^\top A_0^{1/2} A'_0 A_0^{1/2}G}.
$$
最后一步把中间式写成对 $6G^\top A_0^{1/2}z'_0$ 的指数积分，再对第二份用 (3)。矩阵 $A_0^{1/2}A'_0 A_0^{1/2}$ 的算子范数至多 $\delta^2$，迹至多 $L^2$。取 $36\delta^2<1/2$，高斯积分有只依 $L$ 的上界，故得 (5)。这一步不要求两份的谱投影一致。

于是 (4)、(5) 给
$$
     \mathbb E[\mathbf1_{E\cap E'}|e^{z\cdot z'}-1|]=o(1).
$$
对原变量 $\mathbf1_E H$ 的报告密度减其均值，在参考律中取平方范数，由两副本公式上控为此 $o(1)$。换成 $L^1$ 范数，恢复删去的两端各付至多 $2\epsilon$，再令 $\epsilon\downarrow0$，即得 (2)。

## 二荷快速增长的格点应用

在[三维磁化率端点](../../continuity/endpoint.md)，令 $K(x)=\langle z_x^2\bar z_0^2\rangle$，$b_R^2=K(Re_1)$，$m_R=R^3 b_R$，$z_x=s_x^1+\mathrm i s_x^2$。若在某列有
$$
         \sum_{Q_R}K\lesssim R^3 b_R^2,\qquad R^3 b_R^2\to\infty ,
$$
则对 $I\subset Q_{C R}$ 可以取 $m=m_R$。的确 $\Xi_{ij}=d(N-d)K(i-j)/(4N)$，由内部旋转和平方和恒定。固定倍放大用[二点盒和与轴值](../../large-charge/tensorhardy.md#轴值和与盒内和)。$\sum_x K(x)^2<\infty$ 由 $K(x)\lesssim G(x)^2$ 和 $G(x)\lesssim(1+|x|)^{-1}$。先固定 $R$ 再送偶周期长度趋于无穷，在每个 $R$ 可以把有限盒误差取得足够小。特别可以用任意 $3/2<\gamma<2$ 的 $R^3 b_R$ 关于 $R^\gamma$ 的二进历史纪录，此时后一发散由纪录定义得到。

对固定阶的磁窗矩测试及其它一致可积的自旋量，故可用上述精度的逐点 Poisson 读数而仍保留真空期望。此结论也可用于振幅条件角度矩表。不能因此把被要求不经过已报告接合的指定开链直接替换成完整磁二点。即使报告本身近乎纯噪声，删去的也是同一条开链所用的接合，存活质量可以显著变小。
