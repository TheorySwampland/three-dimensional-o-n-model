# 单个周期的零绕数质量控制有时间间隔的法向流

**条件推导，待复核。** 三维最近邻零场铁磁余弦 XY。取任意固定上端 $0<\beta_*<\infty$，可为 $\beta_\chi$。在一个偶周期 $m\ge4$ 的立方环面，只要求上端某一方向的绕数 $W_m$ 满足
$$
                    \Pr_{\beta_*}(W_m=0)\ge c_0>0 .                   \tag{1}
$$
不要求更短周期的压强，也不要求非零横频的方差。对[对径折叠](../insertion/period.md#对径的两键和)得到的每个平面波算子，再在同一横截面按能量和横动量求和。这样能把一个平面波的界变成一枚键的两次热半群夹持后的点态界。

## 结论

取横截面 $B=(\mathbb Z/n_1)\times(\mathbb Z/n_2)$，其中各 $n_i$ 都是 $2m$ 的二幂倍数。取任意 $0<\beta\le\beta_*$，实际层转移除以首值记为 $P$。令 $A_z$ 为时间正向键 $((t,z),(t+1,z))$ 的整数净流一次插入转移，同样除以原首值。角表中其积分核为原核乘 $\pm\mathrm i\beta\sin(\theta_{t+1,z}-\theta_{t,z})$，符号按 Fourier 方向约定。$A_z$ 自伴。对 $f:B\to\mathbb C$ 令 $A_f=\sum_z f_z A_z$。记 $H=-\log P$、$\Lambda=|B|/m^2$。则
$$
 \boxed{\begin{aligned}
       \|P^m A_f P^m\|_{\rm HS}&\le e^{C\Lambda}\|f\|_\infty,\\
       \|P^{2m} A_z P^{2m}\|_1&\le e^{C\Lambda}|B|^{-1},\\
       \|\mathbf1_{H\le E} A_z\mathbf1_{H\le E'}\|_1
           &\le e^{C\Lambda+2m(E+E')}|B|^{-1}.
 \end{aligned}}                                                      \tag{2}
$$
$\|\cdot\|_1$ 是迹范数。首式还可用于横截面上任意逐边削弱、纵向重复的正层转移。后两式用横向平移不变性。常数只依赖 $c_0$ 和温度上端。$n_1,n_2$ 同阶于 $m$ 时，单键按 $m^{-2}$ 支付。

取时间周期 $M$，其上有依次放置的 $k$ 枚不同时间层的法向时间键，任意相邻两键间含首尾间隔都有至少 $4m$ 个完整空步。则
$$
       \left|\,\mathbb E_{M;B}\prod_{\nu=1}^k I_{t_\nu}(z_\nu)\right|
             \le (e^{C\Lambda}/|B|)^k .                              \tag{3}
$$
也可令时间轴无限，或改用分离键上的实角流。对给定次数的时间位移差分，留足额外的 $cm$ 空步就能按每阶 $O_c(1/m)$ 支付，常数可依赖阶数。这里没有同时放置近距离或重叠的键。

## 极短输入的热迹

对 $B$ 记 $Z_B(l)=\operatorname{Tr}P^l$。在 (1) 下，
$$
           Z_B(2m)\le e^{C\Lambda},\qquad
           Z_B(2m)\operatorname{Var} W_{2m;B}\le e^{C\Lambda}.       \tag{4}
$$
说明常数。由[零原子和实角](../../../ising-to-o-n/work/ising-ii/winding.md#从一个原子到所有实角)、[单尺度回代 (3)](../insertion/return.md#单个零绕数概率已经足够)及该处证明，上端有
$$
       (2m)^3(p_{2m}-p_\infty)\le C,\qquad
                       \log\mathbb E_{2m}e^{s W_{2m}}\le C
$$
对某个 $s>0$。在时间仍为 $2m$ 时只将两个横轴逐次加倍。把非零偏移和零偏移的差分开按[同号纯虚双盖 (1)](../../../ising-to-o-n/work/embedding/cover.md#同号纯虚双盖)支付，所得
$$
    \log\mathbb E_{2m;B}e^{sW_{2m;B}}
        \le (|B|/(2m)^2)\left[
                 \log\mathbb E_{2m}e^{s W_{2m}}
                            +(2m)^3(p_{2m}-p_\infty)\right]
         \le C\Lambda .
$$
确实最后长方环面的单位体积压强至少为 $p_\infty$，见[热迹和压强 (4)](../../../ising-to-o-n/work/continuity/winding.md#热迹和压强)。纯虚偏移随边增加增大，所以上界可用于降温及删边。由[净流二次下界 (3)](../../../ising-to-o-n/work/continuity/cumulant.md#四阶张量)，$\operatorname{Var}W_{2m;B}\le C\Lambda$。再由[双盖恒等式 (2)–(3)](../../../ising-to-o-n/work/continuity/winding.md#双盖恒等式)，
$$
       \log Z_B(2m)\le 2D_{2m;B}(\pi/2)
                  \le(\pi^2/4)\operatorname{Var} W_{2m;B}
$$
给出 (4)。这个证明对任意能置于所给截面的横向子图照用；缺点可按孤立点补回。

## 从波到点

时间周期恰取 $2m$。写 $D_t(z)=I_{t-1}(z)+I_t(z)$，$D_t(f)=\sum f_z D_t(z)$。由[对径两键的逐点非负 (2)](../insertion/period.md#对径的两键和)和无源守恒，
$$
     \mathbb E[D_0(f)\overline{D_m(f)}]
                           \le 4\|f\|_\infty^2\operatorname{Var}W_{2m;B}.
$$
左侧四种时间差的各项都非负，由同一转移的迹式。只保留时间差为 $m$ 的两项得到
$$
     2\operatorname{Tr}(A_f P^{m-1}A_f^* P^{m-1})
                      \le 4 Z_B(2m)\|f\|_\infty^2\operatorname{Var}W_{2m;B}.
$$
多夹正收缩给 (2) 首式。取 $P$ 的含横动量的共同正交特征基 $a,b,\ldots$，相应能量为 $E_a,E_b,\ldots$。每一对 $a,b$ 可取**自己的**单位模平面波 $f$ 抵消两个动量之差，故
$$
         |\langle a,P^m A_z P^m b\rangle|
                    \le e^{C\Lambda}|B|^{-1}.
$$
在未删边的矩形环面上另有 $Z_B(m)\le e^{C\Lambda}$。先对 $m$ 立方体用实角随边单调和[单尺度回代](../insertion/return.md#单个零绕数概率已经足够)，在每个 $0<\beta\le\beta_*$ 都有 $m^3(p_m-p_\infty)\le C$，该处双盖及扇区常数一致。再用[热迹和压强 (4)](../../../ising-to-o-n/work/continuity/winding.md#热迹和压强)。故上式两侧各再夹 $P^m$，按矩阵元的绝对值求和，费用至多 $Z_B(m)^2$，即得 (2) 第二式。最后在截能空间乘回两侧热因子得第三式。

(3) 由迹范数乘积界及 $Z_B(M)\ge1$ 得到。时间位移差分落在相邻两段的正转移幂上，用 $\|(1-P)^d P^l\|\le (C d/l)^d$。无限时间取真空首投影。以上不要求各 $m$ 有共同的更细波形方差上界。迹范数形式也允许在相邻流之间的空隙放入一致有界的算子，但相应热间隔必须保留。尚未给随横宽趋于无穷的共同常数。
