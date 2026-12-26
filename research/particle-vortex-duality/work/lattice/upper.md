# 普通齐次模型的带荷格步质量趋零

**研究推导，待复核。** 在 GG 的[共同层中心](../diagonal/period.md)加任意有界物理质量平方改变，先取热力学极限再送格距趋零。由[局部高质量盒](string.md)、单极自能、真空压强的棋盘比较及正转移，在原始普通齐次作用量上得到带荷谱底的格步上界。这里没有换面权、调制周期势或另取冻结极限。

## 结论

固定允许的 $\kappa,\delta_0,e$，记
$$
     \epsilon=\delta_0 5^{-N},\quad g=e\sqrt\epsilon,\quad
           c=g^2/(4\pi^2),\qquad
     m_{\rm b}^2=d_{*,N}+(t-4\kappa)\epsilon^2 .
$$
单点势为 $\kappa g^2 r^4+\tfrac12m_{\rm b}^2r^2$，$d_{*,N}$ 为冻结的中心反项。令 $m_{N,0}=E_{N,0}r_0^2$ 为 $t=0$ 的真空模长平方期望，$G_*=G_{\mathbb Z^3}(0)$。取
$$
                     \Delta_N=g+|m_{N,0}-2G_*| .
$$
由[固定格步极限的识别](../diagonal/counterterm.md)，$\Delta_N\to0$。对任意固定整数 $d\ne0$、固定 $T<\infty$ 和全部 $|t|\le T$，每一周期聚点的[荷 $d$ 谱底](spectrum.md#点源看见整扇区的底)满足
$$
       \boxed{\qquad 0\le M_{d,N}(t)\le C_{d,T}\sqrt{\Delta_N}
                                                  \longrightarrow0 .\qquad}
                                                                    \tag{1}
$$
参数常数可依赖固定的 GG 选数。可限于原有允许环面；用全偶环面时中心的 $m_{N,0}$ 取同一固定层局部均值。下文所需一致压强界用[固定层压强](../gauge/thermal.md#结论)。在 $t=0$ 的有隙选族上还由[中性隙](gap.md#接入有隙选族)有 $M_{d,N}(0)\ge m 5^{-N}/2$。上界 (1) 是**格步**能量，除以 $\epsilon$ 后尚不能给出有界的物理质量。

## 两种齐次质量下的模长

写 $s=m_{\rm b}^2/2$，$\alpha=g^2/2-s$。根据[反项的线性系数](../diagonal/counterterm.md#由局部相互作用限制二次系数)，在固定 $t$ 紧集、充分细的格距上
$$
                  0<\alpha\le C g^2,\qquad
                 g^2/2\le s+2\alpha\le C g^2 .
$$
以下用 $s$ 或 $s+2\alpha$ 作整个二次势系数，在真空记其每站二阶矩为 $m(s)$ 或 $m(s+2\alpha)$。先取足够大的环面，再作热力学上、下极限，所需界为
$$
           m(s)\le 2G_*+C_T\Delta_N,\qquad
                 m(s+2\alpha)\ge 2G_*-C_T g.                      \tag{2}
$$
第一式由[共同加法中心的实源估计 (4)](../gauge/thermal.md#结论)对单点表取两种符号并用 Jensen。具体地 $e\epsilon^2|m(s)-m_{N,0}|\le C_T\epsilon^3$。对固定 $N$ 的任一大量聚点都成立，因真实有限环面已有站点棋盘界，压强取极限不依赖形状。两次比较也可在有限环面保留趋零的附加误差。另需用到逐点的单调性。增加任意位置的二次势不增加任何 $E r_i^2$，将两个模长平方之差放入[和差核](../gauge/duplicate.md#和差核)即得，两个奇次标记使总正弦对数为偶。因此在稍后局部增加质量的真空中，外邻点同样有第一式的上界。

证明第二式。选以原点为中心、半径 $L=\lceil1/g\rceil$ 的原格盒，$n$ 为充分大的环面边长。恢复复标量的角，固定联络和整数面表时可对标量作任意局部规范选取。在该盒内有实链角代表 $B$，满足
$$
                  \sup_{e\ \text{在盒内}}E B_e^2\le C g^2 .         \tag{3}
$$
确实，原实曲率 $F$ 闭，取其去掉三个常数模后的恰当部分的最小原始势，即对面分量作周期均值零 Laplace 逆再取 $d^*$。由[高斯支配](maxwell.md#定理二分出-coulomb-自能)，单链二阶矩至多 $C g^2 G_n(0)\le C' g^2$。谐和平均的方差至多 $g^2/n^3$，在所选盒内可加一个线性势恢复它，只花 $C L^2 g^2/n^3$。所得 $B$ 与原紧联络之差模 $2\pi$ 是盒内梯度，因为各面扭转相同且盒可缩。取生成树选择该规范，盒外任意延拓。此变换在给定规范场时只旋转标量，故不涉及对 $B$ 的导数。

在一个实标量分量上，取这个盒内 Dirichlet 点 Laplace 逆的原点列 $v$，外延零。它非负，$\|D v\|^2=v_0\ge G_*-C/L$，$\sum v_x^2\le C L$，由全格核 $C/(1+|x|)$ 比较。对新规范下的作用量 $S$ 作标量分部积分，
$$
          E(\phi_{0,i}^2)\,E(\partial_v^2 S)\ge v_0^2 .
$$
动能的二阶式相对普通 $\|D v\|^2$ 只多 $2\sum_{xy}v_xv_y(1-\cos B_{xy})$。二次势及四次势的 Hessian 平均由 $C g^2\sum v_x^2$ 控制，这用 (2) 第一式及逐点单调性。按 (3)，$E\partial_v^2 S\le v_0+C g^2 L$。对两个实分量求和即得 (2) 第二式。所有估计均是 $n\to\infty$ 时的一致界。

## 用局部改权比较带荷比值

在[局部高质量盒](string.md#结论)的顶点集 $\Lambda$ 内，依次给二次项加 $j\alpha$，$j=0,1,2$。记三份真空配分为 $Z_j$，相应的带荷配分比为 $z_j(q)$。对未归一的带荷积分用 Cauchy–Schwarz 得
$$
       z_1(q)^2\le z_0(q) z_2(q)\frac{Z_0 Z_2}{Z_1^2},
          \qquad z_2(q)\le e^{-E_q/(2c)} .                          \tag{4}
$$
第二个界对非齐次势也由 Coulomb 分解直接成立。这一保留的 $z_2$ 很重要，不能将它粗略放大到一再扣除自能。

用 $p_n(s)$ 表有限环面上以 $s$ 为齐次二次势系数的每点压强，$m_n(s)=-p_n'(s)$。由 Jensen 和[单点棋盘](../diagonal/response.md#从总压强到小盒)，
$$
\begin{aligned}
     \log(Z_1/Z_0)&\ge-\alpha|\Lambda|m_n(s),\\
     \log(Z_2/Z_0)&\le |\Lambda|\big(p_n(s+2\alpha)-p_n(s)\big)
                               \le -2\alpha|\Lambda|m_n(s+2\alpha).
\end{aligned}
$$
按 (2) 得
$$
            \limsup_{n\to\infty}\log(Z_0Z_2/Z_1^2)
                             \le C_T g^2\Delta_N |\Lambda| .         \tag{5}
$$
这个代价不需要把全轴物理压强上界用于随格距发散的质量。只比较了一段**单侧**割线，两端用 (2)。

取相距 $2W$ 细步的单极对，$z_1$ 上盒内质量平方恰为 $g^2$。由[高斯回路下界 (1)](string.md#结论)、(4)–(5)，在齐次原层的每个热力学聚点上
$$
       -\log C_d(2W)\le
         \frac{E_d(2W)}{2c}+ C_{d,T}
         \left(\frac{1}{g^2 W}+1+\log(1/g)
               +W e^{-b gW}+g^2\Delta_N W^3\right).                \tag{6}
$$
这里 $C_d(l)=z_0(d\delta_0-d\delta_{l e_1})$，$E_d(l)=2d^2(G_*-G(l e_1))$。$W$ 可在各层选取任意充分大有限数，环面在该步之后才送无穷。

## 两个距离相减

$C_d(l)$ 是正转移的矩，故对数凸。$C_d(W)\le\exp(-E_d(W)/(2c))$，$0\le E_d(2W)-E_d(W)\le C_d'/W$。用 (6)，
$$
 \begin{aligned}
     M_{d,N}(t)
       &\le \frac{\log C_d(W)-\log C_d(2W)}{W}\\
       &\le C_{d,T}\left(\frac1{g^2W^2}
              +\frac{1+\log(1/g)}W+ e^{-b g W}
                             +g^2\Delta_N W^2\right).
 \end{aligned}                                                      \tag{7}
$$
取 $W=\lceil g^{-1}\Delta_N^{-1/4}\rceil$。第一、四项至多 $C\sqrt{\Delta_N}$，第三项由指数衰减同样控制，第二项再用 $\Delta_N\ge g$。这证明 (1)。若只对一个距离的裸点源取对数再除以距离，首项会多出整个 $G_*/(cW)$，无法从这里的盒尺度得到趋零上界。
