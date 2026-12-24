# 两色累计交量的空间点唯一决定转动时刻

**研究推导，待复核。** 在[两套开边的运动](../reconnect/motion.md)里，不同时段扫过的累计测度互相奇异。更具体地，在所选时空点附近看一根轴的早晚磁块质量，就可以区分它是在该点被选之前还是之后。这里只讨论极限测度的几乎处处，不排除不同时间片的拓扑支撑相交。

## 设置

三维最近邻，周期磁化率端点 $\beta_*$，固定有限整数 $N\ge3$，W 和可积二荷牛顿纪录。固定光滑非负非零磁窗 $f,g$ 驱动，取同一小时间区间 $[0,T]$。按所引记号，令
$$
       \nu(dt,dx)=\Gamma_t(dx)\,dt,\qquad
       M_I(dx)=\nu(I,dx),\qquad M=M_{[0,T]} .
$$
在格点及固定时刻的共同极限中另保留[两份单调量](../reconnect/clockmass.md#两份单调量)
$$
       A_s(p)=\sum_C u_C^s(f)u_C^s(p),\qquad
       B_s(p)=\sum_D v_D^s(g)v_D^s(p).
$$
这里 $p\ge0$ 是磁窗。第一份随 $s$ 不减，第二份随 $s$ 不增。对任意固定可数个时刻都可以一起保留，两项在紧区是有任意固定阶质量矩的正测度，见[单时刻的质量](../reconnect/persist.md#一份稀有的位置集合)。

取紧盒 $K$，以 $\phi_{l,x}=l^{-3}\phi((\cdot-x)/l)$ 为磁窗，$\phi$ 非负光滑紧支，在一座充分大的固定盒上有正下界。固定 $s\in[0,T]$，记
$$
             a_l(x)=\sqrt l\, A_s(\phi_{l,x}),\qquad
             b_l(x)=\sqrt l\, B_s(\phi_{l,x}).
$$
沿全部二进 $l\downarrow0$，有
$$
 \boxed{\begin{array}{ll}
    a_l\longrightarrow0 \text{ 于 }\mathbb E M_{(s,T]} \text{ 测度},
      &\displaystyle\lim_{\epsilon\downarrow0}\limsup_{l\downarrow0}
              \mathbb E M_{(s,T]}\{x\in K:b_l(x)\le\epsilon\}=0,\\[2mm]
    b_l\longrightarrow0 \text{ 于 }\mathbb E M_{[0,s)} \text{ 测度},
      &\displaystyle\lim_{\epsilon\downarrow0}\limsup_{l\downarrow0}
              \mathbb E M_{[0,s)}\{x\in K:a_l(x)\le\epsilon\}=0 .
 \end{array}}                                                       \tag{1}
$$
左栏是对样本与位置的联合测度，例如对每个 $\delta>0$，
$\mathbb E M_{(s,T]}\{x\in K:a_l(x)>\delta\}\to0$。

## 两个下尾

先在 $K$ 与 $f,g$ 支撑都分离时证明。在格点时刻 $t$，按 $\Gamma_{R,t}$ 取点。取点所在的两枚开块，在该点附近的 $O(l)$ 盒中各有 $l^{5/2}$ 单位的磁质量，用[真交点下尾 (5)](../positive/tiny.md#交点处的两色质量)，以 $O(l^{-3})$ 个小盒求和，每盒另带 $l^3$ 的体积因子。具体地，先在原律下，令阈值为 $\epsilon l^{5/2}$，删除费用的格距上极限为 $O((\epsilon+l)^\zeta)$。还可删去这两块中有 $u_C(f)$ 或 $v_D(g)$ 过小的项，费用随相应阈值趋零而消失，见[同时保留两块](../reconnect/clockmass.md#真交点同时看两枚块)。在任一运动时刻，用密度二阶界、紧盒交量总质量高矩及 Hölder 即把上述小量一致传递过去。于是按 $\Gamma_{R,t}$ 所取位置，在 $t$ 时两项 $a_l,b_l$ 同时大于某个固定小阈值，例外总量可按先送格距、再送 $l$、最后减小阈值的次序任意小。

若 $t>s$，则 $B_s\ge B_t$；若 $t<s$，则 $A_s\ge A_t$。将上段估计按时间积分，剩下的读数只需 $s$ 时刻的状态及一段累计测度。用连续截断稍放宽阈值，固定 $l$ 后可取联合极限，因 $A_s(\phi_{l,\cdot}),B_s(\phi_{l,\cdot})$ 在紧区上的一致收敛由正测度弱收敛得出。盒界可用稍大盒上的光滑截断。于是得到 (1) 右栏。

若窗与盒不分离，先固定小尺度 $r>0$，按边长 $r$ 的盒覆盖 $K$。每盒的取点权中各自删去在三倍盒内的磁端，用光滑窗保证所剩端窗与盒分离。所删部分在原律的总均值是 $O_K(r^2)$，因为一根被限定在 $O(r)$ 盒中的端窗在该盒上的牛顿势为 $O(r^2)$，另一根有共同上界。体积及格距极限按固定 $r$ 读取即可。该部分的总质量受全权的大盒交量乘固定覆盖重数控制，故用同样的密度矩换律仍是随 $r$ 趋零的小量。剩余读数分盒用分离版本，原来的 $A_s,B_s$ 只更大。先保持 $r$ 固定，最后再送零即可。

## 同时大的位置在整段上可忽略

对任意 $\delta,\epsilon>0$，令 $E_l=\{x\in K:a_l(x)>\delta,\ b_l(x)>\epsilon\}$。把 $\phi$ 换成对所有单位以内平移都更大的固定光滑包络，在 $E_l$ 加厚 $l$ 后，两个不等式对这份包络仍成立。同一时刻有
$$
                  \mathbb E |E_l^{+l}|
                            \lesssim l/(\delta\epsilon) .           \tag{2}
$$
确实 $A_s(p)B_s(p)$ 在原开边律下是 $X(f)Y(g)X(p)Y(p)$ 的符号平均。运动密度至多为 $\exp(T\widehat{X(f+g)^2})$，帽号表块符号平均，可逐项把符号配平合回同一份磁矩，见[两份单调量 (3)](../reconnect/clockmass.md#两份单调量)。用固定 $l$ 的磁高斯极限，$X$ 两腿之间的秩一修正有界，$Y$ 色独立。每色仅有一根内腿，故期望有一致常数上界。积分及 Markov 给 (2)。

取支在单位球的非负光滑近似单位 $\eta$，由 Cauchy，
$$
    \mathbb E M(E_l)
       \le \big(\mathbb E |E_l^{+l}|\big)^{1/2}
                 \left(\mathbb E\int_{K^{+1}}(\eta_l*M)^2\right)^{1/2}
       \lesssim (\delta\epsilon)^{-1/2}\sqrt{e_j},
           \qquad l=2^{-j}.
$$
由[累计能量 (1)](clockenergy.md#结论)，$e_j\to0$。联用两个下尾，先固定 $\delta,\epsilon$，再减小右栏所用的阈值即得 (1) 左栏。

## 恢复时刻

对每个固定有理 $s$，可按 (1) 在紧盒上以事件 $a_l>b_l$ 区分两段，占用的期望误分总质量趋零。取共同子列使可数多个有理 $s$ 和紧盒的误分几乎处处最终消失。确切地按对角选择令前 $j$ 项的误分期望之和至多 $2^{-j}$，然后在样本与时空的联合有限测度上用 Borel–Cantelli。因 $\nu$ 的时间边缘无原子，几乎处处得到
$$
        \mathbf1_{\{t<s\}}
               =\lim_{j\to\infty}\mathbf1_{\{
                    A_s(\phi_{l_j,x})>B_s(\phi_{l_j,x})\}} .
$$
于是存在样本可测的 Borel 函数 $\tau(x)$ 使
$$
         \boxed{\qquad \nu(dt,dx)=\delta_{\tau(x)}(dt)\,M(dx).\qquad} \tag{3}
$$
取上述指标为一的有理数的下确界即可，空集时取 $T$。特别所有互不相交的时间段的累计测度几乎处处互相奇异。反过来，只从 $\nu$ 自身也可恢复 $\tau$ 在 $M$ 几乎处处的值，用 $M_{[0,s)}$ 对 $M$ 的密度及有理 $s$ 即可。因此结论不依赖为证明引入的额外极限资料。
