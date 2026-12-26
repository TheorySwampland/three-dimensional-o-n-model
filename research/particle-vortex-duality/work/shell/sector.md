# 指定整数通量的有限图磁矩

**研究推导，待复核。** 有限铁磁 XY 图，两端场 $u,v\ge0$，$h=u+v$，曲率 $T=u^{\mathsf T}K_hv>0$。端点另写成两枚自由幽灵点 $U,V$，边强分别为 $u_i,v_i$。$U,V$ 自身不受外场。本文的整数荷指两枚幽灵点的散度。没有先送柱长，也不把它看作无穷柱的首投影。

## 结论

以 $\langle\cdot\rangle_{\rm g}$ 表示增广零场图，$z_i=e^{\mathrm i\theta_i}$。对任意顶点列 $I=(i_1,\ldots,i_n)$ 及符号 $\sigma_a\in\{\pm1\}$，置
$$
 \begin{aligned}
    B_\sigma&=\prod_a z_{i_a}^{\sigma_a}
                             z_U^{-\sum_a\sigma_a},\\
    C_Q(\sigma)&=
        \frac{\langle B_\sigma(z_V\bar z_U)^Q\rangle_{\rm g}}
             {\langle (z_V\bar z_U)^Q\rangle_{\rm g}} ,\\
    P_I&=2^{-n}\sum_{\tau\in\{\pm1\}^n}
        \left(\sum_a\tau_a\right)^2
                            \Big\langle\prod_a z_{i_a}^{\tau_a}\Big\rangle_h.
 \end{aligned}
