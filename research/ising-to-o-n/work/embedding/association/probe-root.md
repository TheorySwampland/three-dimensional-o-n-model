# 任意平面场下的协方差与单份根闭迹触面界

本页用[自适应 Wick 泛函](probe-wick.md)证明[两探针判据 (2)](two-probe.md#三种写法)在完全正协方差下成立。配合[高斯径向矩](vertex-disk.md)，得到任意有限铁磁 XY 图和任意实平面外场下的混合协方差界。特别地，[普通根闭迹触面界](disc.md#树状半图上的比较)推广到有任意内部圈的反射图。以下为研究推导，待独立复核。

## 实方向的二阶导数

取中心圆复高斯 $\xi$，其协方差矩阵 $C$ 为实完全正矩阵，即 $C=AA^{\mathsf T}$ 且 $A$ 逐项非负，可以是长方形。允许 $C$ 奇异。对有限指标集 $V$ 上的任意复平移 $h$ 写
$$
 p=\prod_{i\in V}(\xi_i+h_i),\qquad
 p_S=\prod_{i\in V\setminus S}(\xi_i+h_i),\qquad
 f(h)=\|p\|^2=\mathbb E|p|^2 .
$$
内积在第一项共轭。记
$$
 K_{ij}=\sum_{\gamma:i\to j} C_\gamma\|p_{V(\gamma)}\|^2 ,
$$
其中 $\gamma$ 是无重复顶点的有向路，$C_\gamma$ 为沿路边权 $C_{ab}$ 之积，$V(\gamma)$ 包含两端。$i=j$ 时只计长度零的路，$K_{ii}=\|p_{\{i\}}\|^2$。对任意 $d,e\in\mathbb C^V$，记 $\partial_d$ 为将 $h$ 沿 $d$ 作实参数变动时的导数。若 $f>0$，则
$$
 \boxed{\qquad f\,|\partial_d\partial_e\log f|
                  \le 2\sum_{i,j}|d_i|\,|e_j| K_{ij} .\qquad}                 \tag{1}
$$
取 $d,e$ 分别支在两个探针上就是两探针判据。

令
$$
 u=\partial_d p,\quad v=\partial_e p,\quad w=\partial_d\partial_e p,\quad
 a=\operatorname{Re}\langle p,u\rangle/f .
$$
对全纯多项式 $p,u-a p$ 用[自适应 Wick 泛函](probe-wick.md)。所得随机复线性泛函 $\lambda$ 满足
$$
 \mathbb E_\lambda \overline{\lambda(g)}\lambda(k)=\langle g,k\rangle,\qquad
 \operatorname{Re}\big(\overline{\lambda(p)}\lambda(u)\big)
                                      =a|\lambda(p)|^2\quad\text{几乎处处}.
$$
这里第一个等式对一切所需多项式同时成立，第二个等式只指定这一对。该文的匹配路径展开还给出
$$
  \mathbb E_\lambda|\lambda(p)\lambda(w)-\lambda(u)\lambda(v)|
                             \le\sum_{i,j}|d_i|\,|e_j|K_{ij}.                \tag{2}
$$
把 $\lambda(p),\lambda(u),\lambda(v),\lambda(w)$ 分别记为 $P,U,V',W$。有逐样本不等式
$$
 \left|\operatorname{Re}\left(
        \bar U V'+\bar P W-2a\bar P V'\right)\right|
                       \le |PW-U V'| .
$$
确实，在 $P\ne0$ 时，$\bar U-2a\bar P=-\bar P U/P$，所以左边等于
$|\operatorname{Re}((\bar P/P)(PW-UV'))|$。在 $P=0$ 时直接用
$|\operatorname{Re}(\bar U V')|\le|U V'|$。又
$$
 \frac f2\,\partial_d\partial_e\log f
   =\operatorname{Re}\left(
      \langle u,v\rangle+\langle p,w\rangle-2a\langle p,v\rangle\right).
$$
对逐样本不等式取期望，使用 (2) 即得 (1)。此步无需对随机分母作可积性假设。

## 任意有限铁磁 XY 图

设 $s_i$ 为单位圆自旋，先验独立均匀，作用为
$$
     \frac12\sum_{i,j}J_{ij}s_i\cdot s_j+\sum_i h_i\cdot s_i ,
$$
$J$ 实对称、逐项非负、零对角，$h_i\in\mathbb R^2$ 任意。记配分为 $Z$，Gibbs 律为 $\mu$。在实向量配对展开中插入 $s_i\cdot s_j$，只保留所插两腿在不使用外场腿的情况下相连的项，除以 $Z$，记为 $U_{ij}$。若 $i=j$，这就是[固定镜面下的 $U$](disc.md#条件于镜面)。则
$$
 \boxed{\qquad
    |\operatorname{Cov}_\mu(v\cdot s_i,w\cdot s_j)|
                      \le \tfrac12 U_{ij}
                    \quad (|v|=|w|=1).
 \qquad}                                                                   \tag{3}
$$
特别 $U_{ij}\ge0$，尽管逐项的实向量配对权可能有符号。

具体地，令 $e_i$ 为顶点指标空间的标准基。加一条形式正交轴，沿该轴的外场为 $\rho=t e_i+t'e_j$。每个外场内积从 $h_k\cdot h_l$ 改成 $h_k\cdot h_l+\rho_k\rho_l$，所有内部闭圈迹和点积分的分母保持二维，记所得配分为 $Z^\perp(\rho)$。则
$$
        \partial_t\partial_{t'}\log Z^\perp\big|_0=\tfrac12 U_{ij}.          \tag{4}
$$
事实上单腿项为零。两腿项中它们只能彼此相连，连起来时指定了一个方向，原插入中对方向求和的因子为二。此计算也允许两腿同址。

取充分大的整数 $m$，在真实模型与形式模型中都把自旋半径的平方改取独立的 Gamma 律，形状 $m+1$，率 $m$，得到 $Z_m,Z_m^\perp$。取
$$
     C=(m I-J/2)^{-1},\qquad
     A=m^{-1/2}\sum_{r\ge0}\binom{2r}{r}
                 \left(\frac{J}{8m}\right)^r .
$$
则 $C=AA^{\mathsf T}$，$A$ 逐项非负。对每点取 $m$ 个有编号克隆，记投影为 $\pi$。取
$$
   C^\#_{ab}=C_{\pi(a),\pi(b)},\qquad h_a^\#=(Ch)_{\pi(a)}/2 .
$$
$C^\#$ 的完全正分解只需重复 $A$ 的行。把平面向量认同为复数，在 (1) 用 $C^\#,h^\#$ 定义 $f,K$，此处 $f>0$。由[高斯径向矩公式和克隆展开](vertex-disk.md)，
$$
    Z_m=\mathrm{const}\; e^{h^* C h/4} f(h^\#).
$$
正的常数与外场无关。沿实平面方向 $v$ 变动 $h_i$ 时，克隆平移的改变量为
$d_a=v C_{\pi(a),i}/2$。对 $h_j$ 沿 $w$ 同理。故 (1) 给
$$
 |\partial_{h_i,v}\partial_{h_j,w}\log Z_m|
   \le \frac{C_{ij}}2
          +\frac1{2f}\sum_{a,b} C_{\pi(a),i} C_{\pi(b),j} K_{ab}
   =\partial_t\partial_{t'}\log Z_m^\perp\big|_0 .                           \tag{5}
$$
最后的等号可由[有向圈和路](vertex-disk.md#有向圈和路)逐项核对。形式场给高斯指数前因子的附加项为 $\rho^{\mathsf T}C\rho/4$。在克隆的平方自由系数中，外场内积多出
$(C\rho)_{\pi(a)}(C\rho)_{\pi(b)}/4$。取两次导数正好抽出一条有向路，余下克隆的配分为 $\|p_{V(\gamma)}\|^2$。两种放置导数的方式求和，利用 $K_{ab}=K_{ba}$ 即得 (5)。

让 $m\to\infty$。真实与形式配分的固定阶导数均按[径向矩逼近](vertex-disk.md#高斯径向矩)收敛。具体地，在参数复紧集上用各外场分量和所有内积的模的共同上界控制展开，总和至多 $c_1\exp(c_2\sum_i R_i)$，其中 $R_i$ 为半径平方。充分大的 $m$ 上该上界二阶矩一致有界，且各 $R_i$ 依概率趋于一。由紧集收敛和 Cauchy 公式亦可对导数传极限。两配分在求导点都趋于 $Z>0$。由 (4)、(5) 得 (3)。

## 反射图

在有限零场铁磁 XY 图上设 $S$ 是公共镜面，去掉后两半互为反射且彼此无边。允许 $S$ 上有铁磁相互作用。取左内点 $x$，镜像为 $x'$，令 $z_j=e^{\mathrm i\theta_j}$。单份有向流在 $x$ 加两枚相反标签并均匀配对，记其根闭迹触及 $S$ 的概率为 $P_x(S)$。则
$$
 \boxed{\qquad P_x(S)^2\le \langle z_x^2\bar z_{x'}^{\,2}\rangle .\qquad}    \tag{6}
$$
条件于 $S$ 上的自旋，左半得到某组实平面外场。写 $\mu$ 为左侧条件律，
$\Psi=\mu(z_x^2)$。取与 $\mu(s_x)$ 正交的单位方向 $v$。由 (3) 及
$\mu(s_xs_x^{\mathsf T})$ 的最小特征值，
$$
    \frac{1-|\Psi|}{2}\le
       \mu((v\cdot s_x)^2)=\operatorname{Var}_\mu(v\cdot s_x)
                           \le \frac{U_{xx}}2 .
$$
按镜面边缘律取期望，由[条件配对和反射的两个恒等式](disc.md#条件于镜面)，
$$
 P_x(S)=1-\mathbb E_S U_{xx}
      \le\mathbb E_S|\Psi|
      \le(\mathbb E_S|\Psi|^2)^{1/2}
      =\langle z_x^2\bar z_{x'}^{\,2}\rangle^{1/2}.
$$
以上只需真实平面场处的二阶变分。(6) 不依赖于对秩三形式 Gram 矩阵证明整个圆盘内的对数凹性。
