# 同一张切面上的体温度导数与整层转角

**研究推导，待复核。** 三维各向同性最近邻单位球面，固定有限 $N\ge2$。取第一格轴为时间，固定偶周期横截面 $B$，面积 $A$，先送时间长度至无穷。写 $e_{B,h}$ 为场 $hX$ 中的竖直一键点积均值，$d_B=e_{B,h}-e_{B,0}$。下面给出同一层波函数上的两个算子公式，前一个在大截面极限读出[最近邻响应](budget.md)，后一个读出[穿面曲率](seam.md)。

## 层上的两个算子

单点球面取归一化面积测度。记 $K_\beta$ 为核 $e^{\beta s\cdot t}$ 的积分算子，$D_i$ 为层上第 $i$ 个自旋的负球面 Laplace 算子。令 $L_i$ 为在 $XY$ 平面旋转第 $i$ 个自旋的导数。写
$$
     V_h(s)=\exp\bigg(\beta\sum_{ij\text{ 层内键}}s_i\cdot s_j
                                   +h\sum_{i\in B}X_i\bigg),
  \qquad \mathcal T_h=V_h^{1/2}K_\beta^{\otimes B}V_h^{1/2} .
$$
用 $\lambda_h,\psi_h$ 表示该正核算子的首本征值和归一化严格正首本征函数。取
$$
      G_h=\lambda_h^{-1/2}(K_\beta^{1/2})^{\otimes B}
                                        V_h^{1/2}\psi_h .
$$
$G_h$ 为二范数一的实函数。以下结论不需要预设平方根核的逐点符号。置 $\nu=N/2-1$，
$$
      f_\beta(x)=\beta\partial_\beta
           \log \frac{I_{\sqrt{\nu^2+x}}(\beta)}{I_\nu(\beta)}
                               \quad(x\ge0)
$$
其中 $I$ 是第一类变形 Bessel 函数。对同一 $G_h$ 有
$$
 \boxed{\begin{aligned}
   \beta d_B&=\frac1A\sum_i
     \big[\langle G_h,f_\beta(D_i)G_h\rangle
                 -\langle G_0,f_\beta(D_i)G_0\rangle\big],\\
    J_B(h)&=\frac1A\left\|\sum_i L_i G_h\right\|_2^2 ,
 \end{aligned}}                                                    \tag{1}
$$
$J_B$ 为在相邻层的整张切面加同一转角的负对数配分曲率除以 $A$。零场时整层读数恰为零，单点读数仍须扣去基准。

确实，单点次数 $l$ 的球谐本征值为
$$
     a_l(\beta)=\Gamma(N/2)(2/\beta)^\nu I_{l+\nu}(\beta),
                \qquad x_l=l(l+N-2)
$$
后者是 $D_i$ 的本征值。可用 $z\cdot z=0$ 的 $(z\cdot t)^l$ 作测试，在指数级数中只有第 $l+2k$ 项有贡献。球面偶矩收缩后，$(z\cdot s)^l$ 的系数为
$\sum_{k\ge0}(\beta/2)^{l+2k}/[k!(N/2)_{l+k}]$，即上式；这里 $(a)_j$ 是升阶乘。这些测试张成该阶球谐。全部 $a_l$ 严格正，且有阶乘衰减，允许在 $G_h$ 中作用所有固定阶导数。将一处 $K_\beta$ 换成 $\beta\partial_\beta K_\beta$，首向量夹住的相对变化正是该键的 $\beta e_{B,h}$。用球谐分解，乘子是 $\beta\partial_\beta\log a_0+f_\beta(x_l)$。扣去零场得首行。对转角使用旋转与 $K_\beta$ 交换，整层插入的配分比为
$\langle G_h,\exp(\theta\sum_i L_i)G_h\rangle$。各 $L_i$ 反对称，故得次行。

## 一键的实热核