$$
$P_I$ 只看原纵场图。按[磁词展开](factorial.md#任意纵向词)，它是在纵向插入 $\prod_a X_{i_a}$ 下，直接配到场端的插入腿数积分。对任意固定 $0<\delta<2$、$n\ge1$，存在 $C_{n,\delta}$，使所有整数 $1\le |Q|\le(2-\delta)T$ 满足
$$
 \boxed{\begin{aligned}
  0\le \tfrac12[C_Q(\sigma)+C_{-Q}(\sigma)]-C_0(\sigma)
      &\le C_{n,\delta}\frac{Q^2}{T^2}P_I ,\\
  |C_Q(\sigma)-C_0(\sigma)|
      &\le C_{n,\delta}\frac{|Q|}T P_I .
 \end{aligned}}                                                     \tag{1}
$$
各 $C_Q$ 都为非负实数。第一行下界是 Ginibre。第二行保留了方向。

例如 $I=(i,j)$，$P_I=2M_{ij}$，$M_{ij}=\langle\cos(\theta_i+\theta_j)\rangle_h$。对普通边 $ij$ 取 $\sigma=(+,-)$，指定散度下该边净流均值的绝对值是 $J_{ij}|C_Q-C_{-Q}|/2$，故
$$
                |\mathbb E_Q I_{ij}|
                     \le C_\delta J_{ij}|Q|M_{ij}/T .                \tag{2}
$$
将 $Q$ 固定为一也保留 $1/T$。靠近自由图二点时，第一行的误差按同号二荷而非普通二点支付。

## 荷系数的相邻比

用 $F(c)$ 表相对角余弦为 $c$ 的配分，$H(c)=F(c)/F(1)$。写 $r_j$ 为 $H(\cos\varphi)$ 的第 $j$ 个 Fourier 系数，$R_j=r_j/r_0$。于是
$$
      R_j=\langle (z_V\bar z_U)^j\rangle_{\rm g}.
$$
由[角乘积分解 (3)](../../../ising-to-o-n/work/lee/phase/angle.md#相对转角的零点)，$r_j$ 是若干独立对称增量之和的概率或这种概率的极限。每个增量以概率 $b_i/2$ 各取 $\pm1$，其余为零，$b_i\le1/2$，$\sum b_i$ 在极限为 $T$。各增量的分布对数凹，卷积仍对数凹。例如对相应双边 Toeplitz 矩阵用二阶子式非负和 Cauchy–Binet 即可。故 $r_j$ 对称、对数凹且在非负半轴不增。

对 $j\ge1$ 有
$$
         \big[T-(j-1)/2\big]r_{j-1}\le (T+2j)r_j .                 \tag{3}
$$
先在有限乘积上用它自己的总方差。记去掉第 $i$ 枚增量后的概率为 $d^{(i)}_j$，则
$$
           jr_j=\tfrac12\sum_i b_i(d^{(i)}_{j-1}-d^{(i)}_{j+1}).
$$
固定 $i$，暂省其上标。由三项卷积及 $d_j$ 的对称单调性，
$$
  r_{j-1}-r_j\le d_{j-1}-d_{j+1}
                           +\tfrac14(d_{j-2}-d_j).
$$
$j=1$ 时左邻的负下标用对称性。乘 $b_i$ 求和即得 (3)，再取极限。于是对 $1\le j\le(2-\delta)T$，
$$
      1\le r_{j-1}/r_j\le 1+C_\delta j/T .
$$
对数凹性给所有 $l\in\mathbb Z$ 的同一条上切线
$$
               R_{j+l}/R_j\le e^{-l\log(r_{j-1}/r_j)}.
$$
对 $j<0$ 用对称性。因此对 $|l|\le n$ 及 (1) 中的 $Q$，
$$
 \begin{aligned}
   R_{Q+l}/R_Q-1
         &\le C_{n,\delta}|Q|/T,\\
   \frac{R_{Q+l}+R_{Q-l}}{2R_Q}-1
         &\le C_{n,\delta}(Q/T)^2 .                                \tag{4}
 \end{aligned}
$$
第一式只取上界。另由 $1-\cos(l\varphi)\le l^2(1-\cos\varphi)$ 和[首谐波下界](../../../ising-to-o-n/work/lee/phase/angle.md#定理)，
$1-R_l\le 2l^2/(T+2)$。最后有
$$
                     r_0\asymp (1+T)^{-1/2}.                         \tag{5}
$$
上界将 $H(\cos\varphi)$ 用 $\exp[-T(1-\cos\varphi)]$ 控制。下界只在零角附近 $|\varphi|\le(1+T)^{-1/2}$ 使用乘积和 $\log(1-x)\ge-2x$。

## 接场腿权下的大幅降损

在[插入路测度](word.md#一枚纵向词) $\nu_I$ 中，先抽出所有涉及插入腿的路，余振幅记作 $a$。余图按相同记号加上标 $a$，例如 $T_a,H_a,r^a_j,R^a_j$。令 $r_u,r_v$ 为插入腿直接接两类场端的数目，$r=r_u+r_v$，故 $P_I=\int r\,d\nu_I$。这里 $r$ 及带标签下标的 $r_u,r_v$ 是路数，带整数下标的 $r_j$ 是角系数。

有只依赖 $n$ 的正常数 $\eta,C$，使
$$
       \int r\,\mathbf1_{\{T_a\le T/4\}}\,d\nu_I
                                  \le C e^{-\eta T}P_I .             \tag{6}
$$
为此将 $v$ 端转到 $\varphi$，$c=\cos\varphi\in(0,1)$ 固定充分接近一。在这一模型里读插入
$$
   -\partial_t^2\big|_0\prod_{a'=1}^n\cos(\theta_{i_{a'}}-t).
$$
其整数角余弦系数为 $2^{-n}(\sum\tau_{a'})^2\ge0$。由[任意相位的比较](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)逐项添加这些整数角作用，此插入的平均至多为对齐值 $P_I$。该比较对整数角形式的适用性见[一次增边](word.md#一次增边)。另一方面，在插入路给定以后，$t$ 的因子为 $(\cos t)^{r_u}\cos(\varphi-t)^{r_v}$，故负二阶导数为
$$
               r c^{r_v}-r_v(r_v-1)(1-c^2)c^{r_v-2}
                              \ge \tfrac12 r c^n
$$
只要 $(n-1)(1-c^2)/c^2\le1/2$。这样就有
$$
                \int r\,H_a(c)/H(c)\,d\nu_I\le2 c^{-n}P_I .
$$
由角乘积，$H_a(c)\ge e^{-2(1-c)T_a}$，$H(c)\le e^{-(1-c)T}$。代入目标事件即得 (6)。该论证保留了接场腿权，即使 $P_I$ 比整个词的质量小任意倍也适用。

结合 (5)、(6)，分 $T_a\le T/4$ 和其余部分可得
$$
 \int r\,\frac{r^a_0}{r_0}\,d\nu_I\le C_n P_I,\qquad
 \int r\,\frac{r^a_0}{r_0}\,\frac{d\nu_I}{T_a+2}
                                  \le \frac{C_n P_I}{1+T}.           \tag{7}
$$
两式均无需把所有路的余曲率控制在原曲率附近。

## 保留全部外腿的方向

沿 $\nu_I$ 给每枚插入腿换成 $z_{i_a}^{\sigma_a}$。互配的两枚插入异号时给二，同号时给零。直接接到场端 $V$ 的插入给 $e^{\mathrm i\sigma_a\varphi}$，接到 $U$ 给一，已把 $U$ 固定为零角。写 $w$ 为各次互配因子的乘积，$l$ 为接到 $V$ 的符号和，有 $0\le w\le2^{n/2}$、$|l|\le r\le n$。于是按实际配偶展开，
$$
         C_Q(\sigma)=\int w\,\frac{r^a_0}{r_0}
                        \frac{R^a_{Q+l}}{R_Q}\,d\nu_I .              \tag{8}
$$
这里对 $Q=0$ 同样适用。由增广零场图上的 Ginibre，每个整数 $j$ 都有 $R^a_j\le R_j$。故 (8) 减去零通量式以后，$l=0$ 的项全部非正。对其余项，
$$
   \frac{R^a_{Q+l}}{R_Q}-R^a_l
      \le (R_{Q+l}/R_Q-1)+(1-R^a_l)
      \le C_{n,\delta}|Q|/T+ 2n^2/(T_a+2).
$$
因 $l\ne0$ 时 $r\ge1$，用 (7) 即得 (1) 第二行所需上界。对有向量的下界，用和的非负差与反向量的上界。平均 $Q,-Q$ 后由 (4) 把首项换成 $C_{n,\delta}(Q/T)^2$。若 $Q^2\ge T$，第二项按 (7) 已可吸收。

若 $Q^2<T$，由 (3) 逐项相乘得 $R_Q\ge c_\delta>0$。在余图相对角的概率律 $H_a(\cos\varphi)d\varphi/(2\pi r^a_0)$ 下，
$$
 \begin{aligned}
 \frac{R^a_{Q+l}+R^a_{Q-l}}{2R_Q}-R^a_l
   &\le\frac{\operatorname{Cov}_a(\cos Q\varphi,\cos l\varphi)}{R_Q}\\
   &\le C_\delta Q^2 l^2\,\mathbb E_a(1-\cos\varphi)^2
    \le C'_\delta Q^2 l^2/(1+T_a)^2 .
 \end{aligned}
$$
首步用 $R_Q^a\le R_Q$，末步用 (5) 及高斯上界。按 (7) 的同一分法，将第二个分母 $(T_a+2)$ 和右边 $(1+T)$ 都改成平方仍然成立。故代入 (8) 即得 (1) 第一行的精确二次因子。式 (2) 再按一条边的正反箭头各抽取一枚即可。

## 对柱的限制

若选原格柱上任一割面，指定通量逐图给有向和 $Q$，于是 (2) 要求该面上的 $\sum J_{ij}M_{ij}\gtrsim T$。若另有[弱场同号点裂](../../../ising-to-o-n/work/xy-cft/amplitude/split.md#结论)，任一中段邻点对满足 $M_{ij}\lesssim w^2 d_s$，便有 $T\lesssim R^2 w^2d_s$。单张平面仍需付面积。这里的进展在于能在同一段指定整数荷下读全部固定阶磁词，尚未由此得到柱曲率的一致上界。
