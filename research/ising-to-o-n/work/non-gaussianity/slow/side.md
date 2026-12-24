# 沿切向逐带读完窗口时的二次变差行和

**研究推导，待复核。** 沿用[匹配高斯](compare.md)的未来窗口和两端点。把 (9) 的平方和分成两份。逐带读到窗口附近时的一份总有严格幂增益。还离得远的一份只需估计一枚窗口给定实际历史及早期窗口振幅后的条件均值。没有实际历史时直接有这个结论。

## 较远的条件均值

在一张法向为 $x$ 的未来面上，以 $y$ 为一个切向，另一个切向为 $z$。记面内中心位置的第二坐标为 $y_i$，$X_*=R/n$。取 $0<\theta<1$，$d=\lceil n^{1-\theta}X_*\rceil$，沿 $y$ 切为格宽 $d$ 的带。用 $A_i,\bar A_i$ 表[两个端点](compare.md#两个端点)的归一线性窗及其绝对权版。所有窗都在边长至多 $C R$ 的格盒内。记原振幅为 $q_j$。不用给出整个真实过去，置
$$
      \mathcal H_i=\sigma\big(q_j:\,
          j\text{ 在某一窗口支撑内},\quad j_y< y_i-d\big) .
$$
若 $D$ 为给定的初始资料，令 $P_i=\mathbb E[\bar A_i\mid D,\mathcal H_i]-\mathbb E[\bar A_i\mid D]$。需要的条件是对某个 $\alpha>0$ 和任一固定充分大 $p$ 有
$$
    \boxed{\qquad
                     \max_i\|P_i\|_p\le C_p n^{-\alpha}.
              \qquad}                                                \tag{1}
$$
这里范数使用含 $D$ 的原始联合律。以下取 $D=(\mathcal Y,H)$，也允许为空或仅含开关。若 (1) 成立，则[行和条件 (9)](compare.md#两个端点)对每个
$$
        0<\delta<\min\{\theta/2,\alpha,1/4\}
$$
成立。只用依赖三个指数差和 $\delta$ 的固定有限个阶数即可。

## 逐带的揭示

给定 $D$，沿 $y$ 由低到高，只读属于窗口的振幅，每次在一条带内用[逐点辅助观测](compare.md#一份条件律)把这条带全读完。可以在单条带内用共同剂量由零走到无穷，终点收敛到揭示这些坐标时的条件预测，连续有界鞅在端点取该极限，逐段拼接。实际步骤只有有限多条带。也可以在辅助时钟使用确定时间变换。得到所有窗口值后不再需要读其它振幅。

用帽表示已揭示的预测，令
$$
           S=\sum_i \bar A_i,\qquad
           S_B=\sum_{i:\, y_i\in B}\bar A_i,\qquad
           r_i=[\widehat{\bar A}_i,\widehat S] .
$$
$B$ 是一条带，二次变差无下标时指全程。对 $y_i\in B$，用 $J_B$ 表读 $B$ 和相邻前两条带及后一条带的时段；头尾可裁短。$J_B$ 以后 $\bar A_i$ 已经可测。$J_B$ 以前的辅助观测只用 $\mathcal H_i$ 中的振幅和独立噪声。把 $r_i$ 分成 $J_B$ 以前的 $r_i^-$ 和 $J_B$ 中的 $r_i^0$。

记 $N_B$ 为中心在 $B$ 的窗口数，至多 $C n^{2-\theta}$。有
$$
     \|\bar A_i\|_p\le C_p,\qquad
     \|S_B\|_p\le C_p\sqrt{N_B},\qquad \|S\|_p\le C_p n .
$$
确实，按[正权张量矩 (2)](../positive/distant.md#未投影的加权和)，零场只须估计方差。相距 $O(X_*)$ 的两个窗用逐窗方差，按 $2\rho<3$ 得常数。相距 $L X_*$ 的两个窗有 $C L^{-2\rho}$ 的上界，因 $2\rho>2$，每个窗的行和有常数界。转到带磁开关的先验至多再用二倍矩阶。以下各式中的矩常数都可依赖固定的 $\rho$。由鞅平方函数不等式，对任意固定 $p\ge2$，
$$
          \|[\widehat S]\|_p\le C_p n^2,\qquad
       \|[\widehat S_B]\|_p\le C_p n^{2-\theta},\qquad
       \|[\widehat{\bar A}_i]\|_p\le C_p .                          \tag{2}
$$

### 近段

各行逐时增量非负，故
$$
    \begin{aligned}
      \sum_{i:\, y_i\in B}(r_i^0)^2
        &\le\left(\max_{i:\,y_i\in B}r_i^0\right)
                                      [\widehat S_B,\widehat S]_{J_B}\\
        &\le \sqrt{\max_i[\widehat{\bar A}_i]}\,
                          \sqrt{[\widehat S_B]}\ [\widehat S]_{J_B}.
    \end{aligned}
$$
最后分别对两份二次变差用 Cauchy，$[\widehat S]_{J_B}$ 是该时段的增量。不同带的 $J_B$ 重合数至多为四，故 (2) 及取高固定阶后对全部窗口、带求最大值给
$$
             \big\|\sum_i(r_i^0)^2\big\|_p
                          \lesssim_{p,\epsilon} n^{3-\theta/2+\epsilon}
                         \qquad(\epsilon>0).                       \tag{3}
$$
不需要知道哪一条带收回了 $S$ 的主要方差，也没有用 (1)。

### 远段

若有 (1)，由对应时段的终点预测、条件 Jensen 和平方函数不等式，
$$
        \left\|\sqrt{[\widehat{\bar A}_i]_{\text{早于 }J_B}}\right\|_p
                              \lesssim_p n^{-\alpha}.
$$
又 $\sum_i r_i^-\le[\widehat S]$。按 (3) 相同的方式，
$$
      \big\|\sum_i(r_i^-)^2\big\|_p
       \le\|(\max_i r_i^-)[\widehat S]\|_p
                           \lesssim_{p,\epsilon} n^{3-\alpha+\epsilon}.
                                                                    \tag{4}
$$
取 $p$ 足够大后，(3) 和 (4) 给所需结论。

## 无实际历史

在零场态且 $D$ 为空时，
$$
               \|\mathbb E[\bar A_i\mid\mathcal H_i]\|_p
                              \lesssim_p n^{-(1-\theta)\rho}.
$$
把条件增大到整张 $y=y_i-d$ 面及以前的真实自旋，直接应用[局部函数预测 (1)](../positive/distant.md#局部函数的预测)即可。若磁窗也在这些面的后方，$D$ 可以只给出开关。确实固定切片时对真实自旋的密度只读后方，故前方条件律不变，再用切片密度的二阶界及未倾斜时的二倍矩阶。此时非零初值用同一估计控制。由此可对无实际历史的平面试验得到[匹配高斯近似 (4)](compare.md#一份条件律)的幂次误差；该式所需的 (2) 由上述窗矩和零场行和取得，带开关时可用[开关初始两点](../cascade/switch.md#两个相反方向的开关)在相同几何下求和。

实际报告 $\mathcal Y$ 出现在 (1) 时，单独给出 $\mathcal Y$ 的影响可以很小，单独给出 $\mathcal H_i$ 则有上述界。这两项并不能分别估计后相加。仍须控制联合条件下的 (1)。其中 $\mathcal H_i$ 只需在窗口支撑上使用，不包含 $y$ 后方的测量噪声或整侧角度。