有正测度 $j_\beta(s)\,ds$ 使
$$
 \boxed{\quad
 f_\beta(x)=\int_0^\infty(1-e^{-s x})j_\beta(s)\,ds,\qquad
  e^{-(\nu^2+\beta^2)s}
        \le 2\sqrt\pi s^{3/2} j_\beta(s)
        \le e^{-\nu^2s}.
          \quad}                                                   \tag{2}
$$
特别地，若 $H_s=\exp(s\Delta_{S^{N-1}})$ 是单个球面上的热半群，取实际竖键的两端 $s_0,s_1$，令
$$
      Z_h(s)=\mathbb E_{\beta,h}\left[
        e^{-\beta s_0\cdot s_1}
                 (H_s F_{s_1})(s_0)\right] ,
$$
其中 $F_{s_1}(u)=e^{\beta u\cdot s_1}$。零场取偶周期极限。则
$$
       \boxed{\qquad
          \beta d(\beta,h)=\int_0^\infty
                       [Z_0(s)-Z_h(s)] j_\beta(s)\,ds .
                \qquad}                                           \tag{3}
$$
每个 $Z_h$ 都是 $[0,1]$ 内的完全单调函数。$s\to\infty$ 时得到 $a_0\mathbb E_{\beta,h}e^{-\beta s_0\cdot s_1}$，即对一条真键作删除的配分比乘 $a_0$。全段的二点读数只涉及这一条真键。

