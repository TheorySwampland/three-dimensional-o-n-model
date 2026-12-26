# 一般分量的强场余图可以在一访后自选一根腿

**研究推导，待复核。** 本页将[余图一访行](../continuation/link/response.md)及[每块所需的二荷方差](../continuation/link/copies.md#分别投影)推进到所有固定有限 $N\ge3$。三、四分量可直接用所引原文，以下取 $N\ge4$。只在抽样时加场。关键是多留一根空轴，把[两个不同磁窗的极点场](mixed.md)中的第二个窗放在尚未抽出的那批桥上。无须预设余图二荷方差有界。

## 结论

取[混合场的设定](mixed.md#设定与结论)，三维最近邻零场球面、$\beta_*$ 固定的偶周期热力学极限、W、可积二荷纪录。先在每个 $R$ 取充分大的偶周期图。主窗 $U$ 所在格盒为 $D$，$\mathbb E_0 X_U^2=1$，$d=1-\mathbb E_0 X_U^4/3$，$\varepsilon=d^{1/4},\ \tau=\varepsilon^2$。取 $\sigma$ 在固定正紧区间，用
$$
         t=\sigma/\varepsilon,\qquad L=t^2/2,\qquad \nu=\mathcal B(L)
$$
记[沿主窗抽出全部场路](remainder.md#图与记号)的概率，$a$ 是实际剩余平方半径表。令 $f\ge0$ 为 $U$ 或固定的连续非负磁窗在 $D$ 内的采样，盒外为零。以下 $f$ 在极限公式中代表其连续版本。对非负 $w\in C_c^\infty(D)$，写
$$
 v_i=w(i/R)/(R^3 b_R),\quad S(\gamma)=\sum_i v_i T_i^\gamma,\qquad
           p_f=\alpha w Gf .
$$
由[磁窗单位](mixed.md#设定与结论)，$f,p_f$ 均由 $U$ 的固定倍数支配。用 $\mu^a_{fh}$ 记余图上一条指定普通桥的未归一测度，实轴带 $\sqrt2$，允许有号端窗作线性延拓。置
$$
 \begin{gathered}
   V_a(f,h)=\int d\mu^a_{fh},\qquad
   B_a(f,h)=\int S\,d\mu^a_{fh},\qquad
   l_a(f)=\int S^2\,d\mu^a_{ff},\\
   K_a(w)=2\left\langle\left(\sum_i v_i Z_iW'_i\right)^2\right\rangle_a
    =\left\langle\left|\sum_i v_i(s_i^1+\mathrm i s_i^2)^2\right|^2\right\rangle_a .
 \end{gathered}
$$
末图无场，磁腿与二荷均带实际半径。则对每个固定 $C$，
$$
 \boxed{\quad
      |l_a(f)/2-G(p_f,p_f)|+
       \sup_{|h|\le C U}|B_a(f,h)-V_a(p_f,h)|
                           \longrightarrow0
              \quad\text{于 }\nu\text{ 概率}.
       \quad}                                                       \tag{1}
$$
$h$ 可看完全部已抽出的场路后再选。另有 $\tau\,\mathbb E_\nu K_a(w)\to0$。后一式还没有给出 $K_a(w)$ 本身的紧性。

## 在主窗上先读一条新桥

以 $R_t(\gamma)$ 为初图扣完一条桥后余图的实磁源配分比除以初图同一配分比，场为 $tX_U$。按实际时间密度换序，
$$
          \mathbb E_\nu\mu^a_{fh}=R_t\mu^0_{fh}.
$$
先在 $U,U$ 上证
$$
          \int(1+S^2)|R_t-1|\,d\mu^0_{UU}\to0 .                      \tag{2}
$$
由[两场亲和度](../plateau/affinity.md#两个实场)，
$\int(\sqrt{R_t}-1)^2d\mu^0_{UU}\le t^2 d/2=O(\tau)$。又
$$
       \int S^4\,d\mu^0_{UU}\lesssim1,\qquad
           l_0(f)\longrightarrow 2G(p_f,p_f).
$$
这两步按[初图的两次访问](../continuation/link/response.md#读一条新桥的平均值)。四次上界只用独立染色和零场矩。双访识别只用固定实场的[双访稳定性](../larger/pair.md#结论)、[零场张量极限](../continuation/report/recover.md#所用的联合极限)及磁矩上界，适用于一般分量。故 (2) 中下降部分趋零。

写 $D_{XZ}=\sum v_iX_i Z_i$，其它两轴类似。沿 $tX_U$ 用[混合场预测 (7)](mixed.md#恢复同时加场的预测)得
$$
       \varepsilon D_{XZ}-\sigma Z_{p_U}\longrightarrow0,\qquad
       \varepsilon D_{ZW'}\longrightarrow0
$$
于带场二次均值。第一式只需分别将 $X,Z$ 旋转 $\pm\theta$，$0<\theta$ 充分小，取两轴差平方的两份 (7) 相减后除以 $2\sin(2\theta)$。主磁源仍在两个允许的扇区，定心项因翻转 $Z$ 消去。第二式正是该文 (1)。用[带场的两次时间标记](../armmass/extension.md#一条带场桥的两次读数)，
$$
      \mathbb E_t D_{XZ}^2-\mathbb E_t D_{ZW'}^2
                      =\frac{t^2}2\int S^2R_t\,d\mu^0_{UU},
          \qquad 2\mathbb E_t D_{ZW'}^2=\mathbb E_\nu K_a(w) .
$$
$Z_{p_U}$ 的带场二阶矩趋于 $G(p_U,p_U)$。因此第一式右侧的积分有与初图相同的极限，第二式给所说的二荷估计。亲和度还控制零次项，证明 (2)。由端窗支配，(2) 对所有受控 $f,h$ 的测度变差同时适用，特别
$$
 \lim_{M\to\infty}\limsup_R
        \mathbb E_\nu\int_{S>M} S^2d\mu^a_{UU}=0 .                  \tag{3}
$$

## 在第二根轴上保留一批场路

先设 $cU\le f\le C U$，固定充分小的 $b>0$，置 $u=b/\varepsilon$，$x=u^2/2$。在旧桥上按新窗的配分比 $P_a^f(x)$ 倾斜归一得 $\rho$，额外场取 $uY_f$。由[子窗换场 (2)](subwindow.md#结论)，
$$
              \|\rho-\nu\|_{\rm TV}\lesssim b^{4/3}.                 \tag{4}
$$
这里把 $f$ 除以 $C$ 时同时改变 $x$。用上标 $u$ 表余图在这份额外场下的读数。$\mu^{a,u}_{gh}$ 仍是普通桥，禁止场端，余图保留场。$V_a^u$ 用横轴 $Z$，$K_a^u(w)$ 用空平面 $Z,W'$。有
$$
 \begin{aligned}
      B_a^u(f,h)&=u^{-1}\langle D_{YZ} Z_h\rangle_{a,u},\\
      l_a^u(f)/2&=u^{-2}\langle D_{YZ}^2-D_{ZW'}^2\rangle_{a,u}.
 \end{aligned}                                                      \tag{5}
$$
这是同一[两次时间标记](../armmass/extension.md#一条带场桥的两次读数)。在 $\rho$ 下求平均时，右边恢复初图同时加 $tX_U+uY_f$ 的相应期望。因为全是 $Y,Z,W'$ 的读数，旧的 $X$ 色路互连，可先读完。由[两个不同窗 (1)](mixed.md#设定与结论)，每个固定的 $b$ 都有
$$
     \mathbb E_\rho\langle(D_{YZ}/u-Z_{p_f})^2+D_{ZW'}^2/u^2\rangle_{a,u}
                              \longrightarrow0.
$$
且 $\mathbb E_\rho V_a^u(h,h)$ 对 $h=p_f,U$ 均有界，分别趋于 $G(p_f,p_f)$ 和一。由 (5) 和两次 Cauchy 即有
$$
 \mathbb E_\rho\left[
       |l_a^u(f)/2-V_a^u(p_f,p_f)|
       +\sup_{|h|\le C U}|B_a^u(f,h)-V_a^u(p_f,h)|
                      \right]\to0 .                                \tag{6}
$$
确实后一项逐表以误差二次均值的平方根乘 $C\sqrt{V_a^u(U,U)}$ 控制。空轴磁二点逐项非负，故取完上确界才用 Cauchy。特别 $\mathbb E_\rho l_a^u(f)\to 2G(p_f,p_f)$。

## 去掉额外场

以下在依概率估计中先固定 $b$ 送格距，再令 $b\downarrow0$，记误差为 $o_{\Pr}(1)$。即对每个正门槛，超出门槛的概率的格距上极限随 $b\downarrow0$ 趋零。由 (4)，在 $\rho,\nu$ 中任取其一都等价。

在各余图上以 $R^a_u$ 记抽一条新桥后关于额外场的配分比。由[典型亏损](remainder.md#结论)，$V_a\to1,\ d_a=O_{\Pr}(\tau^2)$，从而
$$
   \int (\sqrt{R^a_u}-1)^2 d\mu^a_{ff}
     \le \frac{u^2}{2V_a(f,f)}
       \left[V_a(f,f)^2-\langle X_f^4\rangle_a/3\right]
       \le \frac{u^2 C^4 d_a}{2c^2 V_a}=o_{\Pr}(1).
$$
首步将余图磁窗按自身方差归一再用亲和度，次步用[子窗单调](../continuation/decay/one.md#窗的加法和两尺度比较)。因 $cU\le f$，同样的趋零对 $\mu^a_{UU}$ 成立。Cauchy 用两份总质量，得到所有受控端窗 $g,h$ 上
$$
       \int |R^a_u-1|\,d|\mu^a_{gh}|=o_{\Pr}(1)
$$
一致成立，特别 $V_a^u(g,h)-V_a(g,h)=o_{\Pr}(1)$。再用两份 $S^2$ 积分的紧性，由 (2)、(4)、(6) 得知，故
$$
        \sup_{|h|\le C U}|B_a^u(f,h)-B_a(f,h)|=o_{\Pr}(1).
$$
即将 $\sqrt{R^a_u}-1$ 的平方积分与 $2(l_a^u(f)+l_a(f))$ 相乘，再开根并付固定倍数。结合 (6) 得 (1) 的一访结论。

尚需在 $S^2$ 上去掉额外场。对固定 $M$，上面的总变差给
$$
  \int(S\wedge M)^2d\mu^{a,u}_{ff}
      -\int(S\wedge M)^2d\mu^a_{ff}=o_{\Pr}(1).
$$
取第一项的 $\rho$ 均值与第二项的 $\nu$ 均值，两者之差在同样顺序下趋零。为此只需两份窗质量的相应一致可积性。$V_a(f,f)\le C^2V_a$ 且 $V_a$ 在 $\nu$ 下二阶有界，由[场桥末图 (1)](../continuation/hidden/flow.md#结论)即得。$V_a^u(f,f)\le C^2V_a^u(U,U)$，而 $V_a^u(U,U)$ 在 $\rho$ 下的二阶矩至多是同时加场后 $Z_U$ 的四阶矩，由[混合场的空轴矩](mixed.md#恢复同时加场的预测)有界。这就可以先将两项都截在确定高度，再用 (4) 及依概率差比较。

未截的两份均值已由 (2)、(6) 同时趋于 $2G(p_f,p_f)$，故由 (3)，在先格距、再 $b\downarrow0$、最后 $M\to\infty$ 的顺序下，两个截尾的各自均值都趋零。Markov 不等式及 (4) 给 $l_a^u(f)-l_a(f)=o_{\Pr}(1)$。再用[固定子窗二点](subwindow.md#结论)给出的 $V_a(p_f,p_f)\to G(p_f,p_f)$ 和 (6)，证明 (1)。其中最终事件只依赖原余图，不含 $b$。

一般 $0\le f\le C U$ 的一访由 $U+f,U$ 相减。二访把 $l_a$ 作为端窗的二次型，用 $l_a(f)=\frac12[l_a(U+2f)-2l_a(U+f)+l_a(U)]$。极限端窗同样线性组合。这去掉了下界限制。

## 对分割的用途

[余图分割的二荷方差下界 (1)](../continuation/link/copies.md#少有跨越的每块都要承担一份完整的二荷方差) 因而对每个固定有限 $N\ge3$ 都成立。具体地，取余图端点对概率
$\gamma(i,j)=U_iU_j V_a(i,j)/V_a$ 和边缘 $r$。允许依全部旧桥选择 $m$ 块分割，每块 $r$ 质量至少 $\zeta>0$，跨块 $\gamma$ 质量至多 $\delta$，记该分割存在的事件为 $A_m(\zeta,\delta)$。则对固定 $w$ 和 $\xi>0$，
$$
 \lim_{\delta\downarrow0}\limsup_R
 \nu\left(A_m(\zeta,\delta),\
   K_a(w)<2m\alpha^2\int w(x)G(x-y)^2w(y)\,dx\,dy-\xi\right)=0 .
$$
确实在这样的候选余图上，可用 (1)、[典型亏损](remainder.md#结论)和[预定子窗二点](subwindow.md#结论)同时取得原证明中的确定表收敛。每块复制同一磁核的论证只用端点非负及 (1)。分块磁腿的四阶 Gram 矩阵用[任意分量的指定配对](../arrival/linear.md#结论)。将 $Q$ 投影到这些磁平方的线性张成只需余图的内部转动不变性。没有用到多块振幅反序。

以上没有将[分离小窗的乘积上界](../continuation/link/boxes.md#有限图上乘积的方向)推到高分量。在高分量中，$\tau\,\mathbb E_\nu K_a(w)\to0$ 也没有给出与以上常数下界矛盾的上界。因此尚不能排除三块分割，更不能直接排除 W。