在柱上，$Z_{B,h}(s)=\langle G_h,e^{-sD_i}G_h\rangle$，由更换该处的转移核即可。故为正谱测度的 Laplace 变换，且零点值为一。代入 (2) 后使用 (1)。令 $B$ 的两边趋于无穷，局部极限给实际正场读数，零场则因周期柱的旋转不变性及[平移不变态分类的适用范围](../../input/README.md)而给相同的键函数均值。完全单调性也可直接对 $s>0$ 的各固定阶导数取局部极限，热半群在正时光滑。由热半群收缩和原函数两次可微，$|1-Z_{B,h}(s)|\le C\min(s,1)$ 一致成立，故可在 (3) 作支配收敛。由[穿面曲率](seam.md#穿过一次还是多次)，(1) 次行的极限为 $J(h)$。

## 热核表示的证明

取 $b>0$，在 $[0,b]$ 上取 Dirichlet 算子
$$
       D=-\frac{d^2}{dr^2}+\nu^2+\beta^2 e^{-2r}.
$$
记 $u_x$ 为 $(D+x)u_x=0$ 且 $u_x(0)=1,u_x(b)=0$ 的解。写 $m_b(x)=-u_x'(0)$。用 Wronskian 以及 $u_x=u_0-x(D+x)^{-1}u_0$ 得
$$
     m_b(x)-m_b(0)=x\int_0^b u_x u_0\,dr
               =\int_0^\infty (1-e^{-s x})\,
                      \sum_k |v_k'(0)|^2 e^{-\lambda_k s}\,ds ,
$$
其中 $\lambda_k,v_k$ 是 $D$ 的本征值和实正交归一化本征函数。确实 $\lambda_k\langle u_0,v_k\rangle=v_k'(0)$，展开后逐项积分即得。

后面的正和是 Dirichlet 热核 $K_b(s;r,r')$ 在左端的两次内法向导数，也可用
$\lim_{r,r'\downarrow0}K_b(s;r,r')/(rr')$ 读取。随 $b$ 增大它不减，且夹在势恒为 $\nu^2+\beta^2$ 和 $\nu^2$ 两种情形之间，均由热方程比较原理得到。常势为 $a$ 时，正和为
$$
        e^{-as}\frac2b\sum_{k=1}^\infty
                 (\pi k/b)^2 e^{-s(\pi k/b)^2}
        \ \longrightarrow\ \frac{e^{-as}}{2\sqrt\pi s^{3/2}} .
$$
因此真实正和的极限 $j_\beta$ 满足 (2) 中的界。另一方面半直线上的有界解为
$$
       u_{x,\infty}(r)=
        I_{\sqrt{\nu^2+x}}(\beta e^{-r})/
                             I_{\sqrt{\nu^2+x}}(\beta).
$$
可直接代回微分方程，也可用正级数查看无穷远的有界性。与有限区间解之差是左端为零、初导数为一的齐次解乘常数。这个齐次解在 $b$ 处至少是 $b$，故初导数误差至多 $1/b$。因此 $m_b(x)-m_b(0)\to f_\beta(x)$，单调收敛得 (2)，包括 $N=2,x=0$ 的情形。

## 两种转动

(3) 的优势是直接读出标量变温，且各个变量 $s$ 的权都为正。与 (1) 第二行不同，它先对**单点**作各向同性球面扩散，再按固定的分量数权重积分。整层一起转动另有不同位置之间的交叉项，且只在一个含场轴的内部平面转动。故由 $J(h)\gtrsim h$ 还不能推出 (3) 右侧有同一量级。特别在有序点，$d=O_\beta(h)$，而整层转动有自身的长距离尺度，比较仍应按[无磁化发散温区的用途](seam.md#对数平均)取条件。

## 互补单荷在真切面上的温度变化

同一公式直接给[互补单荷表面增压](../rootwave/surface.md)的一个有限盒接口。取时间偶周期，平分为两半，分别在全部点放入 $h\zeta$ 和 $h\bar\zeta$，$\zeta=X+\mathrm iY$。只把两张接缝的竖键强度换成 $b>0$，记此时的总对数增压为 $D(b,h)$，基准也是同一改键后的无场图。将正荷半盒留下的两张端层自旋记为 $s,t$，固定后把全部半盒作用积分为函数 $F_h(s,t)$，包括两端层各自的层内作用，均不含两张接缝。此时
$$
    W_{b,h}=(K_b^{1/2})^{\otimes(2A)}F_h,\qquad
            D(b,h)=\log\frac{\|W_{b,h}\|_2^2}{\|W_{b,0}\|_2^2}.
$$
这是将负荷半盒作空间反射后正好复共轭的结果。把两层的 $2A$ 个自旋都编入指标 $i$。定义
$$
                 R_{b,h}(s)=\frac1{2A}\sum_i
           \frac{\langle W_{b,h}, e^{-sD_i}W_{b,h}\rangle}
                             {\|W_{b,h}\|_2^2}.
$$
于是对每个这样的有限周期盒，
$$
     \boxed{\qquad
       \frac{b}{2A}\partial_b D(b,h)=
           \int_0^\infty [R_{b,0}(s)-R_{b,h}(s)] j_b(s)\,ds .
                \qquad}                                           \tag{4}
$$
两份 $R$ 各自完全单调。证明与 (1) 和 (2) 同，只需将层函数换成固定的 $F_h$，不必对首向量微分。由于每一处 $F_h$ 都与 $b$ 无关，热核权之外没有导数项。

此外，记 $\mathcal L=\sum_{i=1}^{2A}L_i$，取 $L_i\zeta_i=\mathrm i\zeta_i$ 的方向约定。则
$$
                 h\partial_h D(b,h)
                  =2\frac{\langle W_{b,h},-\mathrm i\mathcal L W_{b,h}\rangle}
                               {\|W_{b,h}\|_2^2}.
$$
因为半盒内部的相互作用在整体转动下不变，$h^n$ 的系数恰为整体荷 $n$，不同荷正交。若 $n$ 是此分解中的荷，$l_i$ 为同时测得的单点球谐次数，必有 $n\le\sum_i l_i$。由 (2) 或单点级数，$f_b(x_l)\gtrsim_b l$，确实 $f_b(x_l)\ge l-b\partial_b\log a_0(b)$，有限个正次数由 (2) 严格正。因此**尚未扣除基准**的总单点读数支配 $h\partial_h D$。要将这一点转成真增压的变温比较，仍需在 (4) 控制无场扣除，并在改变全图温度时加上两半内部的变化。这里没有交换表面积极限与温度导数。
